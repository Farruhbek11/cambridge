from django.db import models

class Course(models.Model):
    LEVEL_CHOICES = [
        ('beginner', 'Boshlang\'ich'),
        ('elementary', 'Elementar'),
        ('intermediate', 'O\'rta'),
        ('upper_intermediate', 'O\'rtadan yuqori'),
        ('advanced', 'Ilg\'or'),
    ]
    
    title = models.CharField('Kurs nomi', max_length=200)
    description = models.TextField('Kurs tavsifi')
    level = models.CharField('Darajasi', max_length=20, choices=LEVEL_CHOICES)
    duration = models.CharField('Davomiyligi', max_length=50)
    price = models.DecimalField('Narxi', max_digits=10, decimal_places=2)
    image = models.ImageField('Rasm', upload_to='courses/', blank=True)
    is_active = models.BooleanField('Faol', default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    students_count = models.IntegerField('O\'quvchilar soni', default=0)
    lessons_count = models.IntegerField('Darslar soni', default=12)
    language = models.CharField('Til', max_length=50, default='Ingliz tili')
    requirements = models.TextField('Talablar', blank=True, help_text='Kursga qatnashish uchun talablar')

    class Meta:
        verbose_name = 'Kurs'
        verbose_name_plural = 'Kurslar'

    def __str__(self):
        return self.title

class Teacher(models.Model):
    first_name = models.CharField('Ism', max_length=100)
    last_name = models.CharField('Familiya', max_length=100)
    bio = models.TextField('Biografiya')
    photo = models.ImageField('Rasm', upload_to='teachers/', blank=True)
    experience = models.IntegerField('Tajriba (yil)')
    specialization = models.CharField('Mutaxassislik', max_length=200)

    class Meta:
        verbose_name = 'O\'qituvchi'
        verbose_name_plural = 'O\'qituvchilar'

    def __str__(self):
        return f"{self.first_name} {self.last_name}"

class Contact(models.Model):
    name = models.CharField('Ism', max_length=100)
    phone = models.CharField('Telefon', max_length=20)
    email = models.EmailField('Email')
    message = models.TextField('Xabar')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = 'Aloqa'
        verbose_name_plural = 'Aloqalar'

    def __str__(self):
        return self.name
    
    