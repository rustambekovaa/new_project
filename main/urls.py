from django.urls import path
from . import views
from django.conf import settings
from django.conf.urls.static import static


urlpatterns = [
    path('', views.home, name = 'home'),
    path('teachers/', views.list_teachers, name = 'list_teachers'),
    path('students/', views.list_students, name = 'list_students'),
    path('students/<int:pk>/', views.detail_stud, name = 'detail_stud'),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
