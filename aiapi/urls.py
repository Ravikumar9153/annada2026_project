from django.urls import path
from . import views

urlpatterns = [         # the homepage
    path("textquery/", views.text_generator, name="text_generator"),
    path("quiz/", views.generate_quiz, name="generate_quiz"),
    path("play/", views.take_quiz, name="take_quiz"),
    path("results/", views.quiz_results, name="quiz_results"),
]