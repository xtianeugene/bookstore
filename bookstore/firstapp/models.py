from django.db import models


class Book(models.Model):
    title = models.CharField(max_length=100)
    author = models.CharField(max_length=100)
    price = models.DecimalField(max_digits=5, decimal_places=2)
    description = models.TextField(blank=True)

    # REMOVE THESE LINES or comment them out for now:
    # pages = models.IntegerField(default=320)
    # isbn = models.CharField(max_length=13, blank=True)
    # publish_date = models.DateField(null=True, blank=True)

    def __str__(self):
        return self.title


class Order(models.Model):
    customer_name = models.CharField(max_length=100)
    customer_email = models.EmailField()
    book = models.ForeignKey(Book, on_delete=models.CASCADE)
    quantity = models.IntegerField(default=1)
    ordered_date = models.DateTimeField(auto_now_add=True)

    def total_price(self):
        return self.quantity * self.book.price