#!/usr/bin/env python3
"""
Prediction Script for FreshVision YOLOv8 Classification Model
Test the trained model on individual images via CLI.
"""

import argparse
from pathlib import Path
from ultralytics import YOLO


def predict(
    image_path: str,
    model_path: str = None,
    conf: float = 0.25,
    verbose: bool = True,
):
    """
    Run prediction on a single image.
    
    Args:
        image_path: Path to input image
        model_path: Path to trained model (default: models/best.pt)
        conf: Confidence threshold
        verbose: Print detailed output
    
    Returns:
        dict with prediction results
    """
    # Default model path
    if model_path is None:
        project_root = Path(__file__).parent.parent
        model_path = project_root / "models" / "best.pt"
    
    model_path = Path(model_path)
    
    if not model_path.exists():
        raise FileNotFoundError(f"Model not found at: {model_path}")
    
    image_path = Path(image_path)
    if not image_path.exists():
        raise FileNotFoundError(f"Image not found at: {image_path}")
    
    # Load model
    if verbose:
        print(f"🔄 Loading model: {model_path}")
    model = YOLO(str(model_path))
    
    # Run prediction
    if verbose:
        print(f"🖼️  Processing image: {image_path}")
    
    results = model.predict(
        source=str(image_path),
        conf=conf,
        verbose=False,
    )
    
    # Extract results
    result = results[0]
    probs = result.probs
    
    # Get class names and probabilities
    class_names = result.names
    top1_idx = probs.top1
    top1_conf = probs.top1conf.item()
    predicted_class = class_names[top1_idx]
    
    # Get all probabilities
    all_probs = {class_names[i]: probs.data[i].item() for i in range(len(class_names))}
    
    if verbose:
        print("\n" + "=" * 50)
        print("📊 PREDICTION RESULTS")
        print("=" * 50)
        print(f"🏷️  Predicted Class: {predicted_class.upper()}")
        print(f"📈 Confidence: {top1_conf * 100:.2f}%")
        print("\n📉 All Probabilities:")
        for cls, prob in sorted(all_probs.items(), key=lambda x: x[1], reverse=True):
            bar = "█" * int(prob * 20)
            print(f"   {cls:8s}: {prob * 100:6.2f}% {bar}")
        print("=" * 50)
    
    return {
        "class_name": predicted_class,
        "confidence": top1_conf,
        "all_probs": all_probs,
        "image_path": str(image_path),
    }


def main():
    parser = argparse.ArgumentParser(description="FreshVision Prediction CLI")
    parser.add_argument("--image", "-i", type=str, required=True, help="Path to input image")
    parser.add_argument("--model", "-m", type=str, default=None, help="Path to model file")
    parser.add_argument("--conf", type=float, default=0.25, help="Confidence threshold")
    
    args = parser.parse_args()
    
    result = predict(
        image_path=args.image,
        model_path=args.model,
        conf=args.conf,
    )
    
    return result


if __name__ == "__main__":
    main()
