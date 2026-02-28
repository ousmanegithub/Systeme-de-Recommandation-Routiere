from django.urls import path
from . import views

urlpatterns = [
    path('score/<str:conducteur_id>/', views.score_risque_view, name='score-risque'),
    path('recommandation/<str:conducteur_id>/', views.recommandation_view, name='recommandation'),
]
