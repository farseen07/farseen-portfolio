from django.db import models


class Project(models.Model):
    title = models.CharField(max_length=120)
    short_description = models.CharField(max_length=250)
    full_description = models.TextField(blank=True)
    tech_stack = models.CharField(max_length=200, help_text="Comma-separated, e.g. Python, Django, AWS")
    image = models.ImageField(upload_to='projects/', blank=True, null=True)
    github_url = models.URLField(blank=True)
    live_url = models.URLField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def tech_list(self):
        return [t.strip() for t in self.tech_stack.split(',') if t.strip()]

    def __str__(self):
        return self.title


class ContactMessage(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    subject = models.CharField(max_length=150, blank=True)
    message = models.TextField()
    sent_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} - {self.subject or 'Message'}"


class Profile(models.Model):
    name = models.CharField(max_length=120, default="Farseen Chuhe")
    tagline = models.CharField(max_length=200, default="Developer & Trader · Hubballi")
    hero_bio = models.TextField(blank=True)
    about_text = models.TextField(blank=True)
    education_summary = models.CharField(max_length=200, blank=True)
    internship_summary = models.CharField(max_length=200, blank=True)
    focus_areas = models.CharField(max_length=200, blank=True)
    trading_text = models.TextField(blank=True)

    def __str__(self):
        return self.name


class Skill(models.Model):
    CATEGORY_CHOICES = [
        ('Languages', 'Languages'),
        ('Frontend', 'Frontend'),
        ('Backend', 'Backend'),
        ('Databases', 'Databases'),
        ('Cloud & DevOps', 'Cloud & DevOps'),
        ('AI', 'AI'),
    ]
    category = models.CharField(max_length=50, choices=CATEGORY_CHOICES)
    name = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.category}: {self.name}"


class Experience(models.Model):
    TYPE_CHOICES = [
        ('Internship', 'Internship'),
        ('Education', 'Education'),
    ]
    entry_type = models.CharField(max_length=30, choices=TYPE_CHOICES)
    title = models.CharField(max_length=200)
    organization = models.CharField(max_length=200)

    def __str__(self):
        return f"{self.entry_type} — {self.title}"


class Certificate(models.Model):
    title = models.CharField(max_length=200)
    issuer = models.CharField(max_length=150, blank=True)
    cert_type = models.CharField(max_length=50, default="Certification")
    file = models.FileField(upload_to='certificates/', blank=True, null=True)
    url = models.URLField(blank=True)

    def __str__(self):
        return self.title


class SocialLink(models.Model):
    platform = models.CharField(max_length=50)
    url = models.URLField()

    def __str__(self):
        return self.platform