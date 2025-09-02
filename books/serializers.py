from rest_framework import serializers
from .models import Book

class BookSerializer(serializers.ModelSerializer):
    """Book 모델 시리얼라이저"""
    class Meta:
        model = Book
        fields = ('id', 'isbn', 'title', 'author', 'publisher', 'page_count', 'category')
