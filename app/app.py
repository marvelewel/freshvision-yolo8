"""
FreshVision Flask Application
Web interface for detecting fresh vs rotten fruits/vegetables using YOLOv8.
"""

import os
import uuid
from datetime import datetime
from pathlib import Path
from flask import Flask, render_template, request, jsonify, url_for
from werkzeug.utils import secure_filename
from flask_cors import CORS
from PIL import Image
from detector import get_detector
from data.product_info import PRODUCT_INFO
from data.metrics_loader import load_training_metrics, get_confusion_matrix_data


# Configuration
UPLOAD_FOLDER = Path(__file__).parent / "static" / "uploads"
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif', 'webp', 'bmp'}
MAX_CONTENT_LENGTH = 16 * 1024 * 1024  # 16MB max file size
BASE_DIR = Path(__file__).resolve().parent.parent

# Initialize Flask app
app = Flask(__name__)
CORS(app)  # Enable CORS for all routes

app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
app.config['MAX_CONTENT_LENGTH'] = MAX_CONTENT_LENGTH
app.secret_key = os.urandom(24)

# Ensure upload directory exists
UPLOAD_FOLDER.mkdir(parents=True, exist_ok=True)

# Initialize detector (lazy loading)
detector = None


def allowed_file(filename: str) -> bool:
    """Check if file extension is allowed."""
    return '.' in filename and \
           filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS


def get_unique_filename(filename: str) -> str:
    """Generate a unique filename to prevent collisions."""
    ext = Path(filename).suffix
    unique_name = f"{uuid.uuid4().hex}{ext}"
    return unique_name


def get_product_metadata(class_name: str) -> dict:
    """Retrieve metadata for a given class name."""
    # Normalize class name (remove spaces, lowercase)
    key = class_name.lower().replace(" ", "")
    
    if key in PRODUCT_INFO:
        return PRODUCT_INFO[key]
    
    # Fallback to defaults
    if "fresh" in key:
        return PRODUCT_INFO["default_fresh"]
    elif "rotten" in key:
        return PRODUCT_INFO["default_rotten"]
    
    return {}


def validate_image(filepath: Path) -> bool:
    """Verify that the file is a valid image using PIL."""
    try:
        with Image.open(filepath) as img:
            img.verify()  # Check if it's a valid image
        return True
    except Exception:
        return False


@app.route('/')
def index():
    """Render the main upload page."""
    return render_template('index.html')


@app.route('/predict', methods=['POST'])
def predict():
    """
    Handle image upload and run prediction.
    Returns enhanced JSON with prediction results and metadata.
    """
    global detector
    
    # Check if file is present
    if 'file' not in request.files:
        return jsonify({
            'success': False,
            'error': 'No file uploaded'
        }), 400
    
    file = request.files['file']
    
    # Check if file is selected
    if file.filename == '':
        return jsonify({
            'success': False,
            'error': 'No file selected'
        }), 400
    
    # Check file type extension
    if not allowed_file(file.filename):
        return jsonify({
            'success': False,
            'error': f'Invalid file type. Allowed: {", ".join(ALLOWED_EXTENSIONS)}'
        }), 400
    
    try:
        # Save file
        filename = get_unique_filename(secure_filename(file.filename))
        filepath = UPLOAD_FOLDER / filename
        file.save(filepath)
        
        # Strict Validation: Check if it's really an image
        if not validate_image(filepath):
            os.remove(filepath)  # Delete invalid file
            return jsonify({
                'success': False,
                'error': 'Invalid image file content'
            }), 400
        
        # Initialize detector if not already done
        if detector is None:
            detector = get_detector()
        
        # Run prediction
        result = detector.predict(str(filepath))
        
        # Get Metadata
        class_name = result['class_name']
        metadata = get_product_metadata(class_name)
        
        # Construct Enhanced Response
        response_data = {
            'success': True,
            'prediction': {
                'class': class_name,
                'confidence': result['confidence'],
                'confidence_percent': result['confidence_percent'],
                'status': 'Fresh' if result['is_fresh'] else 'Rotten',
                'is_fresh': result['is_fresh'],
                'all_probs': result['all_probs'],
                'inference_ms': result['inference_ms'],
                'image_url': url_for('static', filename=f'uploads/{filename}')
            },
            'metadata': metadata,
            'timestamp': datetime.now().isoformat()
        }
        
        return jsonify(response_data)
    
    except FileNotFoundError as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500
    
    except Exception as e:
        # Clean up file in case of error if it exists
        if 'filepath' in locals() and filepath.exists():
            # Don't delete if we successfully saved it but prediction failed 
            # (might be useful for debugging), but here we play safe?
            # actually better to keep it for debugging or delete?
            # sticking to basic error reporting.
            pass
            
        return jsonify({
            'success': False,
            'error': f'Prediction failed: {str(e)}'
        }), 500



@app.route('/api/metrics')
def get_metrics():
    """Serve training metrics and confusion matrix data."""
    try:
        metrics = load_training_metrics(BASE_DIR)
        cm = get_confusion_matrix_data()
        
        return jsonify({
            'success': True,
            'training': metrics,
            'confusion_matrix': cm
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500


@app.route('/health')
def health():
    """Health check endpoint."""
    return jsonify({
        'status': 'healthy',
        'service': 'FreshVision API',
        'timestamp': datetime.now().isoformat()
    })


if __name__ == '__main__':
    print("\n" + "=" * 60)
    print("🍎 FreshVision - Fruit & Vegetable Freshness Detector")
    print("=" * 60)
    print("📍 Open in browser: http://127.0.0.1:5001")
    print("=" * 60 + "\n")
    
    app.run(
        host='0.0.0.0',
        port=5001,
        debug=True
    )
