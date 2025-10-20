
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel


from pred.image_classifier import run_classifier

app = FastAPI(title="Traffic Sign Classifier API")


app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
    allow_credentials=True,
)

class Img(BaseModel):
    # Örnek: { "img_path": "C:\\\\Users\\\\Saliha Meryem\\\\Desktop\\\\00030.png" }
    img_path: str

@app.get("/")
def root():
    return {"msg": "OK"}

@app.post("/predict/tf/")
def predict_tf(body: Img):
    try:
        label, prob = run_classifier(body.img_path)
        return {
            "predicted_label": label,
            "probability": prob,
        }
    except FileNotFoundError as e:
        raise HTTPException(status_code=404, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
