from django.db import models
from django.utils.text import slugify

# Create your models here.
class Category(models.Model):
  SECTION_CHOICES=(
    ('ladies','Ladies'),
    ('men','Men'),
    ('kids','Kids'),
    ('beauty','Beauty'),
    ('home','Home')
  )
  section=models.CharField(max_length=20,choices=SECTION_CHOICES)
  name=models.CharField(max_length=100)
  description=models.TextField(blank=True)
  cover_image=models.ImageField(upload_to='category_covers/')
  slug = models.SlugField(unique=True, blank=True)

  def save(self,*args, **kwargs):
    if not self.slug:
      self.slug= slugify(f"{self.section}-{self.name}")
    super().save(*args, **kwargs)

  def __str__(self):
    return f"{self.section}-{self.name}"



class Product(models.Model):
  category=models.ForeignKey(Category, on_delete=models.CASCADE, related_name="products")
  name=models.CharField(max_length=200)
  description=models.TextField(blank=True)
  price=models.FloatField()
  discount_type=models.CharField(
    max_length=10,
    choices=(('percent','percent'),('flat','flat')),
    blank=True,
    null=True
  )
  discount_value=models.FloatField(blank=True,null=True)
  stock=models.PositiveIntegerField(default=0)
  cover_image=models.ImageField(upload_to='product_images/')
  slug=models.SlugField(unique=True,blank=True)
  def save(self,*args, **kwargs):
    if not self.slug:
      self.slug=slugify(
        f"{self.category.section}-{self.category.name}-{self.name}"
      )
    super().save(*args, **kwargs)

  def __str__(self):
    return self.name



class ProductVariant(models.Model):
  product=models.ForeignKey(Product,on_delete=models.CASCADE,related_name="variants")
  color=models.CharField(max_length=50)
  main_image=models.ImageField(upload_to="variant_images/")
  description_fit = models.TextField(blank=True)   
  material_info = models.TextField(blank=True)    
  care_guide = models.TextField(blank=True)       
  delivery_info = models.TextField(blank=True) 
  def __str__(self):
    return f"{self.product.name}={self.color}"

class ProductImage(models.Model):
  variant = models.ForeignKey(ProductVariant, on_delete=models.CASCADE, related_name="images")
  product = models.ForeignKey(Product, on_delete=models.CASCADE,null=True, blank=True)
  image = models.ImageField(upload_to="variant_images/")
  def __str__(self):
    return f"Image for {self.variant}"


class SizeVariant(models.Model):
  variant=models.ForeignKey(ProductVariant, on_delete=models.CASCADE, related_name="sizes")
  product = models.ForeignKey(Product, on_delete=models.CASCADE,null=True, blank=True)
  size = models.CharField(max_length=10)  
  width = models.CharField(max_length=50, blank=True)
  length = models.CharField(max_length=50, blank=True)
  stock = models.PositiveIntegerField(default=0)
  def __str__(self):
        return f"{self.variant.product.name} - {self.variant.color} - {self.size}"




