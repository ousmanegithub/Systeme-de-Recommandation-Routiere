"""
URL configuration for config project — Système de Recommandation Routière.
"""
from django.contrib import admin
from django.urls import path, include
from rest_framework.decorators import api_view
from rest_framework.response import Response

from config import views_templates as tv


@api_view(['GET'])
def api_root(request):
    """Point d'entrée de l'API."""
    return Response({
        "projet": "Système Intelligent de Recommandation Routière",
        "version": "1.0",
        "endpoints": {
            "conducteurs": "/api/conducteurs/",
            "dynamique_conduite": "/api/conduite/",
            "environnement": "/api/environnement/",
            "etat_emotionnel": "/api/emotion/",
            "risque_recommandation": "/api/risque/",
            "systeme_ia": "/api/ia/",
            "admin": "/admin/",
        }
    })


urlpatterns = [
    # ── Interface de visualisation ──────────────────────────
    path('', tv.dashboard, name='dashboard'),
    path('simulation/', tv.simulation, name='simulation'),
    path('conducteurs/', tv.conducteurs, name='conducteurs'),
    path('analyse/', tv.analyse, name='analyse'),
    path('historique/', tv.historique, name='historique'),
    path('resultat/', tv.resultat, name='resultat'),

    # ── Administration ──────────────────────────────────────
    path('admin/', admin.site.urls),

    # ── API REST ────────────────────────────────────────────
    path('api/', api_root, name='api-root'),
    path('api/conducteurs/', include('conducteurs.urls')),
    path('api/conduite/', include('dynamique_conduite.urls')),
    path('api/environnement/', include('environnement_routier.urls')),
    path('api/emotion/', include('etat_emotionnel.urls')),
    path('api/risque/', include('risque_recommandation.urls')),
    path('api/ia/', include('systeme_ia.urls')),
]
