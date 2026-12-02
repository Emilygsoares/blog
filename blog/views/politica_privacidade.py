from django.shortcuts import render

def policies(request):
    return render(request, 'politica_privacidade.html')