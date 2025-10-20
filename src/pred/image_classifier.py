
from pathlib import Path
from pred.models.tf_pred import inference

def run_classifier(img_path: str):
    p = Path(img_path)
    if not p.exists() or not p.is_file():
        raise FileNotFoundError(f"Görsel bulunamadı: {img_path}")

    label, prob = inference(str(p))
    return label, prob
