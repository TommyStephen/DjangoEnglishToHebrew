from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),  # root URL
    path('category/<int:category_id>/', views.sentences_by_category, name='sentences_by_category'),
    path("generate-audio/", views.generate_audio, name="generate_audio"),
]