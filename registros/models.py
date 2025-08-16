from django.db import models

class Registros(models.Model):
    nomeUsuario = models.CharField(max_length=200)
    dataCriacao = models.DateField(null=True, blank=True)
    descricao = models.CharField(max_length=400)
    tarefa = models.ForeignKey('tarefas.Tarefas', on_delete=models.CASCADE, related_name='registros')

    def __str__(self):
        return self.nomeUsuario# Create your models here.
