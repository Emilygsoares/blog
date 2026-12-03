from django.shortcuts import render

def about_site(request):
    return render(request, 'about_site.html')