from django.db import models

class Project(models.Model):
    # On définit les champs qui correspondent EXACTEMENT à votre table SQL 'projects'
    title = models.CharField(max_length=100)
    description = models.TextField(blank=True, null=True)
    technology = models.CharField(max_length=50, blank=True, null=True)
    url = models.CharField(max_length=200, blank=True, null=True)

    class Meta:
        # Cette ligne est cruciale : elle dit à Django d'utiliser VOTRE table existante 'projects'
        # au lieu d'en créer une nouvelle qui s'appellerait 'portfolio_project'
        db_table = 'projects'
        # On dit à Django que la table est déjà gérée par nous (pas de migrations automatiques)
        managed = False

    def __str__(self):
        return self.title
