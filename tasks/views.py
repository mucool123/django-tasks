import json
from rest_framework.response import Response
from rest_framework.decorators import api_view
from rest_framework.views import APIView

class TaskView(APIView):

    def __get_all_tasks(self):
        try:
            with open('files/tasks.json', 'r') as file:
                tasks = json.load(file)
            return tasks
        except FileNotFoundError:
            return []
        except json.JSONDecodeError:
            return []

    #get task
    def get(self, request, id=None):
        tasks = self.__get_all_tasks()
        if id is None:
            return Response({"tasks": tasks})
        else:
            for task in tasks:
                if task['id'] == id:
                    return Response({"task": task})
            return Response({"error": "Task not found"}, status=404)

    def post(self, request):
        data = request.data
        if 'title' not in data or 'description' not in data:
            return Response({"error": "title and description are required"}, status=400)
        tasks = self.__get_all_tasks()
        new_id = max([task['id'] for task in tasks], default=0) + 1
        task = {
            "id": new_id,
            "title": data['title'],
            "description": data['description'],
            "completed": False
        }
        try:
            with open('files/tasks.json', 'w') as file:
                tasks.append(task)
                json.dump(tasks, file, indent=4)
            return Response({"message": "Task created successfully"}, status=201)
        except (IOError, json.JSONEncodeError):
            return Response({"error": "Failed to save task"}, status=500)

    def put(self, request, id):
        data = request.data
        if not data:
            return Response({"error": "No data provided for update"}, status=400)
        tasks = self.__get_all_tasks()
        for task in tasks:
            if task['id'] == id:
                if 'title' in data:
                    task['title'] = data['title']
                if 'description' in data:
                    task['description'] = data['description']
                if 'completed' in data:
                    task['completed'] = data['completed']
                #save tasks.json
                try:
                    with open('files/tasks.json', 'w') as file:
                        json.dump(tasks, file, indent=4)
                    return Response({"message": "Task updated successfully"}, status=200)
                except (IOError, json.JSONEncodeError):
                    return Response({"error": "Failed to update task"}, status=500)
        return Response({"error": "Task not found"}, status=404)

    def delete(self, request, id):
        tasks = self.__get_all_tasks()
        for task in tasks:
            if task['id'] == id:
                tasks.remove(task)
                try:
                    with open('files/tasks.json', 'w') as file:
                        json.dump(tasks, file, indent=4)
                    return Response(status=204)
                except (IOError, json.JSONEncodeError):
                    return Response({"error": "Failed to delete task"}, status=500)
        return Response({"error": "Task not found"}, status=404)