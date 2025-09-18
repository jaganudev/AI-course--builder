from django.urls import path
from .views import home, create_topic

urlpatterns = [
    path("", home, name="home"),
    path("generate/", create_topic, name="generate_content"),
]
