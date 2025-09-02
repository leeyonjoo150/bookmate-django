from rest_framework import viewsets, permissions
from .models import Book
from .serializers import BookSerializer

class BookViewSet(viewsets.ModelViewSet):
    """Book 모델에 대한 CRUD API 뷰셋"""
    queryset = Book.objects.all()
    serializer_class = BookSerializer
    # 인증된 사용자는 모든 작업을, 비인증 사용자는 읽기만 가능하도록 설정
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]
