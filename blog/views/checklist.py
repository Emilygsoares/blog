from django.shortcuts import render

def checklist(request):

    return render(
        request,
        'checklist.html',
        {
            'show_aside': False,  # Oculta a barra lateral
        }
    )