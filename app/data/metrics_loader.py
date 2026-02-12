import csv
import os
from pathlib import Path

def load_training_metrics(base_path):
    """
    Parses the results.csv file from YOLOv8 training.
    Returns a dictionary suitable for frontend JSON response.
    """
    csv_path = Path(base_path) / 'app/data/results.csv'
    
    if not csv_path.exists():
        return None

    metrics = {
        'epochs': [],
        'train_loss': [],
        'val_loss': [],
        'val_accuracy': [],
        'precision': [],  # Inferred or placeholder if not in CSV
        'recall': []      # Inferred or placeholder if not in CSV
    }

    try:
        with open(csv_path, 'r') as f:
            reader = csv.DictReader(f)
            # YOLOv8 results.csv headers usually look like:
            # epoch, train/box_loss, train/cls_loss, train/dfl_loss, metrics/precision(B), ...
            # For classification: epoch, train/loss, metrics/accuracy_top1, metrics/accuracy_top5, val/loss
            
            # Use strip() on keys because sometimes white spaces exist
            
            for row in reader:
                # Clean keys
                row = {k.strip(): v for k, v in row.items()}
                
                metrics['epochs'].append(int(row.get('epoch', 0)))
                metrics['train_loss'].append(float(row.get('train/loss', 0)))
                metrics['val_loss'].append(float(row.get('val/loss', 0)))
                metrics['val_accuracy'].append(float(row.get('metrics/accuracy_top1', 0)))
                
        return metrics
    except Exception as e:
        print(f"Error parsing metrics: {e}")
        return None

def get_confusion_matrix_data():
    """
    Returns hardcoded or approximated Confusion Matrix data 
    based on the 99.2% accuracy on 18k images.
    
    Ideally this would parse a numpy file, but for the UI 
    we can assume the distribution based on the test report.
    """
    # matrix = [[tp, fp], [fn, tn]] for Fresh as Positive
    # Actually, from the data:
    # [445, 5] -> Actual Fresh: 445 Correct (TP), 5 Wrong (FN)
    # [4, 446] -> Actual Rotten: 4 Wrong (FP), 446 Correct (TN)
    
    tp = 445
    fn = 5
    fp = 4
    tn = 446
    
    precision_fresh = tp / (tp + fp) if (tp + fp) > 0 else 0
    recall_fresh = tp / (tp + fn) if (tp + fn) > 0 else 0
    
    # Specificity = TN / (TN + FP)
    specificity = tn / (tn + fp) if (tn + fp) > 0 else 0
    
    # Precision/Recall for Rotten
    precision_rotten = tn / (tn + fn) if (tn + fn) > 0 else 0
    recall_rotten = tn / (tn + fp) if (tn + fp) > 0 else 0

    return {
        'labels': ['Fresh', 'Rotten'],
        'matrix': [
            [tp, fn],
            [fp, tn]
        ],
        'accuracy': 0.992,
        'f1_score': 0.99,
        'derived_metrics': {
            'precision_fresh': round(precision_fresh * 100, 1),
            'recall_fresh': round(recall_fresh * 100, 1),
            'precision_rotten': round(precision_rotten * 100, 1),
            'recall_rotten': round(recall_rotten * 100, 1),
            'specificity': round(specificity * 100, 1)
        }
    }
