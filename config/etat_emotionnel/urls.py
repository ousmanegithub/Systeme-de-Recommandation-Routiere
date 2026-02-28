from django.urls import path
from . import views

urlpatterns = [
    path('<str:session_id>/', views.ajouter_etat_emotionnel, name='etat-emotionnel-ajouter'),
    path('<str:session_id>/lire/', views.lire_etat_emotionnel_view, name='etat-emotionnel-lire'),
]
