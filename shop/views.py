from django.shortcuts import render
from django.views.generic import TemplateView, CreateView, UpdateView, DeleteView
from .models import Product
from .forms import ProductForm

class HomeView(TemplateView):
     template_name = 'shop/home.html'

     def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['products'] = Product.objects.all().order_by('-created_at')
        return context
     

class AboutView(TemplateView):
     template_name = 'shop/about.html'


class ProductCreateView(CreateView):
     model = Product
     form_class = ProductForm
     template_name = 'shop/form.html'
     success_url = '/'
     
     def form_valid(self, form):
          response = super().form_valid(form)
          return response