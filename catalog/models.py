from django.db import models

class Product(models.Model):
    name = models.CharField(max_length = 200, verbose_name = 'Название')
    description = models.TextField(verbose_name = 'Описание', blank = True)
    price = models.DecimalField(max_digits = 10, decimal_places = 2, verbose_name = 'Цена')
    in_stock = models.BooleanField(default = True, verbose_name = 'В наличии')

    def __str__(self):
        return self.name
