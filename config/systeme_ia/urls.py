from django.urls import path
from . import views

urlpatterns = [
    path('simulation/', views.analyser_session_complete, name='ia-simulation'),
    path('analyse/comportement/', views.analyser_comportement_view, name='ia-comportement'),
    path('analyse/sentiment/', views.analyser_sentiment_view, name='ia-sentiment'),
    path('analyse/environnement/', views.analyser_environnement_view, name='ia-environnement'),
]
