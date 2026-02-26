from django.shortcuts import render

# Create your views here.
def faster(request):
    return render(request, 'faster.html')
