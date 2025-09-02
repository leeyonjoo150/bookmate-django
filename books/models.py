from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone

class Book(models.Model):
    """책 정보 모델"""
    isbn = models.CharField("ISBN", max_length=13, unique=True)
    title = models.CharField("제목", max_length=200)
    author = models.CharField("저자", max_length=100)
    publisher = models.CharField("출판사", max_length=100)
    page_count = models.PositiveIntegerField("페이지 수")
    category = models.CharField("카테고리", max_length=50, blank=True)

    def __str__(self):
        return self.title

class ReadingSession(models.Model):
    """독서 기록 모델"""
    STATUS_CHOICES = [
        ('reading', '읽는 중'),
        ('finished', '완독'),
        ('on_hold', '잠시 멈춤'),
    ]
    user = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name="사용자")
    book = models.ForeignKey(Book, on_delete=models.CASCADE, verbose_name="책")
    status = models.CharField("상태", max_length=10, choices=STATUS_CHOICES, default='reading')
    current_page = models.PositiveIntegerField("현재 페이지", default=0)
    start_date = models.DateField("시작일", default=timezone.now)
    last_read_date = models.DateField("마지막 독서일", auto_now=True)

    def __str__(self):
        return f"{self.user.username} - {self.book.title}"

    def update_progress(self, page):
        """독서 진행 상황을 업데이트합니다."""
        self.current_page = page
        self.save()

    def get_progress_percentage(self):
        """독서 진행률을 백분율로 반환합니다."""
        if self.book.page_count > 0:
            return (self.current_page / self.book.page_count) * 100
        return 0

class BookNote(models.Model):
    """독서 노트 모델"""
    user = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name="사용자")
    book = models.ForeignKey(Book, on_delete=models.CASCADE, verbose_name="책")
    page = models.PositiveIntegerField("페이지")
    content = models.TextField("내용")
    is_highlight = models.BooleanField("하이라이트 여부", default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Note on {self.book.title} (p.{self.page})"

class ReadingGoal(models.Model):
    """독서 목표 모델"""
    user = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name="사용자")
    year = models.PositiveIntegerField("연도")
    month = models.PositiveIntegerField("월")
    goal_count = models.PositiveIntegerField("목표 권수")
    completed_count = models.PositiveIntegerField("완료 권수", default=0)

    class Meta:
        unique_together = ('user', 'year', 'month')

    def __str__(self):
        return f"{self.user.username}'s Goal for {self.year}-{self.month}"

    def update_completed_count(self, count):
        """완료한 책의 수를 업데이트합니다."""
        self.completed_count = count
        self.save()

    def get_achievement_rate(self):
        """목표 달성률을 백분율로 반환합니다."""
        if self.goal_count > 0:
            return (self.completed_count / self.goal_count) * 100
        return 0