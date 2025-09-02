from django.contrib import admin
from .models import Book, ReadingSession, BookNote, ReadingGoal

# 인라인 모델 정의
class ReadingSessionInline(admin.TabularInline):
    model = ReadingSession
    extra = 1 # 추가로 표시할 빈 폼의 수

class BookNoteInline(admin.TabularInline):
    model = BookNote
    extra = 1

@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    """Book 모델 관리자 설정"""
    list_display = ('title', 'author', 'publisher', 'category', 'page_count')
    search_fields = ('title', 'author', 'isbn')
    list_filter = ('category', 'publisher')
    inlines = [ReadingSessionInline, BookNoteInline]

@admin.register(ReadingSession)
class ReadingSessionAdmin(admin.ModelAdmin):
    """ReadingSession 모델 관리자 설정"""
    list_display = ('user', 'book', 'status', 'current_page', 'last_read_date')
    search_fields = ('user__username', 'book__title')
    list_filter = ('status', 'user')
    list_editable = ('status', 'current_page') # 리스트에서 바로 수정 가능한 필드

@admin.register(BookNote)
class BookNoteAdmin(admin.ModelAdmin):
    """BookNote 모델 관리자 설정"""
    list_display = ('user', 'book', 'page', 'is_highlight', 'created_at')
    search_fields = ('user__username', 'book__title', 'content')
    list_filter = ('is_highlight', 'user')

@admin.register(ReadingGoal)
class ReadingGoalAdmin(admin.ModelAdmin):
    """ReadingGoal 모델 관리자 설정"""
    list_display = ('user', 'year', 'month', 'goal_count', 'completed_count')
    search_fields = ('user__username',)
    list_filter = ('year', 'month', 'user')