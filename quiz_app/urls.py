# quiz_app/urls.py
from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("quiz/<int:quiz_id>/", views.take_quiz, name="take_quiz"),
    path('quiz/<int:quiz_id>/', views.take_quiz, name='take_quiz'),
    path('quiz/<int:quiz_id>/submit/', views.submit_quiz, name='submit_quiz'),  # Make sure this exists
    path('quiz/<int:quiz_id>/result/', views.quiz_result, name='quiz_result'), 
]


