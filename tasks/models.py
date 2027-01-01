from django.db import models

#Models are basically the way to define the structure of our data, which will be used as a standard/bnlueprint of the data
#In general, model may or may not be associated with database, but in django it is always associated with database.
#in generalized backend, if a class is associated with database table, it is called entity.
#Thus every model is an entity


# Create your models here.
class Task(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    completed = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return self.title
