from django.shortcuts import render

# Create your views here.

def calculator(request):
    if request.method=="GET":
        return render(request,'calculator/calculator.html')
    if request.method=="POST":
        num1=int(request.POST['num1'])
        num2=int(request.POST['num2'])
        operation=request.POST['operation']
        result=0
        if operation=='add':
            result=num1+num2  
        elif operation=='subtract':
            result=num1 - num2
        elif operation=='multiply':
            result=num1 * num2
        elif operation=='divide':
            result=num1 / num2
        return render(request,'calculator/calculator.html',{'result':result})
    
def strrev(request):
    if request.method=="GET":
        return render(request,'calculator/strrev.html')
    if request.method=="POST":
        input_str=request.POST['input_str']
        reversed_str=input_str[::-1]
        return render(request,'calculator/strrev.html',{'reversed_str':reversed_str})
    
def username_validator(request):
    message = ""
    if request.method == "GET":
        return render(request, "calculator/usernamevalidator.html")
    if request.method == "POST":
        username = request.POST.get("username", "")
        if len(username) < 5:
            message = "Username must be at least 5 characters long."
        elif " " in username:
            message = "Username must not contain spaces."
        else:
            message = "Valid Username"
    return render(request, "calculator/usernamevalidator.html", {"message": message})

def email_validator(request):
    message = ""
    if request.method == "GET":
        return render(request, "calculator/emailvalidator.html")
    if request.method == "POST":
        email = request.POST.get("email", "")
        if "@" not in email or "." not in email:
            message = "Invalid Email Address"
        else:
            message = "Valid Email Address"
    return render(request, "calculator/emailvalidator.html", {"message": message})