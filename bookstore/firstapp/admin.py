from django.contrib import admin
from .models import Book, Order
# Register your models here.

# Simple registration
@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = ('title', 'author', 'price')  # What columns to show
    search_fields = ('title', 'author')          # Add search bar
    list_filter = ('author',)                    # Add filters on the side

@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ('customer_name', 'book', 'quantity', 'ordered_date')
    list_filter = ('ordered_date',)