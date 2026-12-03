from django.shortcuts import render

def policies(request):
    return render(request, 'policies.html')