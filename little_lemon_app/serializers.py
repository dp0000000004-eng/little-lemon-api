from .models import Category, MenuItem
from rest_framework import serializers
from decimal import Decimal
import bleach


class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ['id', 'slug', 'title']



class MenuItemSerializer(serializers.ModelSerializer):
    category = CategorySerializer(read_only=True)
    price_after_task = serializers.SerializerMethodField(method_name="after_task")

    def validate_title(self, value):
        return bleach.clean(value)
    
    class Meta:
        model = MenuItem
        fields = ['id', 'category', 'price', 'stock', 'price_after_task']

        extra_kwargs = {
            "price":{
                "min_value":2
            },
            "stock":{
                "source":"inventory",
                "min_value":0
            },
            "price_after_task":{
                "decimal_places":2
            }
        }

    def after_task(self, product:MenuItem):
        return round(product.price * Decimal(1.1), 2)