from django import template
from blog.models import Post
from blog.models import category

register=template.Library()

@register.simple_tag(name="toutalposts")
def function():
    posts=Post.objects.filter(status=1).count()
    return posts
@register.filter
def snippet(value,args=20):
    return value[:args] + "..."

@register.inclusion_tag("blog/blog-popular-posts.html")
def latestposts(args=3):
    posts=Post.objects.filter(status=1).order_by("-published_date")[:args]
    return {"posts":posts}

@register.inclusion_tag("blog/blog-post-categories.html")
def postcategories():
    posts=Post.objects.filter(status=1)
    categories=category.objects.all()
    cat_dict={}
    for name in categories:
        cat_dict[name]=posts.filter(category=name).count()
    return {'categories':cat_dict}


@register.inclusion_tag("myweb/myweb_latestposts.html",takes_context=True)
def latestposts(context):
    posts = Post.objects.filter(status=1).order_by('-published_date')[:6]
    return {
        'posts': posts,
        'request': context['request']
    }
    

