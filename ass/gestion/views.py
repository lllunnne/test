
from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required


# INSCRIPTION


def inscription_utilisateur(request):
    if request.method == 'POST':
        nom_utilisateur = request.POST.get('username')
        email = request.POST.get('email')
        mot_de_passe = request.POST.get('password')
        confirmation = request.POST.get('confirm_password')

        # 1. Vérifier que les mots de passe correspondent
        if mot_de_passe != confirmation:
            messages.error(request, "Les mots de passe ne correspondent pas.")
            return render(request, 'gestion/inscription.html')

        # 2. Vérifier que le nom d'utilisateur est disponible
        if User.objects.filter(username=nom_utilisateur).exists():
            messages.error(request, "Ce nom d'utilisateur est déjà utilisé.")
            return render(request, 'gestion/inscription.html')

        # 3. Créer l'utilisateur
        user = User.objects.create_user(
            username=nom_utilisateur,
            email=email,
            password=mot_de_passe
        )

        # 4. Connecter automatiquement l'utilisateur
        login(request, user)
        return redirect('accueil')

    return render(request, 'gestion/inscription.html')


# CONNEXION

def connexion_utilisateur(request):
    if request.method == 'POST':
        nom_utilisateur = request.POST.get('username')
        mot_de_passe = request.POST.get('password')

        # Vérifier les identifiants
        user = authenticate(
            request,
            username=nom_utilisateur,
            password=mot_de_passe
        )

        if user is not None:
            login(request, user)
            return redirect('accueil')
        else:
            messages.error(
                request,
                "Nom d'utilisateur ou mot de passe incorrect."
            )

    return render(request, 'gestion/connexion.html')


# DECONNEXION
@login_required
def deconnexion_utilisateur(request):
    if request.method == 'POST':
        logout(request)
        return redirect('connexion')

    return redirect('accueil')

# ACCUEIL


@login_required
def accueil(request):
    return render(request, 'gestion/accueil.html')
