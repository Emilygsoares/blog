
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages

from ..forms import ChecklistForm
from ..models import Inspecao


@login_required
def checklist(request):

    funcionario = request.user

    if request.method == 'POST':
        frm = ChecklistForm(request.POST)

        if frm.is_valid():

            # Captura as respostas dos itens de inspeção
            respostas = {
                chave: valor
                for chave, valor in request.POST.items()
                if chave.startswith('item_')
            }

            # Salva a inspeção no banco
            Inspecao.objects.create(
                funcionario=funcionario,
                produto=frm.cleaned_data['produto'],
                lote=frm.cleaned_data['lote'],
                medida=frm.cleaned_data['medida'],
                respostas=respostas,
                observacoes=frm.cleaned_data['observacoes'],
            )

            messages.success(
                request,
                'Inspeção registrada com sucesso!'
            )

            return redirect('checklist')

    else:
        frm = ChecklistForm()

    return render(
        request,
        'checklist.html',
        {
            'form': frm,
            'funcionario': funcionario,
            'page_title': 'Checklist de Inspeção',
            'show_aside': False,
        }
    )
