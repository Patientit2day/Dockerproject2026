from django.db.models.signals import post_save, post_delete, post_migrate
from django.dispatch import receiver
from .models import Terroriste
from .recognition import train_model

@receiver([post_save, post_delete], sender=Terroriste)
def retrain_model(sender, **kwargs):
    # Entraînement synchrone (peut être lent, mais simple)
    train_model()

@receiver(post_migrate)
def train_after_migrate(sender, **kwargs):
    if sender.name == 'api':
        train_model()