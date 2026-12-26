from django.db import models

class Group(models.Model):
    name = models.CharField(max_length=150)
    class Meta():
        verbose_name = 'Группа'
        verbose_name_plural = 'Группы'

    def __str__(self):
        return self.name


class Students(models.Model):
    name = models.CharField(max_length=150, verbose_name="Имя")
    last_name = models.CharField(max_length=150, verbose_name='Фамилия', blank=True)
    age = models.IntegerField(verbose_name='Возраст',blank=True)
    group = models.ForeignKey(
        Group, 
        on_delete=models.PROTECT,
        related_name='students', 
        verbose_name='группа', 
        blank=True, 
        null=True)
    info = models.TextField(verbose_name="Информация",blank=True)
    img = models.ImageField(verbose_name='Фото', null= True, blank = True, upload_to = 'students/')
    ball = models.IntegerField(verbose_name='Оценка',blank=True)
    start_study = models.DateTimeField(auto_now=True,blank=True)

    class Meta():
        verbose_name = 'Студент'
        verbose_name_plural = 'Студенты'

    def __str__(self):
        return self.name






class Teacher(models.Model):
    name = models.CharField(max_length=150, verbose_name="Имя")
    last_name = models.CharField(max_length=150, verbose_name='Фамилия',  blank= True)
    age = models.IntegerField(verbose_name='Возраст',  blank= True)
    group = models.ManyToManyField(
        Group, 
        related_name='teachers', 
        verbose_name='учителя', 
        blank=True, 
        null=True
        )
    info = models.TextField(verbose_name="Информация",  blank= True)
    img = models.ImageField(verbose_name='Фото', blank= True)
   
    class Meta():
        verbose_name = 'Учитель'
        verbose_name_plural = 'Учителя'

    def __str__(self):
        return self.name