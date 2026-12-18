import json

from rest_framework.response import Response
from rest_framework.decorators import api_view

#views.py is the file that contains the views for the tasks app
#a view is a function that takes a request and returns a response

# Demo code:
# @api_view(['GET'])
# def add_numbers(request):
#     try:
#         a = float(request.query_params.get('a'))
#         b = float(request.query_params.get('b'))
#         result = a + b
#         return Response({"result": result}) #creating a response object
#     except Exception as e:
#         return Response({"error": str(e)}, status=400)


#-------Task 1: File Reading-------

@api_view(['GET'])
def get_all_tasks(request):
    try:
        with open('files/tasks.json', 'r') as file:
            tasks = json.load(file)
        return Response({"tasks": tasks})
    except Exception as e:
        return Response({"error": str(e)}, status=400)

@api_view(['GET'])
def get_task_by_id(request, id):
    try:
        with open('files/tasks.json', 'r') as file:
            tasks = json.load(file)
        for task in tasks:
            if task['id'] == id:
                return Response({"task": task})
        return Response({"error": "Task not found"}, status=404)
    except Exception as e:
        return Response({"error": str(e)}, status=400)


@api_view(['POST'])
def create_task(request):
    data = request.data
    with open('files/tasks.json', 'r') as file:
        tasks = json.load(file)

    data['id'] = len(tasks) + 1
    tasks.append(data)

    with open('files/tasks.json', 'w') as file:
        json.dump(tasks, file, indent=4)

    return Response({"message": "Task created successfully"}, status=201)
