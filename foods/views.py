from django.shortcuts import render,redirect,get_object_or_404
from django.contrib import messages
from .models import Food
from .forms import FoodForm

# Create your views here.
def food_list(request):
    foods = Food.objects.all()
    name = request.GET.get('name')
    category = request.GET.get('category')
    if name:
        name = Food.objects.filter(name_icontains=name)
    if category:
        category = Food.objects.filter(category =category) 
    return redirect('/foods/food_list.html', {'foods':foods})

def food_create(request):
    if request.method == 'POST':
        form = FoodForm(request.POST)
        if form.is_valid:
            form.save()
            messages.success=(request,'Food item added successfully')
            return redirect('food_list')
        else :
            food = FoodForm()
        return render(request,'foods/food_form.html',{'form':form})

def food_detail(request,pk):
    food = get_object_or_404(Food,pk=pk)
    return render(request,'foods/food_detail.html',{'food':food})

def food_update(request,pk):
    food = get_object_or_404(Food,pk=pk)
    if request.method == 'POST':
        form = FoodForm(request.POST,instance = food)
        if form.is_valid:
            form.save()
            messages.success=(request,'Food item updated successfully')
            return redirect('food_list')
        else :
            food = FoodForm(instance = food)
        return render(request,'foods/food_form.html',{'form':form})

def food_delete(request,pk):
    food = get_object_or_404(Food,pk=pk)
    if request.method == 'POST':
            food.delete()
            messages.success=(request,'Food item deleted successfully')
            return redirect('food_list')
    return render(request,'foods/food_confirm_delete.html',{'food':food})