from django.db import models

class User(models.Model):
    Name = models.CharField(verbose_name="имя", max_length=50)
    Surname = models.CharField(verbose_name="фамилия", max_length=50)
    Patronymic = models.CharField(verbose_name="отчество", max_length=50)
    Vacation = models.CharField(verbose_name="должность", max_length=50)
    Login = models.CharField(verbose_name="логин", max_length=50)
    Password = models.CharField(verbose_name="пароль", max_length=50)

class Vacation(models.Model):
    Name = models.CharField(verbose_name="название", max_length=50)

class Project(models.Model):
    Name = models.CharField(verbose_name="название", max_length=100)
    Description = models.TextField(verbose_name=("описание"))
    Primair_link = models.TextField(verbose_name="ссылки на примеры")
    Primair_file = models.FileField(verbose_name="файлы с примерами")
    Stock_files = models.FileField(verbose_name="файлы для работы")
    Deadline = models.DateField(verbose_name="дедлайн")

class Task(models.Model):
    Name =  models.CharField(verbose_name="название", max_length=50)
    Description = models.TextField(verbose_name="описание")
    Deadline = models.DateField(verbose_name="дедлайн")
    Primair_link = models.TextField(verbose_name="ссылки на примеры")
    Primair_file = models.FileField(verbose_name="файлы с примерами")
    Stock_files = models.FileField(verbose_name="файлы для работы")
    UserName = models.CharField(verbose_name="имя", max_length=50)
    UserSurname = models.CharField(verbose_name="фамилия", max_length=50)
    Vacation = models.CharField(verbose_name="должность", max_length=50)