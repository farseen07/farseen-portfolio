from django.contrib import admin
from unfold.admin import ModelAdmin
from .models import (
    Project,
    ContactMessage,
    Profile,
    Skill,
    Experience,
    Certificate,
    SocialLink,
)


@admin.register(Project)
class ProjectAdmin(ModelAdmin):
    list_display = ('title', 'tech_stack', 'created_at')
    search_fields = ('title', 'tech_stack')


@admin.register(ContactMessage)
class ContactMessageAdmin(ModelAdmin):
    list_display = ('name', 'email', 'subject', 'sent_at')
    readonly_fields = ('name', 'email', 'subject', 'message', 'sent_at')


@admin.register(Profile)
class ProfileAdmin(ModelAdmin):
    list_display = ('name', 'tagline')


@admin.register(Skill)
class SkillAdmin(ModelAdmin):
    list_display = ('name', 'category')
    list_filter = ('category',)
    search_fields = ('name',)


@admin.register(Experience)
class ExperienceAdmin(ModelAdmin):
    list_display = ('entry_type', 'title', 'organization')
    list_filter = ('entry_type',)


@admin.register(Certificate)
class CertificateAdmin(ModelAdmin):
    list_display = ('title', 'cert_type', 'issuer')
    list_filter = ('cert_type',)


@admin.register(SocialLink)
class SocialLinkAdmin(ModelAdmin):
    list_display = ('platform', 'url')