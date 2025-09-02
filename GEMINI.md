# Gemini 코드 어시스턴트 컨텍스트: bookmate

## 프로젝트 개요

이것은 "bookmate"라는 이름의 **독서 관리 서비스**를 위한 Django 프로젝트입니다.

## 기술 스택
*   **언어:** Python
*   **프레임워크:** Django
*   **데이터베이스:** SQLite

## 주요 기능
*   책 등록 및 관리
*   독서 진행 상황 추적
*   독서 노트 작성
*   통계 및 분석

## 빌드 및 실행

*   **개발 서버 실행:**
    ```bash
    python manage.py runserver
    ```

*   **데이터베이스 마이그레이션 생성 (모델 변경 후):**
    ```bash
    python manage.py makemigrations
    ```

*   **데이터베이스 마이그레이션 적용:**
    ```bash
    python manage.py migrate
    ```

*   **테스트 실행:**
    ```bash
    python manage.py test
    ```

*   **슈퍼유저 생성 (관리자 접근용):**
    ```bash
    python manage.py createsuperuser
    ```

## 개발 규칙

이 프로젝트는 표준 Django 프로젝트 구조를 따릅니다.

*   **프로젝트 수준의 설정**은 `config/` 디렉토리에 있습니다.
*   **앱 특정 로직**은 `books/` 앱 디렉토리 내에 캡슐화되어 있습니다.
    *   **모델:** `books/models.py`에서 데이터베이스 테이블을 정의합니다.
    *   **뷰:** `books/views.py`에서 요청 처리 로직을 작성합니다.
    *   **URL:** 앱 특정 URL 패턴은 `books/urls.py` 파일에 생성하고 메인 `config/urls.py`에 포함시켜야 합니다.
    *   **관리자:** `books/admin.py`에서 Django 관리자 인터페이스에 모델을 등록합니다.

## 코딩 규칙
*   모델명은 단수형을 사용합니다. (예: `Book`)
*   필요시 한글 주석을 포함하여 코드의 가독성을 높입니다.
*   PEP 8 파이썬 코딩 스타일 가이드를 준수합니다.