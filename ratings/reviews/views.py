from django.shortcuts import render
from django.views.generic.base import TemplateView
from django.views.generic import ListView, DetailView
from django.views.generic.edit import CreateView

from reviews.models import Review
from .forms import ReviewForm

# Create your views here.
class ReviewView(CreateView) :
    model = review
    form_class = ReviewForm
    template_name = "" #pendiente
    success_url = "/thank-u"  #pendiente    