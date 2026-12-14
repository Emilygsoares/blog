from django.shortcuts import render


def about_site(request):
    return render(
        request,
        'about_site.html',
        {
            'page_title': 'Sobre o Site',
            'show_aside': False,  # Oculta a barra lateral
        }
    )


def about_owner(request):
    return render(
        request,
        'about_owner.html',
        {'page_title': 'Sobre o Autor'}
    )


def privacy(request):
    return render(
        request,
        'privacy.html',
        {'page_title': 'Políticas de Privacidade'}
    )
