from django.shortcuts import render , get_object_or_404 , redirect 
from blog.models import Post,Comment
from django.core.paginator import Paginator , EmptyPage ,PageNotAnInteger
from blog.forms import CommentForm
from django.contrib import messages
from django.urls import reverse
from django.http import HttpResponse , HttpResponseRedirect
from django.db.models import F , Q
from django_summernote.views import SummernoteUploadAttachment
from django.http import JsonResponse
from blog.forms import CustomUploadForm

def blog_home(request,**kwargs):
    posts=Post.objects.filter(status=1).order_by('-published_date')
    if kwargs.get('author_username')!= None:
        posts=posts.filter(author__username=kwargs['author_username'])
    if kwargs.get('tag_name')!= None:
        posts=posts.filter(tags__name__in=[kwargs['tag_name']])
    posts=Paginator(posts,3)
    try:
        page_number=request.GET.get('page')
        posts=posts.get_page(page_number)
    except PageNotAnInteger:
        posts=posts.get_page(1)
    except EmptyPage:
        posts=posts.get_page(1)   

    context={"posts":posts}
    
    return render(request,"blog/blog-home.html",context)

def blog_single(request, pid):
    posts = Post.objects.filter(status=1).order_by('-published_date')
    post = get_object_or_404(posts, pk=pid)
    if post.login_require and not request.user.is_authenticated:
        return redirect('accounts:login')

    if request.method == 'GET':
        Post.objects.filter(pk=post.pk).update(
            counted_view=F('counted_view') + 1
        )
        post.refresh_from_db(fields=['counted_view'])
    if request.method == 'POST':
        form = CommentForm(request.POST, user=request.user)

        if form.is_valid():
            comment = form.save(commit=False)
            comment.post = post
            comment.save()

            messages.success(request, 'Your comment submitted successfully')
            return redirect('blog:single', pid=pid)

        else:
            print(form.errors)
            messages.error(request, "Your comment wasn't submitted")

    else:
        form = CommentForm(user=request.user)

   
    comments = Comment.objects.filter(
        post=post,
        approved=True
    ).order_by('-created_date')

    previous_post = posts.filter(
        published_date__lt=post.published_date
    ).first()

    next_post = posts.filter(
        published_date__gt=post.published_date
    ).last()

    context = {
        'posts': posts[:3],
        'post': post,
        'previous_post': previous_post,
        'next_post': next_post,
        'comments': comments,
        'form': form
    }

    return render(request, "blog/blog-single.html", context)
   
def test(request):
    
    return render(request,"blog/test.html",)

def blog_category(request,cat_name):
    posts=Post.objects.filter(status=1)
    post=posts.filter(category__name=cat_name)
    context={'posts':post}
    return render(request,"blog/blog-home.html",context)

def blog_search(request):
    posts=Post.objects.filter(status=1)
    query = request.GET.get('s', '').strip()
    if query:
        if request.user.is_authenticated:
            posts = posts.filter(
                Q(title__icontains=query) |
                Q(content__icontains=query)
            )
        else:
            posts = posts.filter(
                Q(title__icontains=query) |
                Q(content__icontains=query, login_require=False)
            )

    context = {'posts': posts}
    return render(request, 'blog/blog-home.html', context)


class CustomSummernoteUpload(SummernoteUploadAttachment):

    def post(self, request, *args, **kwargs):

        for file in request.FILES.getlist('files'):

            form = CustomUploadForm(
                files={'file': file}
            )

            if not form.is_valid():
                return JsonResponse({
                    'status': 'false',
                    'message': form.errors['file'][0]
                }, status=400)

            file.seek(0)

        return super().post(request, *args, **kwargs)