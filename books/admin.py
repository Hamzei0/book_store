from django.contrib import admin

from .models import Book, Comment

@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = ['id','title','author']
    
    
@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = ['book','user','text','datetime_created','is_active','recommend']
    
    