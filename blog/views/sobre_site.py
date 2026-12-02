from django.shortcuts import render

def about_site(request):
    return render(request, 'sobre_site.html')