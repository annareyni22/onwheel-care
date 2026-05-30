from django.db import models

# model for services
class TypeService(models.Model):
    service_name = models.CharField(max_length=50, unique=True)

    def __str__(self):
        return self.service_name

        
class Services(models.Model):
    LIVE = 1
    DELETE = 0
    DELETE_CHOICE = ((LIVE, 'Live'), (DELETE, 'Delete'))
    
    title = models.CharField(max_length=20)
    service_type = models.ForeignKey(
        TypeService,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='services',
        verbose_name='Service Name'
    )
    price = models.FloatField()
    description = models.TextField(max_length=50)
    image = models.ImageField(upload_to='media/')
    priority = models.IntegerField(default=0)
    delete_status = models.IntegerField(choices=DELETE_CHOICE, default=LIVE)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self) -> str:
        return self.title


