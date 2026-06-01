from django.db import models
from django.utils import timezone
from django.core.exceptions import ValidationError


class Branch(models.Model):
    name = models.CharField(max_length=100)
    city = models.CharField(max_length=100)
    address = models.TextField(blank=True)
    phone = models.CharField(max_length=50, blank=True)
    email = models.EmailField(blank=True)
    description = models.TextField(blank=True)
    photo = models.ImageField(upload_to='branches/', blank=True, null=True)

    def __str__(self):
        return f"{self.name} ({self.city})"


class BranchPhoto(models.Model):
    branch = models.ForeignKey(Branch, on_delete=models.CASCADE, related_name='photos')
    image = models.ImageField(upload_to='branches/')
    order = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['order', 'created_at']

    def __str__(self):
        return f"{self.branch.name} - Photo {self.order + 1}"

    def clean(self):
        if self.branch.photos.exclude(pk=self.pk).count() >= 5:
            raise ValidationError('Maximum 5 photos allowed per branch')


class RoomType(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    price = models.DecimalField(max_digits=8, decimal_places=2)
    photo = models.ImageField(upload_to='room_types/', blank=True, null=True)

    def __str__(self):
        return f"{self.name} - {self.price}"


class RoomTypePhoto(models.Model):
    room_type = models.ForeignKey(RoomType, on_delete=models.CASCADE, related_name='photos')
    image = models.ImageField(upload_to='room_types/')
    order = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['order', 'created_at']

    def __str__(self):
        return f"{self.room_type.name} - Photo {self.order + 1}"

    def clean(self):
        if self.room_type.photos.exclude(pk=self.pk).count() >= 3:
            raise ValidationError('Maximum 3 photos allowed per room type')


class Room(models.Model):
    number = models.CharField(max_length=50)
    branch = models.ForeignKey(Branch, on_delete=models.CASCADE, related_name='rooms')
    room_type = models.ForeignKey(RoomType, on_delete=models.SET_NULL, null=True, blank=True)
    is_available = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.number} @ {self.branch.name}"


class RoomPhoto(models.Model):
    room = models.ForeignKey(Room, on_delete=models.CASCADE, related_name='photos')
    image = models.ImageField(upload_to='rooms/')
    order = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['order', 'created_at']

    def __str__(self):
        return f"Room {self.room.number} - Photo {self.order + 1}"

    def clean(self):
        if self.room.photos.exclude(pk=self.pk).count() >= 5:
            raise ValidationError('Maximum 5 photos allowed per room')


class Booking(models.Model):
    guest_name = models.CharField(max_length=200)
    email = models.EmailField()
    phone = models.CharField(max_length=50, blank=True)
    branch = models.ForeignKey(Branch, on_delete=models.SET_NULL, null=True, blank=True)
    room = models.ForeignKey(Room, on_delete=models.SET_NULL, null=True, blank=True)
    room_type = models.ForeignKey(RoomType, on_delete=models.SET_NULL, null=True, blank=True)
    check_in = models.DateTimeField()
    check_out = models.DateTimeField()
    created_at = models.DateTimeField(default=timezone.now)

    def __str__(self):
        return f"Booking for {self.guest_name} at {self.branch}"
