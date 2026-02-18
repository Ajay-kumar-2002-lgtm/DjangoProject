from django.shortcuts import render

# Create your views here.

def show(request):
    return render(request, 'subapp/students.html')

def display(request):
    if request.method == 'POST':
        name = request.POST.get('fullname')
        email = request.POST.get('email')
        context = {
            'name': name,
            'email': email
        }
        return render(request, 'subapp/contact.html', context)
    return render(request, 'subapp/contact.html')


def about(request):
    return render(request, 'subapp/about.html')
