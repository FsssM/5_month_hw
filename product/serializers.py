from rest_framework import serializers
from rest_framework.exceptions import ValidationError
from django.db.models import Avg
from .models import Category, Product, Review


class ReviewSerializer(serializers.ModelSerializer):
    class Meta:
        model = Review
        fields = ['id', 'text', 'stars', 'product']


class CategorySerializer(serializers.ModelSerializer):
    products_count = serializers.SerializerMethodField(read_only=True)

    class Meta:
        model = Category
        fields = ['id', 'name', 'products_count']

    def get_products_count(self, category):
        return category.products.count()


class ProductSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = ['id', 'title', 'description', 'price', 'category']


class ProductReviewsSerializer(serializers.ModelSerializer):
    reviews = ReviewSerializer(many=True, read_only=True)
    rating = serializers.SerializerMethodField()

    class Meta:
        model = Product
        fields = ['id', 'title', 'description', 'price', 'category', 'reviews', 'rating']

    def get_rating(self, product):
        avg_rating = product.reviews.aggregate(Avg('stars'))['stars__avg']
        return round(avg_rating, 1) if avg_rating is not None else 0


class CategoryValidateSerializer(serializers.Serializer):
    name = serializers.CharField(min_length=2, max_length=255)

    def validate_name(self, name):
        clean_name = name.strip()
        if not clean_name:
            raise ValidationError("Название категории не может быть пустым!")
        if clean_name.isdigit():
            raise ValidationError("Название категории не может состоять только из цифр!")
        return clean_name


class ProductValidateSerializer(serializers.Serializer):
    title = serializers.CharField(min_length=2, max_length=255)
    description = serializers.CharField(required=False, allow_blank=True, default="")
    price = serializers.DecimalField(max_digits=10, decimal_places=2)
    category_id = serializers.IntegerField()

    def validate_title(self, title):
        clean_title = title.strip()
        if not clean_title:
            raise ValidationError("Название товара не может быть пустым!")
        return clean_title

    def validate_price(self, price):
        if price <= 0:
            raise ValidationError("Цена товара должна быть больше нуля!")
        return price

    def validate_category_id(self, category_id):
        if not Category.objects.filter(id=category_id).exists():
            raise ValidationError("Категория с таким ID не найдена!")
        return category_id


class ReviewValidateSerializer(serializers.Serializer):
    text = serializers.CharField(min_length=3)
    stars = serializers.IntegerField(min_value=1, max_value=5)
    product_id = serializers.IntegerField()

    def validate_text(self, text):
        clean_text = text.strip()
        if len(clean_text) < 3:
            raise ValidationError("Текст отзыва должен содержать минимум 3 символа!")
        return clean_text

    def validate_product_id(self, product_id):
        if not Product.objects.filter(id=product_id).exists():
            raise ValidationError("Товар с таким ID не найден!")
        return product_id
