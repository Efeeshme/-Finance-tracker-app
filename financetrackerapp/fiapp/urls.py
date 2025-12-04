from django.urls import path
from . import views

urlpatterns = [
    
    path("", views.register_view, name="register"),  
    path("login/", views.login_view, name="login"),
    path("logout/", views.logout_view, name="logout"),

    path("salary/", views.salary_input, name="salary_input"),
    path("expenses/", views.expenses, name="expenses"),
    path("update/<int:id>/", views.update_expense, name="update_expense"),
    path("delete/<int:id>/", views.delete_expense, name="delete_expense"),
    path("reward/", views.reward_view, name="reward"),
    path("summary/", views.summary_view, name="summary"),
    path("rewardview/", views.reward_summary_view, name="rewardview"),
]