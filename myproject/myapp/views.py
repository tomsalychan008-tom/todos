from django.shortcuts import render

from django.shortcuts import render, redirect
from .models import Book

def home(request):

    if request.method == "POST":
        title = request.POST['title']
        author = request.POST['author']
        category = request.POST['category']

        Book.objects.create(
            title=title,
            author=author,
            category=category
        )

        return redirect('home')

    books = Book.objects.all()

    return render(request,'index.html',{'books':books})


def mark_read(request,id):
    book = Book.objects.get(id=id)
    book.is_read = not book.is_read
    book.save()

    return redirect('home')


def delete_book(request,id):
    book = Book.objects.get(id=id)
    book.delete()

    return redirect('home')