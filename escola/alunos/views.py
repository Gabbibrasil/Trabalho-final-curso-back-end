from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .forms import AlunoForm
from .models import Aluno


def lista_alunos(request):
    alunos = Aluno.objects.all()
    return render(request, 'alunos/lista_alunos.html', {'alunos': alunos})


@login_required
def cadastrar_aluno(request):
    if request.method == 'POST':
        form = AlunoForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('/alunos/')
    else:
        form = AlunoForm()

    return render(request, 'alunos/form_aluno.html', {'form': form})