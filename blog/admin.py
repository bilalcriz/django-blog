from django.contrib import admin
from .models import Catogory,Blog

# Register your models here.

class BlogAdmin(admin.ModelAdmin):

  prepopulated_fields = { "slug" : ('title',)}

admin.site.register(Catogory)
admin.site.register(Blog,BlogAdmin)