from django.test import TestCase
from django.core.exceptions import ValidationError
from django.contrib.auth.models import User
from testapp.models import Calculator

class ModelTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )
        self.calculator = Calculator.objects.create()

    def test_model_creation(self):
        calculator = Calculator.objects.create()
        self.assertIsInstance(calculator, Calculator)
        self.assertEqual(calculator.result, 0.0)

    def test_model_validation(self):
        with self.assertRaises(ValidationError):
            self.calculator.add("abc", 5.0)
        with self.assertRaises(ValidationError):
            self.calculator.subtract(5.0, "abc")
        with self.assertRaises(ValidationError):
            self.calculator.multiply("abc", 5.0)
        with self.assertRaises(ValidationError):
            self.calculator.divide(5.0, "abc")
        with self.assertRaises(ValidationError):
            self.calculator.divide(5.0, 0.0)

    def test_model_methods(self):
        self.calculator.add(5.0, 3.0)
        self.assertEqual(self.calculator.result, 8.0)

        self.calculator.subtract(10.0, 4.0)
        self.assertEqual(self.calculator.result, 6.0)

        self.calculator.multiply(2.5, 4.0)
        self.assertEqual(self.calculator.result, 10.0)

        self.calculator.divide(20.0, 5.0)
        self.assertEqual(self.calculator.result, 4.0)

        self.assertEqual(self.calculator.get_result(), 4.0)

        self.calculator.clear()
        self.assertEqual(self.calculator.result, 0.0)

    def test_model_str(self):
        self.assertEqual(str(self.calculator), f"Calculator (Result: {self.calculator.result})")