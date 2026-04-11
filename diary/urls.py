from django.urls import path

from . import views

app_name = 'diary'

urlpatterns = [
    path('', views.DiaryListView.as_view(), name='list'),
    path('<int:pk>/', views.DiaryDetailView.as_view(), name='detail'),
    path('create/', views.DiaryCreateView.as_view(), name='create'),
    path('<int:pk>/edit/', views.DiaryUpdateView.as_view(), name='update'),
    path('<int:pk>/delete/', views.DiaryDeleteView.as_view(), name='delete'),
]
