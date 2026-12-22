"""
URL configuration for shop_api project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from drf_spectacular.views import SpectacularAPIView, SpectacularSwaggerView
from product import views as product_views
from users import views as user_views

urlpatterns = [
    path('api/schema/', SpectacularAPIView.as_view(), name='schema'),
    path('api/schema/swagger-ui/', SpectacularSwaggerView.as_view(url_name='schema'), name='swagger-ui'),
    path('admin/', admin.site.urls),
    path('api/v1/categories/', product_views.CategoryListAPIView.as_view()),
    path('api/v1/categories/<int:id>/', product_views.CategoryDetailAPIView.as_view()),
    path('api/v1/products/', product_views.ProductListAPIView.as_view()),
    path('api/v1/products/reviews/', product_views.ProductReviewsListAPIView.as_view()),
    path('api/v1/products/<int:id>/', product_views.ProductDetailAPIView.as_view()),
    path('api/v1/reviews/', product_views.ReviewListAPIView.as_view()),
    path('api/v1/reviews/<int:id>/', product_views.ReviewDetailAPIView.as_view()),
    path('api/v1/users/registration/', user_views.RegistrationAPIView.as_view()),
    path('api/v1/users/confirm/', user_views.ConfirmUserAPIView.as_view()),
    path('api/v1/users/authorization/', user_views.AuthorizationAPIView.as_view()),
]

#     path('api/v1/categories/', product_views.category_list_api_view),
#     path('api/v1/categories/<int:id>/', product_views.category_detail_api_view),
#     path('api/v1/products/', product_views.product_list_api_view),
#     path('api/v1/products/reviews/', product_views.product_reviews_list_api_view),
#     path('api/v1/products/<int:id>/', product_views.product_detail_api_view),
#     path('api/v1/reviews/', product_views.review_list_api_view),
#     path('api/v1/reviews/<int:id>/', product_views.review_detail_api_view),

#     path('api/v1/users/registration/', user_views.registration_api_view),
#     path('api/v1/users/confirm/', user_views.confirm_user_api_view),
#     path('api/v1/users/authorization/', user_views.authorization_api_view),
# ]
