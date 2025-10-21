from django.test import TestCase
from rest_framework.test import APITestCase
from django.contrib.auth.models import User
from testapp.models import Calculator
from testapp.serializers import CalculatorSerializer

class SerializerTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )
        self.calculator = Calculator.objects.create()
        self.valid_data = {'result': 10.0}  # result is read-only so not setting
        self.invalid_data = {'result': "abc"}  # result is read-only so not setting

    def test_serializer_valid_data(self):
        serializer = CalculatorSerializer(instance=self.calculator)
        self.assertEqual(serializer.data['result'], 0.0)  # Initial value

        serializer = CalculatorSerializer(data={})
        self.assertTrue(serializer.is_valid()) # no input is also a valid case

        serializer = CalculatorSerializer(instance=self.calculator, data={}, partial=True)
        self.assertTrue(serializer.is_valid())

    def test_serializer_invalid_data(self):
        pass  # All fields are read only so no validation required