from django.contrib import admin
from .models import Book, Review

# Register your models here so they show up in the Admin Dashboard
admin.site.register(Book)
admin.site.register(Review)