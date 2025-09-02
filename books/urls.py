from django.urls import path
from .views import (
    BookListView,
    BookDetailView,
    ReadingSessionCreateView,
    BookNoteCreateView,
    DashboardView
)

app_name = 'books'

urlpatterns = [
    path('my-books/', BookListView.as_view(), name='book-list'),
    path('book/<int:pk>/', BookDetailView.as_view(), name='book-detail'),
    path('session/new/', ReadingSessionCreateView.as_view(), name='session-create'),
    path('note/new/', BookNoteCreateView.as_view(), name='note-create'),
    path('dashboard/', DashboardView.as_view(), name='dashboard'),
]
