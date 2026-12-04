from django.contrib import admin

from .models import FAQ, Price, Service, SiteSettings, Step, Topic

admin.site.site_header = "Psykolog Julie Rahbek"
admin.site.site_title = "Julie Rahbek · admin"
admin.site.index_title = "Rediger hjemmesiden"


@admin.register(SiteSettings)
class SiteSettingsAdmin(admin.ModelAdmin):
    fieldsets = [
        ("Forside (øverst)", {"fields": ["hero_eyebrow", "hero_title", "hero_lead", "notice_text"]}),
        ("Om mig", {"fields": ["about_title", "about_body", "about_quote", "authorisation_url"]}),
        ("Priser: tekster under prislisten", {"fields": ["subsidy_text", "payment_text", "cancellation_text"]}),
        ("Kontakt", {"fields": ["phone", "phone_hours", "email", "street", "area", "postcode", "city", "cvr"]}),
    ]

    # Single record: no "add" once it exists, never delete.
    def has_add_permission(self, request):
        return not SiteSettings.objects.exists()

    def has_delete_permission(self, request, obj=None):
        return False


class OrderedAdmin(admin.ModelAdmin):
    """Lists that can be reordered and hidden directly from the overview."""
    list_editable = ["order", "visible"]


@admin.register(Topic)
class TopicAdmin(OrderedAdmin):
    list_display = ["title", "order", "visible"]


@admin.register(Service)
class ServiceAdmin(OrderedAdmin):
    list_display = ["title", "order", "visible"]


@admin.register(Price)
class PriceAdmin(OrderedAdmin):
    list_display = ["name", "duration", "amount", "order", "visible"]


@admin.register(Step)
class StepAdmin(OrderedAdmin):
    list_display = ["title", "order", "visible"]


@admin.register(FAQ)
class FAQAdmin(OrderedAdmin):
    list_display = ["question", "order", "visible"]
