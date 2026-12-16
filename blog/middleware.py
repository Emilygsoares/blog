
from django.shortcuts import redirect
from django.urls import reverse


class FirstAccessPasswordMiddleware:

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):

        if request.user.is_authenticated:

            if request.user.deve_trocar_senha:

                allowed_urls = [
                    reverse('password_change'),
                    reverse('logout'),
                ]

                if (
                    request.path not in allowed_urls
                    and not request.path.startswith('/static/')
                    and not request.path.startswith('/media/')
                ):
                    return redirect('password_change')

        return self.get_response(request)
