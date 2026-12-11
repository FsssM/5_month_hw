from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView

from .models import Category, Product, Review
from .serializers import (
    CategorySerializer,
    CategoryValidateSerializer,
    ProductReviewsSerializer,
    ProductSerializer,
    ProductValidateSerializer,
    ReviewSerializer,
    ReviewValidateSerializer,
)

class CategoryListAPIView(APIView):
    def get(self, request):
        categories = Category.objects.all()
        return Response(CategorySerializer(categories, many=True).data)

    def post(self, request):
        serializer = CategoryValidateSerializer(data=request.data)
        if not serializer.is_valid():
            return Response({'errors': serializer.errors}, status=status.HTTP_400_BAD_REQUEST)
        category = Category.objects.create(name=serializer.validated_data['name'])
        return Response(CategorySerializer(category).data, status=status.HTTP_201_CREATED)

class CategoryDetailAPIView(APIView):
    def get_object(self, id):
        try:
            return Category.objects.get(id=id)
        except Category.DoesNotExist:
            return None

    def get(self, request, id):
        category = self.get_object(id)
        if not category:
            return Response({'error': 'Category not found!'}, status=status.HTTP_404_NOT_FOUND)
        return Response(CategorySerializer(category).data)

    def put(self, request, id):
        category = self.get_object(id)
        if not category:
            return Response({'error': 'Category not found!'}, status=status.HTTP_404_NOT_FOUND)
        serializer = CategoryValidateSerializer(data=request.data)
        if not serializer.is_valid():
            return Response({'errors': serializer.errors}, status=status.HTTP_400_BAD_REQUEST)
        category.name = serializer.validated_data['name']
        category.save()
        return Response(CategorySerializer(category).data)

    def delete(self, request, id):
        category = self.get_object(id)
        if not category:
            return Response({'error': 'Category not found!'}, status=status.HTTP_404_NOT_FOUND)
        category.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)

class ProductListAPIView(APIView):
    def get(self, request):
        products = Product.objects.all()
        return Response(ProductSerializer(products, many=True).data)

    def post(self, request):
        serializer = ProductValidateSerializer(data=request.data)
        if not serializer.is_valid():
            return Response({'errors': serializer.errors}, status=status.HTTP_400_BAD_REQUEST)
        product = Product.objects.create(**serializer.validated_data)
        return Response(ProductSerializer(product).data, status=status.HTTP_201_CREATED)

class ProductDetailAPIView(APIView):
    def get_object(self, id):
        try:
            return Product.objects.get(id=id)
        except Product.DoesNotExist:
            return None

    def get(self, request, id):
        product = self.get_object(id)
        if not product:
            return Response({'error': 'Product not found!'}, status=status.HTTP_404_NOT_FOUND)
        return Response(ProductSerializer(product).data)

    def put(self, request, id):
        product = self.get_object(id)
        if not product:
            return Response({'error': 'Product not found!'}, status=status.HTTP_404_NOT_FOUND)
        serializer = ProductValidateSerializer(data=request.data)
        if not serializer.is_valid():
            return Response({'errors': serializer.errors}, status=status.HTTP_400_BAD_REQUEST)
        for key, value in serializer.validated_data.items():
            setattr(product, key, value)
        product.save()
        return Response(ProductSerializer(product).data)

    def delete(self, request, id):
        product = self.get_object(id)
        if not product:
            return Response({'error': 'Product not found!'}, status=status.HTTP_404_NOT_FOUND)
        product.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)

class ProductReviewsListAPIView(APIView):
    def get(self, request):
        products = Product.objects.all()
        return Response(ProductReviewsSerializer(products, many=True).data)

class ReviewListAPIView(APIView):
    def get(self, request):
        reviews = Review.objects.all()
        return Response(ReviewSerializer(reviews, many=True).data)

    def post(self, request):
        serializer = ReviewValidateSerializer(data=request.data)
        if not serializer.is_valid():
            return Response({'errors': serializer.errors}, status=status.HTTP_400_BAD_REQUEST)
        review = Review.objects.create(**serializer.validated_data)
        return Response(ReviewSerializer(review).data, status=status.HTTP_201_CREATED)

class ReviewDetailAPIView(APIView):
    def get_object(self, id):
        try:
            return Review.objects.get(id=id)
        except Review.DoesNotExist:
            return None

    def get(self, request, id):
        review = self.get_object(id)
        if not review:
            return Response({'error': 'Review not found!'}, status=status.HTTP_404_NOT_FOUND)
        return Response(ReviewSerializer(review).data)

    def put(self, request, id):
        review = self.get_object(id)
        if not review:
            return Response({'error': 'Review not found!'}, status=status.HTTP_404_NOT_FOUND)
        serializer = ReviewValidateSerializer(data=request.data)
        if not serializer.is_valid():
            return Response({'errors': serializer.errors}, status=status.HTTP_400_BAD_REQUEST)
        for key, value in serializer.validated_data.items():
            setattr(review, key, value)
        review.save()
        return Response(ReviewSerializer(review).data)

    def delete(self, request, id):
        review = self.get_object(id)
        if not review:
            return Response({'error': 'Review not found!'}, status=status.HTTP_404_NOT_FOUND)
        review.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)

# from rest_framework.decorators import api_view
# from rest_framework.response import Response
# from rest_framework import status
# from .models import Category, Product, Review
# from .serializers import (
#     CategorySerializer,
#     CategoryValidateSerializer,
#     ProductSerializer,
#     ProductReviewsSerializer,
#     ProductValidateSerializer,
#     ReviewSerializer,
#     ReviewValidateSerializer,
# )


