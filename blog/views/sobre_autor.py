from django.shortcuts import render

def about_author(request):
    return render(request, 'sobre_autor.html')