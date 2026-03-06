from django.db import models
from django.utils.text import slugify

class SiteSetting(models.Model):
    assembly_name = models.CharField(max_length=200, default="Agona West Municipal Assembly")
    phone_primary = models.CharField(max_length=20)
    phone_secondary = models.CharField(max_length=20, blank=True, null=True)
    email = models.EmailField()
    physical_address = models.TextField()
    digital_address = models.CharField(max_length=50, help_text="GhanaPost GPS")
    facebook_url = models.URLField(blank=True, null=True)
    youtube_url = models.URLField(blank=True, null=True)
    
    class Meta:
        verbose_name = "Site Setting"
        verbose_name_plural = "Site Settings"

    def __str__(self):
        return "Global Site Configuration"

class Leadership(models.Model):
    ROLE_CHOICES = [
        ('MCE', 'Municipal Chief Executive'),
        ('MCD', 'Municipal Coordinating Director'),
        ('MP', 'Member of Parliament'),
        ('PM', 'Presiding Member'),
    ]
    name = models.CharField(max_length=150)
    role = models.CharField(max_length=3, choices=ROLE_CHOICES)
    bio = models.TextField(blank=True, null=True)
    profile_image = models.ImageField(upload_to='leadership/')
    order = models.PositiveIntegerField(default=0, help_text="Order in which they appear on the site")

    class Meta:
        ordering = ['order']
        verbose_name_plural = "Leadership Profiles"

    def __str__(self):
        return f"{self.name} - {self.get_role_display()}"

class Department(models.Model):
    name = models.CharField(max_length=150)
    slug = models.SlugField(unique=True, blank=True)
    description = models.TextField()
    head_of_department = models.CharField(max_length=150, blank=True, null=True)
    featured_image = models.ImageField(upload_to='departments/', blank=True, null=True)

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name

class Service(models.Model):
    title = models.CharField(max_length=150)
    slug = models.SlugField(unique=True, blank=True)
    description = models.TextField()
    requirements = models.TextField(blank=True, null=True)
    icon_image = models.ImageField(upload_to='services/icons/', blank=True, null=True)

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.title

class Project(models.Model):
    STATUS_CHOICES = [
        ('PLANNED', 'Planned'),
        ('ONGOING', 'Ongoing'),
        ('COMPLETED', 'Completed'),
    ]
    title = models.CharField(max_length=250)
    slug = models.SlugField(unique=True, blank=True)
    description = models.TextField()
    status = models.CharField(max_length=15, choices=STATUS_CHOICES, default='ONGOING')
    location = models.CharField(max_length=150)
    main_image = models.ImageField(upload_to='projects/')
    start_date = models.DateField(blank=True, null=True)
    completion_date = models.DateField(blank=True, null=True)

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.title} ({self.get_status_display()})"

class NewsArticle(models.Model):
    title = models.CharField(max_length=250)
    slug = models.SlugField(unique=True, blank=True)
    excerpt = models.TextField(help_text="Short summary for the homepage feed")
    content = models.TextField()
    main_image = models.ImageField(upload_to='news/')
    published_date = models.DateField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-published_date']
        verbose_name = "News Article"

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.title

class PublicNotice(models.Model):
    title = models.CharField(max_length=250)
    description = models.TextField()
    active_from = models.DateField()
    active_until = models.DateField(help_text="When should this notice stop showing?")
    attachment = models.FileField(upload_to='notices/', blank=True, null=True)

    class Meta:
        ordering = ['-active_from']

    def __str__(self):
        return self.title

class Document(models.Model):
    CATEGORY_CHOICES = [
        ('BUDGET', 'Budgets & Fee Fixing'),
        ('BYELAW', 'Bye-Laws'),
        ('PLAN', 'Development Plans (MTDP)'),
        ('REPORT', 'Annual Reports'),
        ('OTHER', 'Other Documents'),
    ]
    title = models.CharField(max_length=200)
    category = models.CharField(max_length=10, choices=CATEGORY_CHOICES)
    file = models.FileField(upload_to='documents/')
    uploaded_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.title} ({self.get_category_display()})"

class GalleryImage(models.Model):
    """Photo gallery for Assembly events and activities."""
    title = models.CharField(max_length=200, help_text="E.g., Commissioning of New Market")
    image = models.ImageField(upload_to='gallery/')
    description = models.TextField(blank=True, null=True)
    uploaded_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-uploaded_at']
        verbose_name = "Gallery Image"
        verbose_name_plural = "Gallery Images"

    def __str__(self):
        return self.title