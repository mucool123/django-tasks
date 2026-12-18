from django.urls import path
from .views import get_all_tasks, get_task_by_id, create_task

urlpatterns = [
    path('get_all_tasks/', get_all_tasks),
    path('get_task_by_id/<int:id>/', get_task_by_id), #<int:id> is a path parameter,
    path('create_task/', create_task),
]