from django.shortcuts import redirect, render
from django.http import HttpResponse
from django.shortcuts import render, get_object_or_404
from delivery.models import Customer, MenuItem, Restaurant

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
  
def restaurant_menu(request, restaurant_id):
    restaurant = get_object_or_404(Restaurant, id=restaurant_id)
    
    if request.method == 'POST':
      
      # Handle adding new menu item
      name = request.POST.get('name')
      description = request.POST.get('description')
      price = request.POST.get('price')
      is_veg = request.POST.get('is_veg') == 'on'
      image = request.POST.get('image')
      
      MenuItem.objects.create(
        restaurant=restaurant,
        name=name,
        description=description,
        price=price,
        is_veg=is_veg,
        image=image
      )
      
      return redirect('restaurant_menu', restaurant_id=restaurant_id)
    
    # Fetch all menu items for this restaurant
    menu_items = restaurant.menu_items.all()
    
    return render(request, 'delivery/menu.html', {
      'restaurant':restaurant,
      'menu_items':menu_items
    })
    

def show_restaurant_page(request):
  restaurants = Restaurant.objects.all()
  return render(request, 'delivery/show_restaurants.html', {"restaurants":restaurants})
    