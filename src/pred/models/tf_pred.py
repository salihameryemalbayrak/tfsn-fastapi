import cv2
import numpy as np
import tensorflow as tf
from pathlib import Path

classes = {
    1:'Speed limit (20km/h)', 2:'Speed limit (30km/h)', 3:'Speed limit (50km/h)',
    4:'Speed limit (60km/h)', 5:'Speed limit (70km/h)', 6:'Speed limit (80km/h)',
    7:'End of speed limit (80km/h)', 8:'Speed limit (100km/h)', 9:'Speed limit (120km/h)',
    10:'No passing', 11:'No passing veh over 3.5 tons', 12:'Right-of-way at intersection',
    13:'Priority road', 14:'Yield', 15:'Stop', 16:'No vehicles',
    17:'Veh > 3.5 tons prohibited', 18:'No entry', 19:'General caution',
    20:'Dangerous curve left', 21:'Dangerous curve right', 22:'Double curve',
    23:'Bumpy road', 24:'Slippery road', 25:'Road narrows on the right',
    26:'Road work', 27:'Traffic signals', 28:'Pedestrians', 29:'Children crossing',
    30:'Bicycles crossing', 31:'Beware of ice/snow', 32:'Wild animals crossing',
    33:'End speed + passing limits', 34:'Turn right ahead', 35:'Turn left ahead',
    36:'Ahead only', 37:'Go straight or right', 38:'Go straight or left',
    39:'Keep right', 40:'Keep left', 41:'Roundabout mandatory',
    42:'End of no passing', 43:'End no passing veh > 3.5 tons'
}


def inference(img_path):
    
    ckpt_path = Path("model/traffic_signs_model_roi.keras")
    
    if not ckpt_path.exists():
        raise FileNotFoundError(f"Model dosyası bulunamadı: {ckpt_path}")
    
    model = tf.keras.models.load_model(ckpt_path, compile=False)

    img = cv2.imread(str(img_path))
    if img is None:
        raise FileNotFoundError(f"Görsel bulunamadı: {img_path}")

    img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    img = cv2.resize(img, (32, 32), interpolation=cv2.INTER_AREA)
    img = img.astype("float32") / 255.0
    img = np.expand_dims(img, axis=0)

    probs = model.predict(img, verbose=0)[0]
    pred_id = int(np.argmax(probs)) + 1
    pred_prob = float(probs[pred_id - 1])
    pred_label = classes.get(pred_id, f"class_{pred_id}")

    return pred_label, pred_prob
