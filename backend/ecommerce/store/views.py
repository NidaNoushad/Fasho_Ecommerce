from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from .models import Category,Product
from rest_framework import status
from .serializers import CategorySerializer,ProductSerializer



# Create your views here.
class CategoryList(APIView):
  def get(self,request):
    categories=Category.objects.all()
    serializer=CategorySerializer(categories,many=True)
    return Response(serializer.data)



class ProductList(APIView):
  def get(self,request):
    section=request.query_params.get('section')
    subcategory=request.query_params.get("subcategory")
    qs=Product.objects.all()

    if section:
      qs = qs.filter(category__section=section)
    
    if subcategory:
      qs = qs.filter(category__name__iexact=subcategory)
     

    serializer=ProductSerializer(qs,many=True,context={'request':request})
    return Response(serializer.data,status=status.HTTP_200_OK)
