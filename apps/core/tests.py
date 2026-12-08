from datetime import date

from django.test import TestCase
from django.urls import reverse
from django.utils import timezone

from apps.blog.models import Post
from apps.certifications.models import Certification
from apps.core.models import PortfolioProfile
from apps.education.models import Education
from apps.experience.models import Experience
from apps.projects.models import Project
from apps.skills.models import Skill


class HomePageTests(TestCase):
    def test_homepage_renders_profile_and_primary_sections(self):
        PortfolioProfile.objects.create(
            name="Alex Example",
            professional_title="Software Developer",
            short_bio="I build clear, useful digital experiences.",
            about="I enjoy solving practical problems with software.",
            email="alex@example.com",
        )

        response = self.client.get("/")

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Alex Example")
        self.assertContains(response, "Software Developer")
        self.assertContains(response, "Featured Projects")
        self.assertContains(response, 'href="#main-content"')

    def test_homepage_renders_populated_portfolio_sections(self):
        PortfolioProfile.objects.create(
            name="Alex Example",
            professional_title="Software Developer",
            short_bio="I build clear, useful digital experiences.",
            about="I enjoy solving practical problems with software.",
            email="alex@example.com",
        )
        Project.objects.create(
            title="Featured project",
            short_description="A polished project summary.",
            description="Project details.",
            technologies="Django, Python",
            featured=True,
        )
        Experience.objects.create(
            job_title="Developer",
            organization="Example Studio",
            description="Built useful software.",
            start_date=date(2025, 1, 1),
        )
        Education.objects.create(
            institution="Example University",
            degree="BSc",
            field_of_study="Computer Science",
            start_date=date(2021, 9, 1),
        )
        Skill.objects.create(
            name="Python",
            category="programming",
            proficiency=80,
            featured=True,
        )
        Certification.objects.create(
            name="Example Certification",
            issuing_organization="Example Organization",
            issue_date=date(2025, 1, 1),
            does_not_expire=True,
            featured=True,
        )
        Post.objects.create(
            title="Published article",
            excerpt="A short article summary.",
            content="Article content.",
            status="published",
            published_at=timezone.now(),
        )

        response = self.client.get("/")

        self.assertEqual(response.status_code, 200)
        for content in (
            "Featured project",
            "Developer",
            "Example University",
            "Python",
            "Example Certification",
            "Published article",
        ):
            with self.subTest(content=content):
                self.assertContains(response, content)

    def test_every_public_section_loads(self):
        section_names = (
            "projects:list",
            "experience:list",
            "education:list",
            "skills:list",
            "certifications:list",
            "blog:list",
            "contact:contact",
        )

        for section_name in section_names:
            with self.subTest(section=section_name):
                response = self.client.get(reverse(section_name))
                self.assertEqual(response.status_code, 200)
