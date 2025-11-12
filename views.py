"""
Views for cms module.
"""
from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
# from .models import ExampleModel


# Add your views here
# Example function-based view:
# @login_required
# def index(request):
#     return render(request, 'cms/index.html', {})


# Example class-based view:
# class ExampleListView(ListView):
#     model = ExampleModel
#     template_name = 'cms/example_list.html'
#     context_object_name = 'items'
#     paginate_by = 20
