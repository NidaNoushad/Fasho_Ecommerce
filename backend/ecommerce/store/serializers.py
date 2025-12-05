from rest_framework import serializers
from .models import Category,Product

class CategorySerializer(serializers.ModelSerializer):
  cover_image = serializers.ImageField(use_url=True)
  class Meta:
    model=Category
    fields='__all__'

class ProductSerializer(serializers.ModelSerializer):
  category=CategorySerializer(read_only=True)
  class Meta:
    model=Product
    fields='__all__'