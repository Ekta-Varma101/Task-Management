from django.urls import path
from .import views

urlpatterns=[
    path('alltask/',views.alltask,name="alltask"),
    path('addtask/',views.addtask,name="addtask"),
    path('updatetask/<int:id>',views.updatetask,name="updatetask"),
    path('deletetask/<int:id>',views.deletetask,name="deletetask"),
]