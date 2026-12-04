"""Editable content for the home page.

Julie edits everything here in the admin:
- SiteSettings is a single record with the page's fixed texts (hero, Om mig, contact, price notes).
- The other models are lists she can add to, edit and reorder with the "order" field.

Text fields are rendered with Django's |linebreaks filter: a blank line starts a new paragraph.
"""

from django.db import models


class SiteSettings(models.Model):
    # Hero
    hero_eyebrow = models.CharField("Lille overskrift", max_length=120, default="Psykolog i Vester Hassing · Nordjylland")
    hero_title = models.CharField("Overskrift", max_length=200)
    hero_lead = models.TextField("Undertekst")

    # Waiting-time notice
    notice_text = models.CharField("Ventetid-besked", max_length=200, blank=True,
                                   help_text="Vises med en grøn prik på forsiden. Lad feltet stå tomt for at skjule den.")

    # Om mig
    about_title = models.CharField("Overskrift", max_length=120, default="Hej, jeg hedder Julie")
    about_body = models.TextField("Om mig", help_text="Skriv med dine egne ord. En tom linje giver nyt afsnit.")
    about_quote = models.TextField("Citat", blank=True, help_text="Et kort citat fra dig, fx om hvordan du arbejder. Valgfrit.")
    authorisation_url = models.URLField("Link til autorisation", blank=True,
                                        help_text="Link til din side i Autorisationsregisteret. Valgfrit.")

    # Prices
    subsidy_text = models.TextField("Tilskud")
    payment_text = models.TextField("Betaling")
    cancellation_text = models.TextField("Afbud")

    # Contact
    phone = models.CharField("Telefon", max_length=30)
    email = models.EmailField("Mail")
    phone_hours = models.CharField("Telefontid", max_length=200, blank=True,
                                   help_text="Fx 'Hverdage kl. 8.30–9.00. Ellers send en sms.'")
    street = models.CharField("Adresse", max_length=120)
    area = models.CharField("Område", max_length=120, blank=True, help_text="Fx 'Vester Hassing'")
    postcode = models.CharField("Postnummer", max_length=10)
    city = models.CharField("By", max_length=60)
    cvr = models.CharField("CVR", max_length=20, blank=True)

    class Meta:
        verbose_name = "Hjemmesidens tekster"
        verbose_name_plural = "Hjemmesidens tekster"

    def __str__(self):
        return "Hjemmesidens tekster"

    def save(self, *args, **kwargs):
        self.pk = 1  # there is only ever one
        super().save(*args, **kwargs)

    @classmethod
    def load(cls):
        return cls.objects.get(pk=1)

    @property
    def phone_link(self):
        """Phone number for tel: links, e.g. '+4560589932'."""
        digits = "".join(c for c in self.phone if c.isdigit() or c == "+")
        return digits if digits.startswith("+") else "+45" + digits


class OrderedItem(models.Model):
    order = models.PositiveSmallIntegerField("Rækkefølge", default=0, help_text="Lavest tal vises først.")
    visible = models.BooleanField("Vis på siden", default=True)

    class Meta:
        abstract = True
        ordering = ["order", "pk"]


class Topic(OrderedItem):
    """'Hvad kan jeg hjælpe med?'"""
    title = models.CharField("Emne", max_length=80)
    text = models.TextField("Tekst", help_text="2–3 linjer, gerne i det sprog klienten selv bruger.")

    class Meta(OrderedItem.Meta):
        verbose_name = "Emne (Hvad kan jeg hjælpe med)"
        verbose_name_plural = "Emner (Hvad kan jeg hjælpe med)"

    def __str__(self):
        return self.title


class Service(OrderedItem):
    title = models.CharField("Ydelse", max_length=80)
    text = models.TextField("Beskrivelse")

    class Meta(OrderedItem.Meta):
        verbose_name = "Ydelse"
        verbose_name_plural = "Ydelser"

    def __str__(self):
        return self.title


class Price(OrderedItem):
    name = models.CharField("Navn", max_length=80)
    duration = models.CharField("Varighed", max_length=40, blank=True, help_text="Fx '50 min'")
    amount = models.CharField("Pris", max_length=40, help_text="Fx '1.100 kr.' eller 'Efter aftale'")

    class Meta(OrderedItem.Meta):
        verbose_name = "Pris"
        verbose_name_plural = "Priser"

    def __str__(self):
        return f"{self.name}: {self.amount}"


class Step(OrderedItem):
    """'Sådan foregår det', shown as numbered steps."""
    title = models.CharField("Overskrift", max_length=80)
    text = models.TextField("Tekst")

    class Meta(OrderedItem.Meta):
        verbose_name = "Trin (Sådan foregår det)"
        verbose_name_plural = "Trin (Sådan foregår det)"

    def __str__(self):
        return self.title


class FAQ(OrderedItem):
    question = models.CharField("Spørgsmål", max_length=200)
    answer = models.TextField("Svar")

    class Meta(OrderedItem.Meta):
        verbose_name = "Spørgsmål og svar"
        verbose_name_plural = "Spørgsmål og svar"

    def __str__(self):
        return self.question
