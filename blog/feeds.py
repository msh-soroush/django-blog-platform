from django.contrib.syndication.views import Feed
from django.urls import reverse
from blog.models import Post

class LatestEntriesFeed(Feed):
    title = "bog newest post"
    link = "/rss/feed"
    description = "blog things."

    def items(self):
        return Post.objects.filter(
            status=True,
            login_require=False
            )

    def item_title(self, item):
        return item.title

    def item_description(self, item):
        return item.content[:100]

 