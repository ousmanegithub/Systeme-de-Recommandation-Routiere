from django.urls import path
from . import views

urlpatterns = [
    path('<str:session_id>/', views.ajouter_environnement, name='environnement-ajouter'),
    path('<str:session_id>/lire/', views.lire_environnement_view, name='environnement-lire'),
]
