from django.http import HttpResponse
from django.shortcuts import render

def home(request):
      return render(request, 'home.html');
def about(request):
    return HttpResponse("Welcome to the about page")
def index(request):
    num1=10
    num2=20
    sum=num1+num2
    return render(request, 'index.html',{'sum':sum})
def about(request):
    name="Banke Bageshwaroi"
    address="Nepalgunj Banke"
    return render(request, 'about.html',
                  {
                      'name':name, 'address':address}
                  )
def calculator(request):
    if request.method == 'POST':
        num1 = int(request.POST['num1'])
        num2 = int(request.POST['num2'])
        op = request.POST['op']

        if op == 'add':
            result = num1 + num2
        elif op == 'sub':
            result = num1 - num2
        elif op == 'mul':
            result = num1 * num2
        elif op == 'div':
            if num2 != 0:
                result = num1 / num2
            else:
                result = "Error: Division by zero"
        else:
            result = "Invalid operation"

        return render(request, 'calculator.html', {'result': result})

    elif request.method == 'GET':
        return render(request, 'calculator.html', {})