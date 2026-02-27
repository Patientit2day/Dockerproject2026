from django.db import models

# Create your models here.

from django.db import models
from django.db import models

class Terroriste(models.Model):
    NIVEAU_CHOICES = [
        ('CRITIQUE', 'Critique'),
        ('ELEVE', 'Élevé'),
        ('MOYEN', 'Moyen'),
        ('FAIBLE', 'Faible'),
    ]
    STATUT_CHOICES = [
        ('RECHERCHE', 'Recherché'),
        ('INCARCERE', 'Incarceré'),
        ('ELIMINE', 'Éliminé'),
        ('FUITE', 'En fuite'),
    ]

    nom = models.CharField(max_length=100)
    alias = models.CharField(max_length=200, blank=True, help_text="Surnoms séparés par des virgules")
    date_naissance = models.DateField(null=True, blank=True)
    nationalite = models.CharField(max_length=50, blank=True)
    photo = models.ImageField(upload_to='terroristes/')
    description = models.TextField(help_text="Description générale et crimes")
    signes_particuliers = models.TextField(blank=True)
    niveau_menace = models.CharField(max_length=10, choices=NIVEAU_CHOICES, default='MOYEN')
    statut = models.CharField(max_length=10, choices=STATUT_CHOICES, default='RECHERCHE')
    date_ajout = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.nom