#!/usr/bin/env python3
"""
Training Script for FreshVision YOLOv8 Classification Model
Trains a YOLOv8 classification model to detect fresh vs rotten fruits/vegetables.
"""

import argparse
from pathlib import Path
from ultralytics import YOLO


def train(
    data_dir: str = "data",
    model_name: str = "yolov8n-cls.pt",
    epochs: int = 50,
    imgsz: int = 224,
    batch: int = 32,
    project: str = "runs/classify",
    name: str = "freshvision",
    device: str = "mps",  # Use MPS for Mac GPU acceleration
):
    """
    Train YOLOv8 classification model.
    
    Args:
        data_dir: Path to dataset with train/ and val/ subdirectories
        model_name: Pretrained model to start from
        epochs: Number of training epochs
        imgsz: Input image size
        batch: Batch size
        project: Project folder for saving results
        name: Experiment name
        device: Device to use (mps for Mac GPU, cpu, or cuda)
    """
    # Load pretrained model
    print(f"🚀 Loading model: {model_name}")
    model = YOLO(model_name)
    
    # Train the model
    print(f"📦 Training on dataset: {data_dir}")
    print(f"⚙️  Epochs: {epochs}, Image Size: {imgsz}, Batch: {batch}")
    print(f"🖥️  Device: {device}")
    print("-" * 50)
    
    results = model.train(
        data=data_dir,
        epochs=epochs,
        imgsz=imgsz,
        batch=batch,
        project=project,
        name=name,
        device=device,
        exist_ok=True,
        pretrained=True,
        optimizer="AdamW",
        lr0=0.001,
        lrf=0.01,
        patience=10,  # Early stopping patience
        save=True,
        plots=True,
    )
    
    # Copy best model to models/ directory
    project_root = Path(__file__).parent.parent
    models_dir = project_root / "models"
    models_dir.mkdir(exist_ok=True)
    
    best_model_src = Path(project) / name / "weights" / "best.pt"
    best_model_dst = models_dir / "best.pt"
    
    if best_model_src.exists():
        import shutil
        shutil.copy2(best_model_src, best_model_dst)
        print(f"\n✅ Best model saved to: {best_model_dst}")
    else:
        print(f"\n⚠️  Could not find best.pt at {best_model_src}")
    
    print("\n🎉 Training complete!")
    return results


def main():
    parser = argparse.ArgumentParser(description="Train FreshVision YOLOv8 Model")
    parser.add_argument("--data", type=str, default="data", help="Dataset directory")
    parser.add_argument("--model", type=str, default="yolov8n-cls.pt", help="Base model")
    parser.add_argument("--epochs", type=int, default=50, help="Number of epochs")
    parser.add_argument("--imgsz", type=int, default=224, help="Image size")
    parser.add_argument("--batch", type=int, default=32, help="Batch size")
    parser.add_argument("--device", type=str, default="mps", help="Device (mps/cpu/cuda)")
    
    args = parser.parse_args()
    
    train(
        data_dir=args.data,
        model_name=args.model,
        epochs=args.epochs,
        imgsz=args.imgsz,
        batch=args.batch,
        device=args.device,
    )


if __name__ == "__main__":
    main()
