from django.db import models
from django.contrib.auth.models import User

class Device(models.Model):
    name = models.CharField(max_length=100)
    ip_address = models.GenericIPAddressField()
    oid = models.CharField(max_length=255)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

class Result(models.Model):
    device = models.ForeignKey(Device, on_delete=models.CASCADE)
    ch = models.IntegerField()
    SOC = models.FloatField()
    SOH = models.FloatField()
    dch = models.IntegerField()
    Cycle = models.IntegerField()
    Temps_1 = models.FloatField()
    Temps_2 = models.FloatField()
    Temps_3 = models.FloatField()
    Temps_4 = models.FloatField()
    Env_Temp = models.FloatField()
    Mos_Temp = models.FloatField()
    Batt_Volt = models.FloatField()
    Full_Capacity = models.FloatField()
    Remaining_Capacity = models.FloatField()
    timestamp = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.device.name} @ {self.timestamp}"
