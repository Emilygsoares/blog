from django.shortcuts import render

def about_author(request):
    return render(request, 'about_author.html')