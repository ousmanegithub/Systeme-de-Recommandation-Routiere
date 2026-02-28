from django.urls import path
from . import views

urlpatterns = [
    path('session/<str:conducteur_id>/', views.creer_session_view, name='session-creer'),
    path('evenements/<str:session_id>/', views.ajouter_evenements, name='evenements-ajouter'),
    path('evenements/<str:session_id>/lire/', views.lire_evenements_view, name='evenements-lire'),
]
