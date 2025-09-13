from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import Calculation
from .serializers import CalculationSerializer


class CalculatorAPIView(APIView):
    """
    API endpoint for performing basic arithmetic operations.
    """
    result = 0.0  # Class variable to store the current result

    def get(self, request):
        """
        Retrieves the current result.
        """
        return Response({'result': CalculatorAPIView.result}, status=status.HTTP_200_OK)

    def post(self, request):
        """
        Performs a calculation based on the provided data.
        """
        operation = request.data.get('operation')
        num1 = request.data.get('num1')
        num2 = request.data.get('num2')

        if not all([operation, num1, num2]):
            return Response({'error': 'Missing required fields'}, status=status.HTTP_400_BAD_REQUEST)

        try:
            num1 = float(num1)
            num2 = float(num2)
        except ValueError:
            return Response({'error': 'Invalid number format'}, status=status.HTTP_400_BAD_REQUEST)

        try:
            if operation == 'add':
                result = num1 + num2
                op = '+'
            elif operation == 'subtract':
                result = num1 - num2
                op = '-'
            elif operation == 'multiply':
                result = num1 * num2
                op = '*'
            elif operation == 'divide':
                if num2 == 0:
                    return Response({'error': 'Cannot divide by zero'}, status=status.HTTP_400_BAD_REQUEST)
                result = num1 / num2
                op = '/'
            elif operation == 'clear':
                CalculatorAPIView.result = 0.0
                return Response({'result': CalculatorAPIView.result}, status=status.HTTP_200_OK)
            else:
                return Response({'error': 'Invalid operation'}, status=status.HTTP_400_BAD_REQUEST)

            CalculatorAPIView.result = result  # Update the class variable

            calculation_data = {
                'num1': num1,
                'num2': num2,
                'operation': op,
                'result': result
            }
            serializer = CalculationSerializer(data=calculation_data)
            if serializer.is_valid():
                serializer.save()
            else:
                print(serializer.errors)  # Log serializer errors

            return Response({'result': result}, status=status.HTTP_200_OK)

        except Exception as e:
            return Response({'error': str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)