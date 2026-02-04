from django.shortcuts import render
from django.views.generic import TemplateView

# Create your views here.

# ++++++++++++++++++++++++++++++
# Index View
# ++++++++++++++++++++++++++++++

class IndexView(TemplateView):
    template_name = 'index.html'