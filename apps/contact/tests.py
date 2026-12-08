from django.test import TestCase
from django.urls import reverse

from .models import ContactMessage


class ContactViewTests(TestCase):
    def test_contact_page_renders_form(self):
        response = self.client.get(reverse("contact:contact"))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Get in Touch")
        self.assertContains(response, 'name="message"')

    def test_valid_message_is_saved_and_confirmation_shown(self):
        response = self.client.post(
            reverse("contact:contact"),
            {
                "name": "Alex Example",
                "email": "alex@example.com",
                "subject": "Project inquiry",
                "message": "I would like to discuss a project.",
            },
        )

        self.assertEqual(response.status_code, 302, response.content.decode())
        self.assertRedirects(
            response,
            reverse("contact:contact"),
            fetch_redirect_response=False,
        )
        self.assertEqual(ContactMessage.objects.count(), 1)
        self.assertContains(
            self.client.get(reverse("contact:contact")),
            "Your message has been received.",
        )

    def test_invalid_message_is_not_saved(self):
        response = self.client.post(
            reverse("contact:contact"),
            {
                "name": "Alex Example",
                "email": "not-an-email",
                "subject": "Project inquiry",
                "message": "A message",
            },
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(ContactMessage.objects.count(), 0)
        self.assertContains(response, "Enter a valid email address.")
