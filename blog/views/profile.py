# blog\views\profile.py

from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from django.contrib import messages
from blog.forms import ProfileForm
from django.contrib.auth.views import PasswordChangeView as BasePasswordChangeView
from django.contrib.messages.views import SuccessMessageMixin
from django.urls import reverse_lazy


@login_required
def profile(request):

    # Usuário autenticado
    user = request.user

    # Inspeções realizadas pelo funcionário logado
    inspecoes = user.inspecoes.order_by('-data_inspecao')

    return render(request, 'profile.html', {
    'user': user,
    'inspecoes': inspecoes,
    'page_title': f"Perfil de {user.username}",
    'show_aside': False,
})



@login_required
def edit_profile(request):

    # Recebe os dados do usuário logado
    user = request.user

    # Recebe os dados do model do formulário
    form = ProfileForm(
        request.POST or None,
        request.FILES or None,
        instance=user
    )

    # Se o formulário foi enviado
    if request.method == 'POST':

        # Se os dados são válidos, salva no banco e exibe feedback no perfil
        if form.is_valid():
            form.save()
            messages.success(request, 'Perfil atualizado com sucesso!')
            return redirect('profile')

    # Mostra o formulário ainda não enviado e preenchido
    return render(
    request,
    'edit_profile.html',
    {
        'form': form,
        'page_title': f"Editar {user.username}"                                 
    }
)

    
# view "especial" para mostrar mensagens de feedback na troca da senha
class PasswordChangeView(SuccessMessageMixin, BasePasswordChangeView):
    template_name = 'password/change.html'
    success_url = reverse_lazy('profile')
    success_message = 'Sua senha foi alterada com sucesso!'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['page_title'] = 'Alterar Senha'
        return context

    def form_valid(self, form):
        response = super().form_valid(form)

        user = self.request.user

        if user.deve_trocar_senha:
            user.deve_trocar_senha = False
            user.save(update_fields=['deve_trocar_senha'])

        return response                                                       