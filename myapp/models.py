
from django.db import models
from django.contrib.auth.models import User

# Create your models here.


class Agent(models.Model):
    LOGIN = models.OneToOneField(User, on_delete=models.CASCADE)
    name = models.CharField(max_length=100)
    email = models.CharField(max_length=100)
    place = models.CharField(max_length=100)
    phone = models.CharField(max_length=20)
    photo = models.FileField()
    status = models.CharField(max_length=50)



class Guide(models.Model):
    LOGIN = models.OneToOneField(User, on_delete=models.CASCADE)
    AGENT = models.ForeignKey(Agent, on_delete=models.CASCADE)
    name = models.CharField(max_length=100)
    email = models.CharField(max_length=100)
    phone = models.CharField(max_length=20)
    place = models.CharField(max_length=100)
    photo = models.FileField()

class UserProfile(models.Model):
    LOGIN = models.OneToOneField(User, on_delete=models.CASCADE)
    name = models.CharField(max_length=100)
    email = models.CharField(max_length=100)
    place = models.CharField(max_length=100)
    dob = models.CharField(max_length=20)
    phone = models.CharField(max_length=20)
    photo = models.FileField()



class WildlifePlace(models.Model):
    place_name = models.CharField(max_length=100)
    description = models.CharField(max_length=100)
    location = models.CharField(max_length=200)
    type = models.CharField(max_length=200)
    latitute = models.CharField(max_length=200)
    longitude = models.CharField(max_length=200)
    image = models.FileField()



class Package(models.Model):
    AGENT = models.ForeignKey(Agent, on_delete=models.CASCADE)
    PLACE = models.ForeignKey(WildlifePlace, on_delete=models.CASCADE)
    title = models.CharField(max_length=100)
    description = models.TextField()
    price = models.CharField(max_length=50)
    days = models.CharField(max_length=20)
    image = models.FileField()

class Assign_package(models.Model):
    BOOKING = models.OneToOneField('Booking', on_delete=models.CASCADE, null=True, blank=True)
    GUIDE = models.ForeignKey(Guide, on_delete=models.CASCADE)
    PACKAGE = models.ForeignKey(Package, on_delete=models.CASCADE)
    status = models.CharField(max_length=20, default='assigned')
    date = models.CharField(max_length=20)


class TourReport(models.Model):
    ASSIGN = models.ForeignKey(Assign_package, on_delete=models.CASCADE)
    report = models.TextField()
    update = models.TextField()
    date = models.DateField(auto_now_add=True)

class Booking(models.Model):
    USER = models.ForeignKey(UserProfile, on_delete=models.CASCADE)
    PACKAGE = models.ForeignKey(Package, on_delete=models.CASCADE)
    booked_date = models.CharField(max_length=50)
    from_date = models.CharField(max_length=50)
    status = models.CharField(max_length=50)

class Complaint(models.Model):
    USER = models.ForeignKey(UserProfile, on_delete=models.CASCADE)
    complaint = models.CharField(max_length=100)
    reply = models.CharField(max_length=100)
    date = models.DateField()

class Feedback(models.Model):
    USER = models.ForeignKey(UserProfile, on_delete=models.CASCADE)
    feedback = models.TextField()
    date = models.DateField()

class Rating(models.Model):
    USER = models.ForeignKey(UserProfile, on_delete=models.CASCADE)
    PLACE = models.ForeignKey(WildlifePlace, on_delete=models.CASCADE)
    rating = models.IntegerField()
    review = models.TextField()

class AnimalImage(models.Model):
    USER = models.ForeignKey(User, on_delete=models.CASCADE)
    image = models.ImageField(upload_to='animal_images')
    prediction = models.CharField(max_length=100)
    confidence = models.FloatField()
    date = models.DateTimeField(auto_now_add=True)


class AnimalChat(models.Model):
    USER = models.ForeignKey(User, on_delete=models.CASCADE)
    animal = models.CharField(max_length=100)
    question = models.TextField()
    answer = models.TextField()
    date = models.DateTimeField(auto_now_add=True)


