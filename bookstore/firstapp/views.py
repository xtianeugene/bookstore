from django.shortcuts import render, get_object_or_404, redirect
from django.db import models
from .models import Book


# READ - List all books
def book_list(request):
    books = Book.objects.all()
    search_query = request.GET.get('search', '')

    if search_query:
        books = books.filter(
            models.Q(title__icontains=search_query) |
            models.Q(author__icontains=search_query)
        )

    return render(request, 'firstapp/book_list.html', {'books': books})


# READ - View single book
def book_detail(request, book_id):
    book = get_object_or_404(Book, id=book_id)
    return render(request, 'firstapp/book_detail.html', {'book': book})


# CREATE - Add new book
def book_create(request):
    if request.method == 'POST':
        # Create new book from form data
        book = Book.objects.create(
            title=request.POST['title'],
            author=request.POST['author'],
            price=request.POST['price'],
            description=request.POST.get('description', '')
        )
        return redirect('book_detail', book_id=book.id)

    return render(request, 'firstapp/book_form.html', {'action': 'Add'})


# UPDATE - Edit existing book
def book_update(request, book_id):
    book = get_object_or_404(Book, id=book_id)

    if request.method == 'POST':
        # Update book with form data
        book.title = request.POST['title']
        book.author = request.POST['author']
        book.price = request.POST['price']
        book.description = request.POST.get('description', '')
        book.save()
        return redirect('book_detail', book_id=book.id)

    return render(request, 'firstapp/book_form.html', {'book': book, 'action': 'Edit'})


# DELETE - Remove book
def book_delete(request, book_id):
    book = get_object_or_404(Book, id=book_id)

    if request.method == 'POST':
        book.delete()
        return redirect('book_list')

    return render(request, 'firstapp/book_confirm_delete.html', {'book': book})


# Order function (keep existing)
def order_book(request, book_id):
    # ... your existing order code ...
    pass