# # === КАТЕГОРИИ ===
# @api_view(['GET', 'POST'])
# def category_list_api_view(request):
#     if request.method == 'GET':
#         categories = Category.objects.all()
#         data = CategorySerializer(categories, many=True).data
#         return Response(data=data, status=status.HTTP_200_OK)

#     elif request.method == 'POST':
#         serializer = CategoryValidateSerializer(data=request.data)
#         if not serializer.is_valid():
#             return Response(data={'errors': serializer.errors}, status=status.HTTP_400_BAD_REQUEST)

#         category = Category.objects.create(
#             name=serializer.validated_data.get('name')
#         )
#         return Response(data=CategorySerializer(category).data, status=status.HTTP_201_CREATED)


# @api_view(['GET', 'PUT', 'DELETE'])
# def category_detail_api_view(request, id):
#     try:
#         category = Category.objects.get(id=id)
#     except Category.DoesNotExist:
#         return Response(data={'error': 'Category not found!'}, status=status.HTTP_404_NOT_FOUND)

#     if request.method == 'GET':
#         data = CategorySerializer(category).data
#         return Response(data=data, status=status.HTTP_200_OK)

#     elif request.method == 'PUT':
#         serializer = CategoryValidateSerializer(data=request.data)
#         if not serializer.is_valid():
#             return Response(data={'errors': serializer.errors}, status=status.HTTP_400_BAD_REQUEST)

#         category.name = serializer.validated_data.get('name')
#         category.save()
#         return Response(data=CategorySerializer(category).data, status=status.HTTP_200_OK)

#     elif request.method == 'DELETE':
#         category.delete()
#         return Response(status=status.HTTP_204_NO_CONTENT)


# # === ТОВАРЫ ===
# @api_view(['GET', 'POST'])
# def product_list_api_view(request):
#     if request.method == 'GET':
#         products = Product.objects.all()
#         data = ProductSerializer(products, many=True).data
#         return Response(data=data, status=status.HTTP_200_OK)

#     elif request.method == 'POST':
#         serializer = ProductValidateSerializer(data=request.data)
#         if not serializer.is_valid():
#             return Response(data={'errors': serializer.errors}, status=status.HTTP_400_BAD_REQUEST)

#         product = Product.objects.create(
#             title=serializer.validated_data.get('title'),
#             description=serializer.validated_data.get('description'),
#             price=serializer.validated_data.get('price'),
#             category_id=serializer.validated_data.get('category_id'),
#         )
#         return Response(data=ProductSerializer(product).data, status=status.HTTP_201_CREATED)


# @api_view(['GET', 'PUT', 'DELETE'])
# def product_detail_api_view(request, id):
#     try:
#         product = Product.objects.get(id=id)
#     except Product.DoesNotExist:
#         return Response(data={'error': 'Product not found!'}, status=status.HTTP_404_NOT_FOUND)

#     if request.method == 'GET':
#         data = ProductSerializer(product).data
#         return Response(data=data, status=status.HTTP_200_OK)

#     elif request.method == 'PUT':
#         serializer = ProductValidateSerializer(data=request.data)
#         if not serializer.is_valid():
#             return Response(data={'errors': serializer.errors}, status=status.HTTP_400_BAD_REQUEST)

#         product.title = serializer.validated_data.get('title')
#         product.description = serializer.validated_data.get('description')
#         product.price = serializer.validated_data.get('price')
#         product.category_id = serializer.validated_data.get('category_id')
#         product.save()
#         return Response(data=ProductSerializer(product).data, status=status.HTTP_200_OK)

#     elif request.method == 'DELETE':
#         product.delete()
#         return Response(status=status.HTTP_204_NO_CONTENT)


# @api_view(['GET'])
# def product_reviews_list_api_view(request):
#     products = Product.objects.all()
#     data = ProductReviewsSerializer(products, many=True).data
#     return Response(data=data, status=status.HTTP_200_OK)


# # === ОТЗЫВЫ ===
# @api_view(['GET', 'POST'])
# def review_list_api_view(request):
#     if request.method == 'GET':
#         reviews = Review.objects.all()
#         data = ReviewSerializer(reviews, many=True).data
#         return Response(data=data, status=status.HTTP_200_OK)

#     elif request.method == 'POST':
#         serializer = ReviewValidateSerializer(data=request.data)
#         if not serializer.is_valid():
#             return Response(data={'errors': serializer.errors}, status=status.HTTP_400_BAD_REQUEST)

#         review = Review.objects.create(
#             text=serializer.validated_data.get('text'),
#             stars=serializer.validated_data.get('stars'),
#             product_id=serializer.validated_data.get('product_id'),
#         )
#         return Response(data=ReviewSerializer(review).data, status=status.HTTP_201_CREATED)


# @api_view(['GET', 'PUT', 'DELETE'])
# def review_detail_api_view(request, id):
#     try:
#         review = Review.objects.get(id=id)
#     except Review.DoesNotExist:
#         return Response(data={'error': 'Review not found!'}, status=status.HTTP_404_NOT_FOUND)

#     if request.method == 'GET':
#         data = ReviewSerializer(review).data
#         return Response(data=data, status=status.HTTP_200_OK)

#     elif request.method == 'PUT':
#         serializer = ReviewValidateSerializer(data=request.data)
#         if not serializer.is_valid():
#             return Response(data={'errors': serializer.errors}, status=status.HTTP_400_BAD_REQUEST)

#         review.text = serializer.validated_data.get('text')
#         review.stars = serializer.validated_data.get('stars')
#         review.product_id = serializer.validated_data.get('product_id')
#         review.save()
#         return Response(data=ReviewSerializer(review).data, status=status.HTTP_200_OK)

#     elif request.method == 'DELETE':
#         review.delete()
#         return Response(status=status.HTTP_204_NO_CONTENT)
