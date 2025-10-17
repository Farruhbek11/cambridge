from django.shortcuts import render, redirect
from django.contrib import messages
from .models import Course, Teacher, Contact
from .bot import send_telegram_message
import time

def home(request):
    courses = Course.objects.filter(is_active=True)[:6]
    teachers = Teacher.objects.all()[:3]
    
    context = {
        'courses': courses,
        'teachers': teachers,
    }
    return render(request, 'home.html', context)

def about(request):
    teachers = Teacher.objects.all()
    context = {
        'teachers': teachers,
    }
    return render(request, 'about.html', context)

def contact(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        phone = request.POST.get('phone')
        email = request.POST.get('email')
        message = request.POST.get('message')
        
        # Валидация
        if not name or not phone or not message:
            messages.error(request, "Iltimos, barcha maydonlarni to'ldiring!")
            return render(request, 'contact.html')
        
        # Сохраняем в базу данных
        contact_obj = Contact.objects.create(
            name=name,
            phone=phone,
            email=email,
            message=message
        )
        
        # Отправляем в Telegram
        success, result_message = send_telegram_message(name, phone, email, message)
        
        if success:
            messages.success(request, "Xabaringiz yuborildi! Tez orada siz bilan bog'lanamiz.")
        else:
            messages.warning(request, f"Xabar saqlandi, lekin Telegramga yuborilmadi: {result_message}")
        
        return redirect('contact')
    
    return render(request, 'contact.html')

def courses(request):
    courses_list = Course.objects.filter(is_active=True)
    context = {
        'courses': courses_list,
    }
    return render(request, 'courses.html', context)

def teachers(request):
    teachers_list = Teacher.objects.all()
    context = {
        'teachers': teachers_list,
    }
    return render(request, 'teachers.html', context)

def courses(request):
    courses_list = Course.objects.filter(is_active=True)
    
    # Получаем параметр фильтра из URL
    level_filter = request.GET.get('level', '')
    if level_filter:
        courses_list = courses_list.filter(level=level_filter)
    
    context = {
        'courses': courses_list,
        'current_filter': level_filter,
    }
    return render(request, 'courses.html', context)