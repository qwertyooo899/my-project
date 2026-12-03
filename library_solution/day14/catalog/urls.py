from django.urls import path
from . import views
urlpatterns = [path("", views.book_list, name="books"), path("issue/", views.issue, name="issue"), path("loans/", views.loan_list, name="loans"), path("loans/<int:pk>/return/", views.receive, name="receive")]
