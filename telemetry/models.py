from django.db import models

class SwitchInventory(models.Model):
    location = models.CharField(max_length=64)
    name = models.CharField(max_length=64, unique=True)
    role = models.CharField(max_length=64)
    ip = models.GenericIPAddressField()
    model = models.CharField(max_length=64, null=True)
    platform = models.CharField(max_length=12, null=True)
    trunk = models.CharField(max_length=100, null=True)

class ArpTable(models.Model):
    location = models.CharField(max_length=64)
    ip = models.GenericIPAddressField()
    mac = models.CharField(max_length=14)
    vlan = models.CharField(max_length=6)
    last_seen = models.DateTimeField(auto_now=True)

class MacTable(models.Model):
    location = models.CharField(max_length=64)
    mac = models.CharField(max_length=14)
    vlan = models.CharField(max_length=6)
    interface = models.CharField(max_length=32)
    switch = models.CharField(max_length=64)
    last_seen = models.DateTimeField(auto_now=True)


class WxcTable(models.Model):
    location = models.CharField(max_length=64)
    ip = models.GenericIPAddressField()
    mac = models.CharField(max_length=14)
    description = models.CharField(max_length=64)
    last_seen = models.DateTimeField(auto_now=True)


class DhcpTable(models.Model):
    ip = models.GenericIPAddressField()
    mac = models.CharField(max_length=14)
    hostname = models.CharField(max_length=32, null=True)
    description = models.CharField(max_length=64)
    last_seen = models.DateTimeField(auto_now=True)


class EndpointTable(models.Model):
    location = models.CharField(max_length=64)
    ip = models.GenericIPAddressField(null=True)
    mac = models.CharField(max_length=14)
    vlan = models.CharField(max_length=6)
    switch = models.CharField(max_length=64)
    interface = models.CharField(max_length=32)
    hostname = models.CharField(max_length=32, default="unknown")
    description = models.CharField(max_length=64, default="unknown")
    last_seen = models.DateTimeField(auto_now=True)   


class EndpointHistory(models.Model):
    location = models.CharField(max_length=64)
    ip = models.GenericIPAddressField(null=True)
    mac = models.CharField(max_length=14)
    vlan = models.CharField(max_length=6)
    switch = models.CharField(max_length=64)
    interface = models.CharField(max_length=32)
    hostname = models.CharField(max_length=32, default="unknown")
    description = models.CharField(max_length=64, default="unknown")
    firt_seen = models.DateTimeField(auto_now_add=True)
    last_seen = models.DateTimeField(auto_now=True) 
    last_state = models.CharField(max_length=14,default="unknown")
