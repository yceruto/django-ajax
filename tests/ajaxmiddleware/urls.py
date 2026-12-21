from django.urls import path

from app import views

urlpatterns = [
    path('ajax/foo', views.foo_view, name='foo'),
    path('ajax/login-required', views.login_required_view, name='login_required'),
    path('ajax/render', views.render_view, name='render'),
    path('ajax/render-class-based-view', views.SimpleView.as_view(), name='render_class_based_view'),
    path('ajax/exception', views.exception_view, name='exception'),
    path('ajax/raise-exception', views.raise_exception_view, name='raise_exception'),
]
