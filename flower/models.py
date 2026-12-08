from django.db import models


class Category(models.Model):
    id = models.AutoField(primary_key=True)
    name  = models.CharField(max_length=200)
    
    def __str__(self):
        return self.name
    
class Flowers(models.Model):
    id = models.AutoField(primary_key=True)
    product = models.CharField(max_length=200)
    composition = models.CharField(max_length=200)
    category = models.ForeignKey(Category, on_delete=models.PROTECT, related_name='category', blank=True, null=True)
    value = models.FloatField(blank=True, null=True)
    image = models.ImageField(upload_to='flower/')

    def __str__(self):
        return self.product