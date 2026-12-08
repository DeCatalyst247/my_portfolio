from django.test import TestCase
from django.urls import reverse
from django.utils import timezone

from .models import Post


class BlogViewTests(TestCase):
    def setUp(self):
        self.published_post = Post.objects.create(
            title="Published article",
            excerpt="A useful article summary.",
            content="Article content.",
            status="published",
            published_at=timezone.now(),
        )
        self.draft_post = Post.objects.create(
            title="Unpublished draft",
            excerpt="This should remain private.",
            content="Draft content.",
            status="draft",
        )

    def test_only_published_articles_are_listed(self):
        response = self.client.get(reverse("blog:list"))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, self.published_post.title)
        self.assertNotContains(response, self.draft_post.title)

    def test_draft_article_cannot_be_opened(self):
        response = self.client.get(
            reverse("blog:detail", args=[self.draft_post.slug])
        )

        self.assertEqual(response.status_code, 404)
