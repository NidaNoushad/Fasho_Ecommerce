from django.contrib import admin
from .models import Category,Product,ProductVariant,ProductImage,SizeVariant

# Register your models here.

# admin.site.register(Category)

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('section', 'name', 'slug')
    prepopulated_fields = {'slug': ('name',)}


class ProductVariantInline(admin.TabularInline):
    model=ProductVariant
    extra=1


class ProductImageInline(admin.TabularInline):
    model=ProductImage
    extra=1

class SizeVariantInline(admin.TabularInline):
    model=SizeVariant
    extra=1




@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display=('id','name','category','get_section','price','stock')
    inlines=[ProductVariantInline,ProductImageInline,SizeVariantInline]
    list_filter=('category__section','category__name')
    search_fields = ('name', 'category__name')
    prepopulated_fields = {'slug': ('name', )}

    def get_section(self,obj):
        return obj.category.section
    get_section.short_description = "Main Category"

# @admin.register(ProductVariant)
# class ProductVariantAdmin(admin.ModelAdmin):
#     list_display=('product','color','get_section')
#     inlines=[ProductImageInline,SizeVariantInline]

#     def get_section(self,obj):
#         return f"{obj.category.category.section} |{obj.category.category.name}"
#     get_section.short_description='Main_Category & sub_Category'



