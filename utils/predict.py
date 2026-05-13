from ultralytics import YOLO

model = YOLO(
    "agri_sect_model/runs/classify/train_yolo11l/weights/best.pt"
)

CONFIDENCE_THRESHOLD = 0.85


def predict_insect(image_path):

    results = model(image_path)

    probs = results[0].probs

    top1_index = probs.top1

    confidence = float(probs.top1conf)

    class_name = results[0].names[top1_index]

    print("PREDICTED RAW:", class_name)
    print("CONFIDENCE:", confidence)

    # ---------------- TOP 3 PREDICTIONS ----------------

    top5_indices = probs.top5

    top_predictions = []

    for idx in top5_indices[:3]:

        insect = results[0].names[idx]

        score = float(probs.data[idx])

        top_predictions.append(
            (insect, round(score, 4))
        )

    # ---------------- LOW CONFIDENCE ----------------

    if confidence < CONFIDENCE_THRESHOLD:

        return "Unknown", confidence, top_predictions

    return class_name, confidence, top_predictions