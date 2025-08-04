from django import forms

class PredictionForm(forms.Form):
    advertising_spend = forms.DecimalField(
        label="Advertising Spend ($)",
        min_value=0,
        max_value=100,
        decimal_places=2,
        max_digits=10,
        widget=forms.NumberInput(attrs={
            "step": "0.01",
            "min": "0",
            "max": "100",
            "required": True,
            "class": "form-control mb-3",
            "placeholder": "e.g. 50",
        }),
    )
