from django.db import models

# Create your models here.

class Category(models.Model):
    title = models.CharField(max_length=255)
    slug = models.SlugField()

    def __str__(self):
        return self.title

class MenuItem(models.Model):
    title = models.CharField(max_length=255)
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name="category", default=1)
    price = models.DecimalField(max_digits=6, decimal_places=2)
    inventory = models.IntegerField(null=True, blank=True)
    is_discount_session = models.BooleanField(default=False)
    discount = models.SmallIntegerField(null=True , blank=True)

    def __str__(self):
        return f"{self.category.title}"

    @property
    def get_is_discount_session(self):
        return self.is_discount_session

    @property
    def get_discount(self):
        return self.discount