from django.contrib import messages
from django.shortcuts import render, redirect
from .models import (
    Profile,
    Skill,
    Project,
    Experience,
    Certificate,
    SocialLink,
    ContactMessage,
)


def home(request):
    context = {
        'profile': Profile.objects.first(),
        'skills': Skill.objects.all(),
        'projects': Project.objects.all().order_by('-created_at'),
        'experiences': Experience.objects.all(),
        'certificates': Certificate.objects.all(),
        'social_links': SocialLink.objects.all(),
    }
    return render(request, 'portfolio/index.html', context)


def contact(request):
    if request.method == 'POST':
        ContactMessage.objects.create(
            name=request.POST.get('name', '').strip(),
            email=request.POST.get('email', '').strip(),
            subject=request.POST.get('subject', '').strip(),
            message=request.POST.get('message', '').strip(),
        )
        messages.success(request, 'Message sent. Thanks for reaching out.')
    return redirect('/#contact')