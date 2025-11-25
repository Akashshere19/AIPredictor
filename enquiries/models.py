from django.db import models

# Create your models here.


class Enquiry(models.Model):
        CITY_CHOICES = [
      ('Mumbai','Mumbai'),
      ('Delhi','Dehli'),
      ('Pune','Pune'),
      ('Nagpur','Nagpur'),
      ('Nashik','Nashik'),
      ('Banglore','Banglore'),
      ('Coimbatore','Coimbatore')
            ]

        PROPERTY_CHOICES = [
        ('flat', 'Flat'),
        ('villa', 'Villa'),
        ('plot', 'Plot'),
             ]
        name = models.CharField(max_length=100)
        age = models.IntegerField(default=0,blank=True,null=True)
        income = models.FloatField(blank=True,null=True)
        city = models.CharField(max_length=100,choices=CITY_CHOICES)
        property_type = models.CharField(max_length=30,choices=PROPERTY_CHOICES)
        budget = models.FloatField(blank=True)
        follow_up = models.IntegerField(blank=True)
        site_visited = models.BooleanField(default=False)
        booked = models.BooleanField(default=False)
        created_at = models.DateTimeField(auto_now_add=True)
        updated_at = models.DateTimeField(auto_now=True)

        def __str__(self):
            return f"{self.name} - {self.city} - {self.booked}"
