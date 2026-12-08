from django.shortcuts import render
from flower.models import Flowers
from django.views import View
# Create your views here.



def flores_view(request):
    flores = Flowers.objects.all()

    return render(request,'flores.html',{'flores':flores})

def new_flower_view(request):
    return "NOVA FLORES"