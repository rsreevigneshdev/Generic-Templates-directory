from django.shortcuts import render

# Create your views here.
def later(request):
    return render(request, 'later.html')