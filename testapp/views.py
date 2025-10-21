from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import Calculator
from .serializers import CalculatorSerializer
from django.core.exceptions import ValidationError

class CalculatorAPIView(APIView):
    def get(self, request, pk=None):
        if pk:
            try:
                calculator = Calculator.objects.get(pk=pk)
                serializer = CalculatorSerializer(calculator)
                return Response(serializer.data)
            except Calculator.DoesNotExist:
                return Response({"error": "Calculator not found."}, status=status.HTTP_404_NOT_FOUND)
        else:
            calculators = Calculator.objects.all()
            serializer = CalculatorSerializer(calculators, many=True)
            return Response(serializer.data)

    def post(self, request):
         serializer = CalculatorSerializer(data=request.data)
         if serializer.is_valid():
             serializer.save()
             return Response(serializer.data, status=status.HTTP_201_CREATED)
         return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


    def put(self, request, pk):
        try:
            calculator = Calculator.objects.get(pk=pk)
        except Calculator.DoesNotExist:
            return Response({"error": "Calculator not found."}, status=status.HTTP_404_NOT_FOUND)

        operation = request.data.get('operation')
        a = request.data.get('a')
        b = request.data.get('b')

        if not operation or not a or not b:
            return Response({"error": "operation, a and b are required"}, status=status.HTTP_400_BAD_REQUEST)

        try:
            a = float(a)
            b = float(b)
        except ValueError:
            return Response({"error": "a and b must be numbers"}, status=status.HTTP_400_BAD_REQUEST)

        try:
            if operation == 'add':
                calculator.add(a, b)
            elif operation == 'subtract':
                calculator.subtract(a, b)
            elif operation == 'multiply':
                calculator.multiply(a, b)
            elif operation == 'divide':
                calculator.divide(a, b)
            else:
                return Response({"error": "Invalid operation."}, status=status.HTTP_400_BAD_REQUEST)

            serializer = CalculatorSerializer(calculator, data={'result': calculator.result}, partial=True)
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data)
            else:
                return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        except ValidationError as e:
            return Response({"error": str(e)}, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, pk):
        try:
            calculator = Calculator.objects.get(pk=pk)
        except Calculator.DoesNotExist:
            return Response({"error": "Calculator not found."}, status=status.HTTP_404_NOT_FOUND)

        calculator.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)