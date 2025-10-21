from django.db import models
from django.contrib.auth.models import User
from django.core.exceptions import ValidationError

class Calculator(models.Model):
    result = models.FloatField(default=0.0)

    def add(self, a, b):
        if not isinstance(a, float) or not isinstance(b, float):
            raise ValidationError("Inputs must be floating-point numbers.")
        self.result = a + b
        return self.result

    def subtract(self, a, b):
        if not isinstance(a, float) or not isinstance(b, float):
            raise ValidationError("Inputs must be floating-point numbers.")
        self.result = a - b
        return self.result

    def multiply(self, a, b):
        if not isinstance(a, float) or not isinstance(b, float):
            raise ValidationError("Inputs must be floating-point numbers.")
        self.result = a * b
        return self.result

    def divide(self, a, b):
        if not isinstance(a, float) or not isinstance(b, float):
            raise ValidationError("Inputs must be floating-point numbers.")
        if b == 0:
            raise ValidationError("Cannot divide by zero.")
        self.result = a / b
        return self.result

    def get_result(self):
        return self.result

    def clear(self):
        self.result = 0.0

    def __str__(self):
        return f"Calculator (Result: {self.result})"