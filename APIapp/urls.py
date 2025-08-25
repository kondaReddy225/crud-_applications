from django. urls import path
from.import views
urlpatterns=[
    path('secondAPI/',views.GetBook),
    path('JKR/<int:pk>/',views.updateBook),
]