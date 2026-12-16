from django.shortcuts import render

def policies(request):
    return render(request, 'politica_privacidade.html',
        {
            'show_aside': False,             # Oculta a <aside> da página
        }
    )