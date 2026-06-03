from config import PPE_CLASSES, VIOLATION_CLASSES

def calculate_stats(results, model):

    with_ppe = 0
    without_ppe = 0

    for box in results[0].boxes:

        cls_id = int(box.cls)
        label = model.names[cls_id]

        if label in PPE_CLASSES:
            with_ppe += 1

        if label in VIOLATION_CLASSES:
            without_ppe += 1

    total = with_ppe + without_ppe

    if total > 0:
        score = (with_ppe / total) * 100
    else:
        score = 0

    return with_ppe, without_ppe, score