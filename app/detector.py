"""
FreshVision Detector Module
YOLO inference wrapper for detecting fresh vs rotten fruits/vegetables.
"""

from pathlib import Path
from ultralytics import YOLO
from PIL import Image
import time



class FreshnessDetector:
    """
    Wrapper class for YOLOv8 classification model.
    Detects whether fruits/vegetables are fresh or rotten.
    """
    
    def __init__(self, model_path: str = None):
        """
        Initialize the detector with a trained model.
        
        Args:
            model_path: Path to trained model file. Defaults to models/best.pt
        """
        if model_path is None:
            # Default to models/best.pt relative to app directory
            project_root = Path(__file__).parent.parent
            model_path = project_root / "models" / "best.pt"
        
        self.model_path = Path(model_path)
        self.model = None
        self._load_model()
    
    def _load_model(self):
        """Load the YOLO model."""
        if not self.model_path.exists():
            raise FileNotFoundError(
                f"Model not found at: {self.model_path}\n"
                "Please train the model first using: python src/train.py"
            )
        
        self.model = YOLO(str(self.model_path))
        print(f"✅ Model loaded from: {self.model_path}")
    
    def predict(self, image_path: str, conf_threshold: float = 0.25) -> dict:
        """
        Run prediction on an image.
        
        Args:
            image_path: Path to input image
            conf_threshold: Minimum confidence threshold
        
        Returns:
            dict with keys:
                - class_name: "fresh" or "rotten"
                - confidence: float 0-1
                - all_probs: dict of all class probabilities
                - is_fresh: bool convenience flag
        """
        if self.model is None:
            self._load_model()
        
        # Run prediction with timing
        start_time = time.perf_counter()
        results = self.model.predict(
            source=str(image_path),
            conf=conf_threshold,
            verbose=False,
        )
        end_time = time.perf_counter()
        inference_ms = (end_time - start_time) * 1000
        
        result = results[0]
        probs = result.probs
        
        # Get class names and probabilities
        class_names = result.names
        top1_idx = probs.top1
        top1_conf = probs.top1conf.item()
        predicted_class = class_names[top1_idx]
        
        # Get all probabilities
        all_probs = {
            class_names[i]: round(probs.data[i].item(), 4) 
            for i in range(len(class_names))
        }
        
        return {
            "class_name": predicted_class,
            "confidence": round(top1_conf, 4),
            "confidence_percent": round(top1_conf * 100, 2),
            "all_probs": all_probs,
            "is_fresh": predicted_class.lower() == "fresh",
            "inference_ms": round(inference_ms, 2)
        }
    
    def predict_from_pil(self, pil_image: Image.Image, conf_threshold: float = 0.25) -> dict:
        """
        Run prediction on a PIL Image object.
        
        Args:
            pil_image: PIL Image object
            conf_threshold: Minimum confidence threshold
        
        Returns:
            dict with prediction results
        """
        if self.model is None:
            self._load_model()
        
        # Run prediction directly on PIL image with timing
        start_time = time.perf_counter()
        results = self.model.predict(
            source=pil_image,
            conf=conf_threshold,
            verbose=False,
        )
        end_time = time.perf_counter()
        inference_ms = (end_time - start_time) * 1000
        
        result = results[0]
        probs = result.probs
        
        # Get class names and probabilities
        class_names = result.names
        top1_idx = probs.top1
        top1_conf = probs.top1conf.item()
        predicted_class = class_names[top1_idx]
        
        # Get all probabilities
        all_probs = {
            class_names[i]: round(probs.data[i].item(), 4) 
            for i in range(len(class_names))
        }
        
        return {
            "class_name": predicted_class,
            "confidence": round(top1_conf, 4),
            "confidence_percent": round(top1_conf * 100, 2),
            "all_probs": all_probs,
            "is_fresh": predicted_class.lower() == "fresh",
            "inference_ms": round(inference_ms, 2)
        }


# Singleton instance for Flask app
_detector_instance = None


def get_detector(model_path: str = None) -> FreshnessDetector:
    """
    Get or create a singleton detector instance.
    This ensures the model is loaded only once for efficiency.
    
    Args:
        model_path: Optional path to model file
    
    Returns:
        FreshnessDetector instance
    """
    global _detector_instance
    
    if _detector_instance is None:
        _detector_instance = FreshnessDetector(model_path)
    
    return _detector_instance
