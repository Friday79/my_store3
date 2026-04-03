from django.urls import path
from . import views

urlpatterns = [
    path('', views.home_view, name='home'),
    path('vote/', views.vote_view, name='vote'),
    path('results/', views.results_view, name='results'),
]