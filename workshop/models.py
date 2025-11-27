from django.db import models

class Clients(models.Model):
    client_id = models.AutoField(primary_key=True)
    company_name = models.CharField(max_length=150)
    bank_account = models.CharField(max_length=34, blank=True, null=True)
    phone = models.CharField(max_length=20)
    contact_person = models.CharField(max_length=100, blank=True, null=True)
    address = models.TextField(blank=True, null=True)

    class Meta:
        db_table = 'clients'
        managed = False
        verbose_name = 'Клієнт'
        verbose_name_plural = 'Клієнти'

    def __str__(self):
        return self.company_name

class Cars(models.Model):
    BRAND_CHOICES = [
        ('fiesta', 'Fiesta'),
        ('focus', 'Focus'),
        ('fusion', 'Fusion'),
        ('mondeo', 'Mondeo'),
    ]
    
    car_id = models.AutoField(primary_key=True)
    brand = models.CharField(max_length=30, choices=BRAND_CHOICES)
    new_price = models.DecimalField(max_digits=12, decimal_places=2)
    client = models.ForeignKey(Clients, on_delete=models.CASCADE, db_column='client_id')

    class Meta:
        db_table = 'cars'
        managed = False
        verbose_name = 'Автомобіль'
        verbose_name_plural = 'Автомобілі'

    def __str__(self):
        return f"{self.get_brand_display()} ({self.client.company_name})"

class Repairs(models.Model):
    REPAIR_TYPE_CHOICES = [
        ('гарантійний', 'Гарантійний'),
        ('плановий', 'Плановий'),
        ('капітальний', 'Капітальний'),
    ]
    
    repair_id = models.AutoField(primary_key=True)
    start_date = models.DateField()
    car = models.ForeignKey(Cars, on_delete=models.CASCADE, db_column='car_id')
    repair_type = models.CharField(max_length=20, choices=REPAIR_TYPE_CHOICES)
    hourly_rate = models.DecimalField(max_digits=10, decimal_places=2)
    discount_percent = models.DecimalField(max_digits=5, decimal_places=2, default=0)
    hours_required = models.DecimalField(max_digits=6, decimal_places=2)

    class Meta:
        db_table = 'repairs'
        managed = False
        verbose_name = 'Ремонт'
        verbose_name_plural = 'Ремонти'

    def __str__(self):
        return f"Ремонт {self.car} від {self.start_date}"