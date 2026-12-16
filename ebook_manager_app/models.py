
from django.db import models
from django.contrib.auth.models import User


# ==========================================
# 1. MODEL GENRE
# ==========================================

class Genre(models.Model):

    name = models.CharField(
        max_length=100,
        unique=True,
        verbose_name="Nom du genre"
    )

    description = models.TextField(
        blank=True,
        null=True,
        verbose_name="Description"
    )

    class Meta:
        verbose_name = "Genre"
        verbose_name_plural = "Genres"
        ordering = ['name']

    def __str__(self):
        return self.name


# ==========================================
# 2. MODEL BOOK
# ==========================================

class Book(models.Model):

    # Formats disponibles
    FORMAT_CHOICES = [
        ('PDF', 'PDF'),
        ('EPUB', 'EPUB'),
        ('MOBI', 'MOBI'),
        ('OTHER', 'Autre'),
    ]

    # Statuts de lecture
    STATUS_CHOICES = [
        ('TO_READ', 'À lire'),
        ('READING', 'En cours de lecture'),
        ('COMPLETED', 'Terminé'),
    ]

    # Utilisateur propriétaire du livre
    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='books',
        verbose_name="Utilisateur"
    )

    # Informations du livre
    title = models.CharField(
        max_length=200,
        verbose_name="Titre"
    )

    author = models.CharField(
        max_length=150,
        verbose_name="Auteur"
    )

    # Genre du livre
    genre = models.ForeignKey(
        Genre,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='books',
        verbose_name="Genre"
    )

    # Format du fichier
    file_format = models.CharField(
        max_length=10,
        choices=FORMAT_CHOICES,
        default='PDF',
        verbose_name="Format du fichier"
    )

    # Statut de lecture
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='TO_READ',
        verbose_name="Statut de lecture"
    )

    # Description du livre
    description = models.TextField(
        blank=True,
        null=True,
        verbose_name="Description"
    )

    # Gestion des favoris
    is_favorite = models.BooleanField(
        default=False,
        verbose_name="Favori"
    )

    # Date d'ajout du livre
    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name="Date d'ajout"
    )

    # Date de dernière modification
    updated_at = models.DateTimeField(
        auto_now=True,
        verbose_name="Dernière modification"
    )

    class Meta:
        verbose_name = "Livre"
        verbose_name_plural = "Livres"
        ordering = ['-created_at']

    def __str__(self):
        return self.title