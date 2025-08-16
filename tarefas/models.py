from django.db import models

class Tarefas(models.Model):

    nome = models.CharField(max_length=200)
    dataRegistro = models.DateField(null=True, blank=True)
    quantidade = models.TimeField
    descricao = models.CharField(max_length=300)

    def __str__(self):
        return self.nome

