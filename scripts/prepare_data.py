#!/usr/bin/env python3
"""
Dataset Preparation Script for FreshVision YOLOv8
Restructures the original dataset from item-based folders to binary classification (fresh/rotten).
"""

import os
import shutil
from pathlib import Path
import random

# Configuration
PROJECT_ROOT = Path(__file__).parent.parent
ORIGINAL_TRAIN = PROJECT_ROOT / "dataset" / "Train"
ORIGINAL_TEST = PROJECT_ROOT / "dataset" / "Test"
NEW_DATA_DIR = PROJECT_ROOT / "data"

# Validation split ratio (from training data)
VAL_SPLIT = 0.2
RANDOM_SEED = 42

def prepare_dataset():
    """
    Restructure dataset from:
        dataset/Train/freshapples/, rottenapples/, etc.
    To:
        data/train/fresh/, rotten/
        data/val/fresh/, rotten/
    """
    random.seed(RANDOM_SEED)
    
    # Create output directories
    for split in ["train", "val"]:
        for cls in ["fresh", "rotten"]:
            (NEW_DATA_DIR / split / cls).mkdir(parents=True, exist_ok=True)
    
    # Process training data
    print("📦 Processing training data...")
    fresh_images = []
    rotten_images = []
    
    for folder in ORIGINAL_TRAIN.iterdir():
        if not folder.is_dir() or folder.name.startswith('.'):
            continue
        
        folder_name = folder.name.lower()
        
        for img_file in folder.iterdir():
            if img_file.suffix.lower() in ['.jpg', '.jpeg', '.png', '.bmp', '.webp']:
                if folder_name.startswith('fresh'):
                    fresh_images.append(img_file)
                elif folder_name.startswith('rotten'):
                    rotten_images.append(img_file)
    
    # Shuffle and split
    random.shuffle(fresh_images)
    random.shuffle(rotten_images)
    
    fresh_val_count = int(len(fresh_images) * VAL_SPLIT)
    rotten_val_count = int(len(rotten_images) * VAL_SPLIT)
    
    fresh_val = fresh_images[:fresh_val_count]
    fresh_train = fresh_images[fresh_val_count:]
    rotten_val = rotten_images[:rotten_val_count]
    rotten_train = rotten_images[rotten_val_count:]
    
    # Copy files
    def copy_files(files, dest_dir, label):
        for i, src in enumerate(files):
            # Create unique filename to avoid collisions
            new_name = f"{label}_{i:04d}{src.suffix}"
            dst = dest_dir / new_name
            shutil.copy2(src, dst)
    
    print(f"  → Fresh: {len(fresh_train)} train, {len(fresh_val)} val")
    print(f"  → Rotten: {len(rotten_train)} train, {len(rotten_val)} val")
    
    copy_files(fresh_train, NEW_DATA_DIR / "train" / "fresh", "fresh")
    copy_files(fresh_val, NEW_DATA_DIR / "val" / "fresh", "fresh")
    copy_files(rotten_train, NEW_DATA_DIR / "train" / "rotten", "rotten")
    copy_files(rotten_val, NEW_DATA_DIR / "val" / "rotten", "rotten")
    
    # Process test data (add to validation)
    print("\n📦 Processing test data...")
    test_fresh = 0
    test_rotten = 0
    
    for folder in ORIGINAL_TEST.iterdir():
        if not folder.is_dir() or folder.name.startswith('.'):
            continue
        
        folder_name = folder.name.lower()
        
        for img_file in folder.iterdir():
            if img_file.suffix.lower() in ['.jpg', '.jpeg', '.png', '.bmp', '.webp']:
                if folder_name.startswith('fresh'):
                    new_name = f"test_fresh_{test_fresh:04d}{img_file.suffix}"
                    shutil.copy2(img_file, NEW_DATA_DIR / "val" / "fresh" / new_name)
                    test_fresh += 1
                elif folder_name.startswith('rotten'):
                    new_name = f"test_rotten_{test_rotten:04d}{img_file.suffix}"
                    shutil.copy2(img_file, NEW_DATA_DIR / "val" / "rotten" / new_name)
                    test_rotten += 1
    
    print(f"  → Added from test: {test_fresh} fresh, {test_rotten} rotten")
    
    # Summary
    print("\n✅ Dataset preparation complete!")
    print(f"   Train: {len(list((NEW_DATA_DIR / 'train' / 'fresh').glob('*')))} fresh, "
          f"{len(list((NEW_DATA_DIR / 'train' / 'rotten').glob('*')))} rotten")
    print(f"   Val: {len(list((NEW_DATA_DIR / 'val' / 'fresh').glob('*')))} fresh, "
          f"{len(list((NEW_DATA_DIR / 'val' / 'rotten').glob('*')))} rotten")

if __name__ == "__main__":
    prepare_dataset()
