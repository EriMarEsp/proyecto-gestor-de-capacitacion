from django import forms
from .models import Review

class ReviewForm(forms.ModelForm) :
    class Meta :
        model = Review
        fields = "__all__"
        labels = {
            "user_name" : "Tu nombre",
            "review_text" : "Tu opinión",
            "rating" : "Tu (1-5)",
        }