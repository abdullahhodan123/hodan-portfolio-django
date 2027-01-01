"""Seed the seven real portfolio projects. Safe to run repeatedly (idempotent)."""
from django.core.management.base import BaseCommand

from portfolio.models import Project

PROJECTS = [
    {
        "slug": "amar-bazar-ecommerce-business-management",
        "title": "Amar Bazar — E-Commerce & Business Management System",
        "description": (
            "Online grocery store with guest checkout and cash on delivery, "
            "order tracking, manual phone/Facebook orders, sales and profit "
            "reports, and a fully dynamic admin — responsive on every device."
        ),
        "tech_stack": "Python, Django, PostgreSQL, Cloudinary, HTML, CSS, JavaScript, Responsive Design",
        "live_url": "https://amar-bazar-django.vercel.app",
        "static_image": "images/project-amar-bazar.png",
        "status": Project.Status.LIVE,
        "sort_order": 1,
    },
    {
        "slug": "research-team-bioinformatics-website",
        "title": "Research Team — Bioinformatics Research Website",
        "description": (
            "Dynamic website for a bioinformatics research team — research, "
            "projects, publications, team, courses with enrolment, services "
            "and careers, all managed from the admin (CMS)."
        ),
        "tech_stack": "Python, Django, PostgreSQL, HTML, CSS, JavaScript, Content Management",
        "live_url": "https://research-team-psi.vercel.app",
        "static_image": "images/project-research-team.png",
        "status": Project.Status.LIVE,
        "sort_order": 2,
    },
    {
        "slug": "swad-ghar-restaurant-system",
        "title": "Swad Ghar — Restaurant Management System",
        "description": (
            "Online ordering, POS, kitchen workflow, table and QR ordering, "
            "and sales reports for a restaurant, publicly deployed."
        ),
        "tech_stack": "Python, Django, Django REST Framework, React, JavaScript, PostgreSQL, REST APIs, HTML, CSS",
        "live_url": "https://restaurent-chi-nine.vercel.app/",
        "static_image": "images/project-swad-ghar.png",
        "status": Project.Status.LIVE,
        "sort_order": 3,
    },
    {
        "slug": "kornofuly-biggan-academy-website",
        "title": "Kornofuly Biggan Academy Website",
        "description": (
            "Public website for an SSC coaching academy in Pakundia — courses, "
            "teachers, class schedules and notices."
        ),
        "tech_stack": "Python, Django, PostgreSQL, HTML, CSS, JavaScript, Responsive Design",
        "live_url": "https://kornofuli-g5oa.vercel.app/",
        "static_image": "images/project-kornofuly.png",
        "status": Project.Status.LIVE,
        "sort_order": 4,
    },
    {
        "slug": "lakshmipur-university-ums",
        "title": "Lakshmipur Science & Technology University — UMS",
        "description": (
            "University management website with programmes across six "
            "faculties, notices, news, administration and admission pages."
        ),
        "tech_stack": "Python, Django, PostgreSQL, HTML, CSS, JavaScript, Content Management",
        "live_url": "https://ums-1-tump.onrender.com/",
        "static_image": "images/project-ums.png",
        "status": Project.Status.LIVE,
        "sort_order": 5,
    },
    {
        "slug": "e-commerce-platform",
        "title": "E-Commerce Platform",
        "description": (
            "Full e-commerce system with product catalogue, cart, secure "
            "SSLCommerz payments, and Celery + Redis background processing "
            "for orders and notifications."
        ),
        "tech_stack": "Python, Django, Django REST Framework, PostgreSQL, SSLCommerz Payment Gateway, Celery, Redis, REST APIs",
        "live_url": "",
        "static_image": "images/project-ecommerce.png",
        "status": Project.Status.COMPLETED,
        "sort_order": 6,
    },
    {
        "slug": "ai-doctor-finder",
        "title": "AI Doctor Finder & Symptom Checker",
        "description": (
            "AI-powered doctor finder and symptom checker using the Claude "
            "API with RAG, containerised with Docker."
        ),
        "tech_stack": "Python, Django, Django REST Framework, React, JavaScript, PostgreSQL, Claude API, RAG, Docker, REST APIs",
        "live_url": "",
        "static_image": "images/project-ai-doctor.png",
        "status": Project.Status.COMPLETED,
        "sort_order": 7,
    },
]


class Command(BaseCommand):
    help = "Create or update the seven portfolio projects (idempotent)."

    def handle(self, *args, **options):
        created = updated = 0
        for data in PROJECTS:
            _, was_created = Project.objects.update_or_create(
                slug=data["slug"], defaults=data
            )
            if was_created:
                created += 1
            else:
                updated += 1
        self.stdout.write(
            self.style.SUCCESS(
                f"Seed complete: {created} created, {updated} updated, "
                f"{Project.objects.count()} projects total."
            )
        )
