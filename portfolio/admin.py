from django.contrib import admin

from .models import ContactMessage, Project

admin.site.site_header = "HODAN.DEV Admin"
admin.site.site_title = "HODAN.DEV Admin"
admin.site.index_title = "Portfolio management"


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = (
        "title", "status", "sort_order", "is_published", "live_url", "updated_at",
    )
    list_filter = ("status", "is_published")
    list_editable = ("sort_order", "is_published")
    search_fields = ("title", "description", "tech_stack")
    prepopulated_fields = {"slug": ("title",)}


@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ("name", "email", "subject", "is_read", "created_at")
    list_filter = ("is_read", "created_at")
    list_editable = ("is_read",)
    search_fields = ("name", "email", "subject", "message")
    readonly_fields = ("name", "email", "subject", "message", "created_at")
