from django.db import models

class Project(models.Model):
    title = models.CharField(max_length=120)
    summary = models.CharField(max_length=250)
    description = models.TextField(blank=True)
    image = models.ImageField(upload_to="projects/", blank=True)
    tech_stack = models.CharField(max_length=200, help_text="Comma-separated")
    live_url = models.URLField(blank=True)
    repo_url = models.URLField(blank=True)
    featured = models.BooleanField(default=False)
    created = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created"]

    def __str__(self):
        return self.title