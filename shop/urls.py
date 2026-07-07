from django.urls import path
from .views import HomeView, AboutView, ProductCreateView

urlpatterns = [
     path('', HomeView.as_view(), name='home'),
     path('about/', AboutView.as_view(), name='about'),
     path('add-product/', ProductCreateView.as_view(), name='add_product'),
]