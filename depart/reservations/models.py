# À vous : les modèles de Campus (parties A et C).
from django.db import models
from django.urls import reverse

class Categories(models.Model):
    nom = models.CharField(max_length=60, unique=True)
    slug = models.SlugField(unique=True)


class Materiels(models.Model):
    reference = models.CharField(max_length=8, unique=True, format='^[A-Z]{2}[0-9]{6}$')
    nom = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    categorie = models.ForeignKey(Categories, on_delete=models.PROTECT, related_name='materiels')
    # etat= models.TextChoices('Etat', [('en_service', 'En service'), ('maintenance', 'En maintenance')], default='en_service')
    class Etat(models.TextChoices):
        EN_SERVICE = 'En service'
        MAINTENANCE = 'En maintenance'
        RETIRE = 'Retiré'

    etat = models.CharField(choices = Etat, default = Etat.EN_SERVICE)

class Meta:
  ordering = ("nom", "reference")
 
  def __str__(self):
    return f"{self.nom} ({self.reference})"
 
  def get_absolute_url(self):
    return reverse (
        "reservations:materiel",
        args={"reference": self.reference},
    )