from django.test import TestCase
from django.urls import reverse

from .models import Project


class ProjectViewTests(TestCase):
    def setUp(self):
        self.project = Project.objects.create(
            title="Portfolio project",
            short_description="A clear, useful project summary.",
            description="A longer explanation of the work.",
            technologies="Django, Python",
            featured=True,
        )

    def test_project_list_and_detail_are_available(self):
        list_response = self.client.get(reverse("projects:list"))
        detail_response = self.client.get(
            reverse("projects:detail", args=[self.project.slug])
        )

        self.assertEqual(list_response.status_code, 200)
        self.assertContains(list_response, self.project.title)
        self.assertEqual(detail_response.status_code, 200)
        self.assertContains(detail_response, self.project.description)

    def test_unknown_project_returns_not_found(self):
        response = self.client.get(
            reverse("projects:detail", args=["unknown-project"])
        )

        self.assertEqual(response.status_code, 404)
