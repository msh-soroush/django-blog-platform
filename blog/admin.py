from django.contrib import admin
from blog.models import Post,category,Comment
from django_summernote.admin import SummernoteModelAdmin

# Register your models here.
class PostAdmin(SummernoteModelAdmin):
    date_hierarchy='created_date'
    list_display=['title','status','login_require']
    list_filter=('status',)
    search_fields=['title','content']
    summernote_fields = ('content',)
    ordering = ('-created_date',)

class CommentAdmin(admin.ModelAdmin):
    date_hierarchy='created_date'
    list_display=['name','post','approved','created_date']
    list_filter=('post','approved')
    search_fields=['name','post']

admin.site.register(Comment,CommentAdmin)    
admin.site.register(category)
admin.site.register(Post,PostAdmin)