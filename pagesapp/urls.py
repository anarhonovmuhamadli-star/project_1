from django.urls import path
from .views import HomePageView,AboutPageView,ContactPageView,ProjectPageView

urlpatterns = [
    path('',HomePageView.as_view(),name='home'),
    path('about/',AboutPageView.as_view(),name='about'),
    path('contact/',ContactPageView.as_view(),name='contact'),
    path('project/',ProjectPageView.as_view(),name='project'),
]