from django.http import HttpResponse
from datetime import datetime, date, timedelta

def current_datetime_view(request):
    """Завдання 3: Вивід поточної дати та часу"""
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    return HttpResponse(f"<h1>Поточна дата та час:</h1><p>{now}</p>")

def multiplication_table_view(request):
    """Завдання 4: Таблиця множення від 1 до 10"""
    html = "<h1>Таблиця множення</h1><table border='1' cellpadding='5'>"
    for i in range(1, 11):
        html += "<tr>"
        for j in range(1, 11):
            html += f"<td>{i} * {j} = {i * j}</td>"
        html += "</tr>"
    html += "</table>"
    return HttpResponse(html)

def programmers_day_view(request):
    """Завдання 5: День програміста (256-й день року)"""
    current_year = datetime.now().year
    # 256-й день року — це 1 січня + 255 днів
    prog_day = date(current_year, 1, 1) + timedelta(days=255)
    
    return HttpResponse(
        f"<h1>День програміста у {current_year} році:</h1>"
        f"<p>{prog_day.strftime('%d.%m.%Y')}</p>"
        f"<p>(Це 256-й день року)</p>"
    )

# Код для urls.py (маршрутизація)
"""
Додайте це у файл urls.py вашого проекту:

from django.urls import path
from .views import current_datetime_view, multiplication_table_view, programmers_day_view

urlpatterns = [
    path('datetime/', current_datetime_view),
    path('multiplication/', multiplication_table_view),
    path('programmer-day/', programmers_day_view),
]
"""