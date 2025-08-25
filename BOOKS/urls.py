from django.urls import path
from.import views
urlpatterns=[
    path('',views.books),
    path('insert/',views.booksinsert ,name='inserturl'),
    path('select/',views.select, name='selecturl'),
    path('update/<int:pk>',views.updatebook, name='updateurl'),
    path('delete/<int:pk>',views.deletebook, name='deleteurl')
]