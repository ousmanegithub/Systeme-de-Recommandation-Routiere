from django.urls import path
from . import views

urlpatterns = [
    path('', views.liste_conducteur_random, name='conducteur-random'),
    path('creer/', views.creer_conducteur_view, name='conducteur-creer'),
    path('<str:conducteur_id>/', views.detail_conducteur, name='conducteur-detail'),
]
