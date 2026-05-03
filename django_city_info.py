from django.http import HttpResponse
from django.urls import path, re_path

def get_navigation():
    """Завдання 4: Механізм посилань для переходу між розділами"""
    return """
    <nav>
        <ul>
            <li><a href="/">Головна</a></li>
            <li><a href="/news/">Новини міста</a></li>
            <li><a href="/management/">Керівництво міста</a></li>
            <li><a href="/facts/">Факти про місто</a></li>
            <li><a href="/contacts/">Контактні телефони</a></li>
            <li><a href="/history/">Історія (Загальна)</a></li>
            <li><a href="/history/people/">Історія: Відомі люди</a></li>
            <li><a href="/history/photos/">Історія: Фотографії</a></li>
        </ul>
    </nav>
    <hr>
    """

def index_view(request):
    """Завдання 1: Розділ 'Головна'"""
    html = get_navigation() + "<h1>Ласкаво просимо до нашого міста!</h1><p>Це головна сторінка інформаційного порталу.</p>"
    return HttpResponse(html)

def news_view(request, *args, **kwargs):
    """Завдання 1 та 2: Розділ 'Новини' (обробляє будь-які підпапки)"""
    html = get_navigation() + "<h1>Новини міста</h1><p>Сьогодні відбулося відкриття нового парку!</p>"
    return HttpResponse(html)

def management_view(request, *args, **kwargs):
    """Завдання 1 та 2: Розділ 'Керівництво'"""
    html = get_navigation() + "<h1>Керівництво міста</h1><p>Мер міста: Іваненко Іван Іванович.</p>"
    return HttpResponse(html)

def facts_view(request, *args, **kwargs):
    """Завдання 1 та 2: Розділ 'Факти'"""
    html = get_navigation() + "<h1>Цікаві факти</h1><p>Наше місто було засноване понад 500 років тому.</p>"
    return HttpResponse(html)

def contacts_view(request, *args, **kwargs):
    """Завдання 1 та 2: Розділ 'Контакти'"""
    html = get_navigation() + "<h1>Контактні телефони</h1><p>Швидка допомога: 103<br>Поліція: 102</p>"
    return HttpResponse(html)

def history_view(request, subpage=None):
    """Завдання 3: Розділ 'Історія' з підрозділами"""
    nav = get_navigation()
    if subpage == 'people':
        content = "<h1>Відомі мешканці</h1><p>Тут інформація про видатних діячів нашого міста.</p>"
    elif subpage == 'photos':
        content = "<h1>Історичні фотографії</h1><p>[Тут могли б бути фото старого міста]</p>"
    else:
        content = "<h1>Історія міста</h1><p>Загальний огляд історичних подій від заснування до сьогодні.</p>"
    
    return HttpResponse(nav + content)

# Приклад налаштування маршрутів для urls.py вашого проекту
"""
Додайте ці маршрути у ваш файл urls.py:

from django.urls import path, re_path
from .views import (
    index_view, news_view, management_view, 
    facts_view, contacts_view, history_view
)

urlpatterns = [
    path('', index_view),
    
    # Завдання 2: re_path дозволяє обробляти будь-які вкладені адреси
    re_path(r'^news/.*$', news_view),
    re_path(r'^management/.*$', management_view),
    re_path(r'^facts/.*$', facts_view),
    re_path(r'^contacts/.*$', contacts_view),
    
    # Завдання 3: Розділ Історія
    path('history/', history_view),
    path('history/people/', history_view, {'subpage': 'people'}),
    path('history/photos/', history_view, {'subpage': 'photos'}),
]
"""
