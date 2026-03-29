from django.urls import path
from .views import (
    SignupView, 
    LoginView,
    GuestLoginView,
    logout_view,
    DashboardView,
    AnalyticsView,
    SustainabilityView,
    SimulationView,
    DataUploadView,
    OptimizationView
)

urlpatterns = [
    path('signup/', SignupView.as_view(), name='signup'),
    path('login/', LoginView.as_view(), name='login'),
    path('guest-login/', GuestLoginView.as_view(), name='guest_login'),
    path('logout/', logout_view, name='logout'),
    path('dashboard/', DashboardView.as_view(), name='dashboard'),
    path('analytics/', AnalyticsView.as_view(), name='analytics'),
    path('sustainability/', SustainabilityView.as_view(), name='sustainability'),
    path('simulation/', SimulationView.as_view(), name='simulation'),
    path('data-upload/', DataUploadView.as_view(), name='data_upload'),
    path('optimization/', OptimizationView.as_view(), name='optimization'),
]
