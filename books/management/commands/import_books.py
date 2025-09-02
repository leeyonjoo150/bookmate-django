import csv
from django.core.management.base import BaseCommand, CommandError
from books.models import Book

class Command(BaseCommand):
    help = '''
    CSV 파일로부터 책 정보를 임포트합니다.
    사용법: python manage.py import_books <csv_file_path>
    예시: python manage.py import_books sample_books.csv
    '''

    def add_arguments(self, parser):
        parser.add_argument('csv_file', type=str, help='책 정보가 담긴 CSV 파일 경로')

    def handle(self, *args, **options):
        csv_file_path = options['csv_file']

        try:
            with open(csv_file_path, 'r', encoding='utf-8') as file:
                reader = csv.reader(file)
                # 헤더 스킵 (필요하다면)
                next(reader, None)  

                imported_count = 0
                updated_count = 0

                for row in reader:
                    try:
                        isbn, title, author, publisher, page_count, category = row
                        
                        book, created = Book.objects.get_or_create(
                            isbn=isbn,
                            defaults={
                                'title': title,
                                'author': author,
                                'publisher': publisher,
                                'page_count': int(page_count),
                                'category': category
                            }
                        )

                        if created:
                            imported_count += 1
                            self.stdout.write(self.style.SUCCESS(f'새로운 책 추가: "{book.title}"'))
                        else:
                            # 이미 존재하는 경우 업데이트 (선택적)
                            book.title = title
                            book.author = author
                            book.publisher = publisher
                            book.page_count = int(page_count)
                            book.category = category
                            book.save()
                            updated_count += 1
                            self.stdout.write(self.style.WARNING(f'기존 책 정보 업데이트: "{book.title}"'))

                    except ValueError:
                        self.stderr.write(self.style.ERROR(f'잘못된 데이터 형식의 행을 건너뜁니다: {row}'))
                    except Exception as e:
                        self.stderr.write(self.style.ERROR(f'오류 발생: {e}, 행: {row}'))

            self.stdout.write(self.style.SUCCESS(f'\n총 {imported_count}개의 책을 새로 추가했고, {updated_count}개의 책 정보를 업데이트했습니다.'))

        except FileNotFoundError:
            raise CommandError(f'파일을 찾을 수 없습니다: "{csv_file_path}"')
        except Exception as e:
            raise CommandError(f'파일 처리 중 오류 발생: {e}')
