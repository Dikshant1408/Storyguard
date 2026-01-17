import csv
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score

def evaluate(results_csv, ground_truth):
    """
    ground_truth: dict {story_id: label}
    """

    y_true = []
    y_pred = []

    with open(results_csv, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            sid = int(row["story_id"])
            if sid in ground_truth:
                y_true.append(ground_truth[sid])
                y_pred.append(int(row["prediction"]))

    print("Accuracy :", accuracy_score(y_true, y_pred))
    print("Precision:", precision_score(y_true, y_pred))
    print("Recall   :", recall_score(y_true, y_pred))
    print("F1 Score :", f1_score(y_true, y_pred))
