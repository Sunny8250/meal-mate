from django.shortcuts import render
from django.http import HttpResponse
from delivery.models import Customer, Restaurant

# Create your views here.
def index(request):
  return render(request, 'delivery/index.html')

def signin(request):
  return render(request, 'delivery/signin.html')

def signup(request):
  return render(request, 'delivery/signup.html')

def handle_login(request):
  # DB's data
  # user = 'demo'
  # pw = 'demo'
  
  if request.method == 'POST':
    # Clients Data
    username = request.POST.get('username')
    password = request.POST.get('password')
    
    try:
      cust = Customer.objects.get(username = username, password = password)
      return render(request,'delivery/success.html')
    except:
      return render(request,'delivery/fail.html')
    
    # return HttpResponse(f"Username: {username} Password: {password}")
  else:
    return HttpResponse("Invalid Credentials")

def handle_signup(request):
  if request.method == 'POST':
    username = request.POST.get('username')
    email = request.POST.get('email')
    password = request.POST.get('password')
    
    # preventing duplicate users
    try:
      # if username already exists
      cust = Customer.objects.get(username = username)
    except:
      # if username doesn't exists
      c = Customer(username = username, email = email, password = password)
      c.save()
    
    
    
    data = {
      "username": username,
      "email": email,
      "password": password,
    }
    
    return render(request,'delivery/userdata.html', data)
    
    # return HttpResponse(f"Username: {username}, Email: {email}, Password: {password}")
  
  else:
    return HttpResponse("Invalid Request")
  

def restaurant_page(request):
  return render(request, 'delivery/add_restaurant.html')


def add_restaurant(request):
  if request.method == 'POST':
    name = request.POST.get('name')
    cuisine = request.POST.get('cuisine')
    picture = request.POST.get('picture')
    rating = request.POST.get('rating')
    
    rest = Restaurant(name = name, cuisine= cuisine, picture = picture, rating = rating)
    rest.save()
    
    restaurants = Restaurant.objects.all()
    
    # restaurant_list = Restaurant.objects.all()
    
    return render(request, 'delivery/show_restaurants.html', {"restaurants":restaurants})
  
  else:
    return HttpResponse("Invalid Request")
    
    
    