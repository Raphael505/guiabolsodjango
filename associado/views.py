from django.http import HttpResponse
from django.shortcuts import render

def index(request):
    # Verifique se o caminho do seu html está correto dentro da pasta templates
    return render(request, 'associado/index.html')