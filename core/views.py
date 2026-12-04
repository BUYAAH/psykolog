import json

from django.shortcuts import render
from django.utils.safestring import mark_safe

from .models import FAQ, Price, Service, SiteSettings, Step, Topic


def home(request):
    site = SiteSettings.load()
    return render(request, "core/home.html", {
        "site": site,
        "topics": Topic.objects.filter(visible=True),
        "services": Service.objects.filter(visible=True),
        "prices": Price.objects.filter(visible=True),
        "steps": Step.objects.filter(visible=True),
        "faqs": FAQ.objects.filter(visible=True),
        "structured_data": _structured_data(request, site),
    })


def _structured_data(request, site):
    """schema.org data so Google can show address and phone in search results."""
    data = {
        "@context": "https://schema.org",
        "@type": "Psychologist",
        "name": "Psykolog Julie Rahbek",
        "url": request.build_absolute_uri("/"),
        "telephone": site.phone_link,
        "email": site.email,
        "address": {
            "@type": "PostalAddress",
            "streetAddress": site.street,
            "postalCode": site.postcode,
            "addressLocality": site.city,
            "addressCountry": "DK",
        },
        "areaServed": ["Aalborg", "Vodskov", "Vester Hassing", "Nordjylland"],
    }
    # Escape <, > and & so the JSON can't break out of the <script> tag.
    text = json.dumps(data, ensure_ascii=False)
    text = text.replace("<", "\\u003c").replace(">", "\\u003e").replace("&", "\\u0026")
    return mark_safe(text)
