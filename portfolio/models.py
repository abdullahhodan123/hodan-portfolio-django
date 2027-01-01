from django.db import models


class Project(models.Model):
    """A portfolio project shown in the Selected Work section."""

    class Status(models.TextChoices):
        LIVE = "live", "Live"
        IN_PRODUCTION = "in_production", "In production"
        COMPLETED = "completed", "Completed"

    title = models.CharField(max_length=200)
    slug = models.SlugField(max_length=220, unique=True)
    description = models.TextField()
    tech_stack = models.CharField(
        max_length=300,
        help_text="Comma-separated, e.g. Django, React, PostgreSQL",
    )
    live_url = models.URLField(blank=True)
    image = models.ImageField(
        upload_to="projects/",
        blank=True,
        help_text="Optional uploaded screenshot. Seeded projects use static images.",
    )
    static_image = models.CharField(
        max_length=300,
        blank=True,
        help_text="Optional path under static/, e.g. images/project-swad-ghar.png",
    )
    status = models.CharField(
        max_length=20, choices=Status.choices, default=Status.COMPLETED
    )
    sort_order = models.PositiveIntegerField(default=0)
    is_published = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["sort_order", "title"]

    def __str__(self):
        return self.title

    @property
    def tech_list(self):
        return [t.strip() for t in self.tech_stack.split(",") if t.strip()]


class ContactMessage(models.Model):
    """A message sent through the public contact form."""

    name = models.CharField(max_length=120)
    email = models.EmailField()
    subject = models.CharField(max_length=200, blank=True)
    message = models.TextField()
    is_read = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.name} <{self.email}> — {self.created_at:%Y-%m-%d %H:%M}"
