from django.db import models


class Salesperson(models.Model):
    salesperson_id = models.AutoField(primary_key=True)
    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)

    def __str__(self):
        return f"{self.first_name} {self.last_name}"
    
class Mechanic(models.Model):
    mechanic_id = models.AutoField(primary_key=True)
    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)

    def __str__(self):
        return f"{self.first_name} {self.last_name}"
    
class Costumer(models.Model):
    costumer_id = models.AutoField(primary_key=True)
    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)
    phone_number = models.CharField(max_length=20)
    address = models.CharField(max_length=100)
    city = models.CharField(max_length=50)
    state_provience = models.CharField(max_length=50)
    postal_code = models.CharField(max_length=20)

    def __str__(self):
        return f"{self.first_name} {self.last_name}"
    
class Car(models.Model):
    car_id = models.AutoField(primary_key=True)
    serial_number = models.CharField(max_length=50)
    make = models.CharField(max_length=50)
    model = models.CharField(max_length=50)
    color = models.CharField(max_length=50)
    year = models.IntegerField()
    for_sale = models.BooleanField()

    def __str__(self):
        return f"{self.year} {self.make} {self.model}"
    


class SalesInvoice(models.Model):
    invoice_id = models.AutoField(primary_key=True)
    invoice_number = models.CharField(max_length=50)
    salesperson = models.ForeignKey(Salesperson, on_delete=models.CASCADE)
    costumer = models.ForeignKey(Costumer, on_delete=models.CASCADE)
    car = models.ForeignKey(Car, on_delete=models.CASCADE)

    def __str__(self):
        return self.invoice_number
    

class Service(models.Model):
    service_id = models.AutoField(primary_key=True)
    service_name = models.CharField(max_length=100)
    service_description = models.TextField()


    def __str__(self):
        return self.service_name
    

class ServiceTicket(models.Model):

    def __str__(self):
        return f"{self.service} - {self.car}"

class ServiceMechanic(models.Model):


    def __str__(self):
        return f"{self.mechanic} - {self.car}"


class Parts(models.Model):
    part_number = models.AutoField(primary_key=True)
    part_description = models.TextField()
    purchase_price = models.DecimalField(max_digits=10, decimal_places=2)
    retail_price = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return self.part_name