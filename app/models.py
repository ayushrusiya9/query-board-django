from django.db import models

# Create your models here.
class Query(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    query = models.TextField()
    status = models.CharField(max_length=50, default='Pending')
    solution = models.TextField(blank=True, null=True, default='Not Solved Yet')

    class   Meta:
        db_table = 'queries'
    
    def __str__(self):
        return self.name + " - " + str(self.query_no)

