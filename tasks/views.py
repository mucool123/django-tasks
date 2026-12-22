import json
from rest_framework.response import Response
from rest_framework.decorators import api_view
from rest_framework.views import APIView

class TaskView(APIView):

    def __get_all_tasks(self):
        with open('files/tasks.json', 'r') as file:
            tasks = json.load(file)
        return tasks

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
        tasks = self.__get_all_tasks()
        task = {
            "id": len(tasks) + 1,
            "title": data['title'],
            "description": data['description'],
            "completed": False
        }
        with open('files/tasks.json', 'w') as file:
            tasks.append(task)
            json.dump(tasks, file, indent=4)
        return Response({"message": "Task created successfully"}, status=201)

    def put(self, request, id):
        data = request.data
        tasks = self.__get_all_tasks()
        for task in tasks:
            if task['id'] == id:
                task['title'] = data['title']
                task['description'] = data['description']
                task['completed'] = data['completed']
                #save tasks.json
                with open('files/tasks.json', 'w') as file:
                    json.dump(tasks, file, indent=4)
                return Response({"message": "Task updated successfully"}, status=200)
        return Response({"error": "Task not found"}, status=404)

    def delete(self, request, id):
        tasks = self.__get_all_tasks()
        for task in tasks:
            if task['id'] == id:
                tasks.remove(task)
                with open('files/tasks.json', 'w') as file:
                    json.dump(tasks, file, indent=4)
                return Response({"message": "Task deleted successfully"}, status=200)
        return Response({"error": "Task not found"}, status=404)