from django.shortcuts import render

# Create your views here.
def home(request):
  names='hanna'
  data={'name':'hanna', 'age':22,}

  return render(request, "home.html",data)

def about(request):
  return render(request, "about.html")

def contact(request):
  return render(request, "contact.html")

def news(request):
  return render(request, "news.html")

def studentlist(request):
  return
  