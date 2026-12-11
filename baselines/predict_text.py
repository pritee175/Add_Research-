"""Live inference using the existing TF-IDF branch; JSON stdin, no fit/network."""
import json
import pathlib
import sys

import joblib
from fused_model import FusedModel


def predict(text):
    if not isinstance(text,str) or not text.strip():raise ValueError('Non-empty text required')
    model=joblib.load(pathlib.Path(__file__).resolve().parent/'models/model_all.joblib')
    label,p,parts=model.predict(text=text)
    pos,neg=model.top_words(text)
    return dict(pred=label,p=round(p,6),parts=parts,pos=pos,neg=neg,neighbours=[],prediction_mode='live text-only',
                note='Existing text branch of the all-112-ad model; no images, no retraining, probability is not calibrated confidence.')


if __name__=='__main__':
    data=json.load(sys.stdin);print(json.dumps(predict(data.get('text')),ensure_ascii=True))
