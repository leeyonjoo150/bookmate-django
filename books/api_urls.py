from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .api_views import BookViewSet

# DefaultRouter를 생성합니다.
router = DefaultRouter()
# 'books'라는 URL prefix로 BookViewSet을 등록합니다.
router.register(r'books', BookViewSet)

# API URL 패턴을 정의합니다.
urlpatterns = [
    # 라우터가 생성한 URL들을 포함합니다.
    path('', include(router.urls)),
]
