"""
Vues de rendu des templates (interface de visualisation).
Chaque vue transmet simplement la variable active_page au template
pour la mise en surbrillance dans la sidebar.
"""
from django.shortcuts import render


def dashboard(request):
    return render(request, 'dashboard.html', {'active_page': 'dashboard'})


def simulation(request):
    return render(request, 'simulation.html', {'active_page': 'simulation'})


def conducteurs(request):
    return render(request, 'conducteurs.html', {'active_page': 'conducteurs'})


def analyse(request):
    return render(request, 'analyse.html', {'active_page': 'analyse'})


def historique(request):
    return render(request, 'historique.html', {'active_page': 'historique'})


def resultat(request):
    return render(request, 'resultat.html', {'active_page': 'analyse'})
