from django.shortcuts import render
from django.apps import apps
import numpy as np

from .forms import PredictionForm

# Get model loaded in AppConfig
model = apps.get_app_config("predictor").model

def predict_sales(request):
    form = PredictionForm(request.POST or None)
    prediction = None

    if request.method == "POST" and form.is_valid() and model is not None:
        advertising_spend = float(form.cleaned_data["advertising_spend"])
        predicted_value = model.predict(np.array([[advertising_spend]]))
        prediction = round(predicted_value[0], 2)

    return render(request, "predictor/index.html", {
        "form": form,
        "prediction": prediction,
    })
