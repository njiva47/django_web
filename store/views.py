from django.shortcuts import render
from .models import Categorie, Produit


def liste_produits(request):
    produits = Produit.objects.all().select_related('categorie')
    return render(request, 'store/liste_produits.html', {'produits': produits})


def produits_par_categorie(request, categorie_id):
    categorie = Categorie.objects.get(id=categorie_id)
    produits = categorie.produits.all()
    return render(request, 'store/produits_categorie.html', {
        'categorie': categorie,
        'produits': produits
    })