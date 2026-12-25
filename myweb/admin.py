from django.contrib import admin
from myweb.models import contact , Newsletter
# Register your models here.

class ContactAdmin(admin.ModelAdmin):
    list_display=['name','email' ]
    list_filter=('created_date',)
    search_fields=['name','massage']

admin.site.register(contact,ContactAdmin)
admin.site.register(Newsletter)