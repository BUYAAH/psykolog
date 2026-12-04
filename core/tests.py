from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse

from .models import FAQ, SiteSettings, Topic


class HomePageTests(TestCase):
    # The data migration fills in the content, so the test database has it too.

    def test_home_renders_content(self):
        response = self.client.get(reverse("core:home"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, SiteSettings.load().hero_title)
        self.assertContains(response, "Hvad kan jeg hjælpe med?")
        self.assertContains(response, "Livslinien")

    def test_hidden_items_are_not_shown(self):
        faq = FAQ.objects.first()
        faq.visible = False
        faq.save()
        self.assertNotContains(self.client.get("/"), faq.question)

    def test_empty_notice_hides_the_dot(self):
        site = SiteSettings.load()
        site.notice_text = ""
        site.save()
        self.assertNotContains(self.client.get("/"), 'class="notice')

    def test_settings_is_a_single_record(self):
        SiteSettings(**{f.name: getattr(SiteSettings.load(), f.name)
                        for f in SiteSettings._meta.fields if f.name != "id"}).save()
        self.assertEqual(SiteSettings.objects.count(), 1)

    def test_phone_link(self):
        self.assertEqual(SiteSettings.load().phone_link, "+4560589932")


class AdminPagesTests(TestCase):
    def setUp(self):
        user = get_user_model().objects.create_superuser(email="admin@example.com", password="x")
        self.client.force_login(user)

    def test_admin_pages_load(self):
        for model in ["sitesettings", "topic", "service", "price", "step", "faq"]:
            response = self.client.get(reverse(f"admin:core_{model}_changelist"))
            self.assertEqual(response.status_code, 200, model)
        response = self.client.get(reverse("admin:core_sitesettings_change", args=[1]))
        self.assertEqual(response.status_code, 200)
        response = self.client.get(reverse("admin:core_topic_change", args=[Topic.objects.first().pk]))
        self.assertEqual(response.status_code, 200)
