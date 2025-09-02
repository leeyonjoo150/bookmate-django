from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.views.generic import ListView, DetailView, CreateView, TemplateView
from django.urls import reverse_lazy
from .models import Book, ReadingSession, BookNote, ReadingGoal
from django.utils import timezone

class BookListView(LoginRequiredMixin, ListView):
    """내 서재 목록 뷰"""
    model = Book
    template_name = 'books/book_list.html'
    context_object_name = 'books'

    def get_queryset(self):
        # 현재 로그인한 사용자가 독서 세션을 시작한 책들만 필터링
        return Book.objects.filter(readingsession__user=self.request.user).distinct()

class BookDetailView(LoginRequiredMixin, UserPassesTestMixin, DetailView):
    """책 상세 정보 뷰"""
    model = Book
    template_name = 'books/book_detail.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        # 현재 사용자의 독서 세션과 노트를 컨텍스트에 추가
        context['session'] = ReadingSession.objects.filter(user=self.request.user, book=self.object).first()
        context['notes'] = BookNote.objects.filter(user=self.request.user, book=self.object).order_by('-created_at')
        return context

    def test_func(self):
        # 사용자가 이 책에 대한 독서 세션을 가지고 있는지 확인
        return ReadingSession.objects.filter(user=self.request.user, book=self.get_object()).exists()

class ReadingSessionCreateView(LoginRequiredMixin, CreateView):
    """독서 시작 뷰"""
    model = ReadingSession
    fields = ['book']
    template_name = 'books/readingsession_form.html'

    def form_valid(self, form):
        # form 인스턴스의 사용자를 현재 사용자로 설정
        form.instance.user = self.request.user
        return super().form_valid(form)

    def get_success_url(self):
        # 성공 시 생성된 독서 세션의 책 상세 페이지로 리디렉션
        return reverse_lazy('book-detail', kwargs={'pk': self.object.book.pk})

class BookNoteCreateView(LoginRequiredMixin, CreateView):
    """독서 노트 작성 뷰"""
    model = BookNote
    fields = ['book', 'page', 'content', 'is_highlight']
    template_name = 'books/booknote_form.html'

    def form_valid(self, form):
        form.instance.user = self.request.user
        return super().form_valid(form)

    def get_success_url(self):
        return reverse_lazy('book-detail', kwargs={'pk': self.object.book.pk})

class DashboardView(LoginRequiredMixin, TemplateView):
    """대시보드 뷰"""
    template_name = 'books/dashboard.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        user = self.request.user
        now = timezone.now()

        # 이번 달 독서 목표
        goal = ReadingGoal.objects.filter(user=user, year=now.year, month=now.month).first()
        context['goal'] = goal

        # 진행 중인 독서 세션
        context['reading_sessions'] = ReadingSession.objects.filter(user=user, status='reading')

        # 최근 작성한 노트
        context['recent_notes'] = BookNote.objects.filter(user=user).order_by('-created_at')[:5]

        # 월별 통계
        if goal:
            context['achievement_rate'] = goal.get_achievement_rate()
        
        return context