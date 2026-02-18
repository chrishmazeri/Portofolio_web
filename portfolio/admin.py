from django.contrib import admin
from .models import Project

# Enregistre le modèle Project pour qu'il soit visible dans l'interface admin
admin.site.register(Project)
