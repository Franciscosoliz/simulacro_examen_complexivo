from django.db import models


class Shows(models.Model):
    id = models.CompositePrimaryKey(max_length=120, unique=True)
    movie_title = models.CharField(max_length=120, unique=True)
    room = models.IntegerField()
    price = models.DecimalField(
        max_digits=10,  # total de dígitos
        decimal_places=2,  # decimales
        default=0
    )
    available_seats = models.CharField(max_length=120, unique=True)

    def __str__(self):
        return self.id

class Reservation(models.Model):
    id = models.ForeignKey(Shows, on_delete=models.PROTECT, related_name="reservaciones")
    modshow_id = models.CharField(max_length=120)
    customer_name = models.CharField(max_length=120, unique=True)
    seats = models.CharField(max_length=20, unique=True)
    status = models.CharField(max_length=60, blank=True, default="")
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Estado(models.TextChoices):
        PENDIENTE = "pendiente", "Pendiente"
        EN_PROCESO = "en_proceso", "En proceso"
        FINALIZADO = "finalizado", "Finalizado"

    estado = models.CharField(
        max_length=20,
        choices=Estado.choices,
        default=Estado.PENDIENTE
    )

    def __str__(self):
        return f"{self.id} {self.modshow_id} {self.customer_name} {self.seats} "
