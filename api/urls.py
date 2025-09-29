from django.urls import path
from . import views

urlpatterns = [
    path("test_openai/", views.test_openai, name="test_openai"),
]
