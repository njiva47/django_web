from django.core.management.base import BaseCommand
from blog.models import Article
from store.models import Categorie, Produit
from django.contrib.auth.models import User

class Command(BaseCommand):
    help = "Peuple la base de données avec des données de test"

    def handle(self, *args, **kwargs):
        # --- Blog ---
        Article.objects.create(
            titre="Premier article",
            contenu="Ceci est le contenu du premier article de test."
        )
        Article.objects.create(
            titre="Deuxième article",
            contenu="Un autre article pour tester l'affichage."
        )

        # --- Store ---
        cat_electronique = Categorie.objects.create(nom="Électronique")
        cat_vetements = Categorie.objects.create(nom="Vêtements")

        Produit.objects.create(nom="Ordinateur portable", prix=899.99, categorie=cat_electronique)
        Produit.objects.create(nom="Casque audio", prix=59.99, categorie=cat_electronique)
        Produit.objects.create(nom="T-shirt", prix=19.99, categorie=cat_vetements)

        # --- Utilisateur pour les commandes ---
        if not User.objects.filter(username="testuser").exists():
            User.objects.create_user(username="testuser", password="test1234")

        self.stdout.write(self.style.SUCCESS("Base de données peuplée avec succès !"))