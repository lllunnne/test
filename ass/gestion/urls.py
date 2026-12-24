from django.urls import path
from . import views

urlpatterns = [
    path('', views.accueil, name='accueil'),
    path('connexion/', views.connexion_utilisateur, name='connexion'),
    path('inscription/', views.inscription_utilisateur, name='inscription'),
    path('deconnexion/', views.deconnexion_utilisateur, name='deconnexion'),
]