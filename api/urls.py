from django.urls import path
from.import views
urlpatterns=[
    path('getbook/',views.getemployee),
    path('bookmodify/<int:pk>/',views.Modifybooklib)
]