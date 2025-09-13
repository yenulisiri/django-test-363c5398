from django.test import TestCase
from rest_framework.test import APITestCase, APIClient
from rest_framework import status
from django.urls import reverse
from django.contrib.auth.models import User
from testapp.models import Calculation


class ViewTests(APITestCase):
    def setUp(self):
        self.client = APIClient()
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )

    def test_get_endpoint(self):
        url = reverse('calculate')
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn('result', response.data)

    def test_post_endpoint_add_positive(self):
        url = reverse('calculate')
        data = {'operation': 'add', 'num1': 3.14, 'num2': 2.71}
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['result'], 5.85)
        self.assertEqual(Calculation.objects.count(), 1)
        calculation = Calculation.objects.first()
        self.assertEqual(calculation.num1, 3.14)
        self.assertEqual(calculation.num2, 2.71)
        self.assertEqual(calculation.operation, '+')
        self.assertEqual(calculation.result, 5.85)

    def test_post_endpoint_add_positive_negative(self):
        url = reverse('calculate')
        data = {'operation': 'add', 'num1': 5.0, 'num2': -2.5}
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['result'], 2.5)
        self.assertEqual(Calculation.objects.count(), 1)
        calculation = Calculation.objects.first()
        self.assertEqual(calculation.num1, 5.0)
        self.assertEqual(calculation.num2, -2.5)
        self.assertEqual(calculation.operation, '+')
        self.assertEqual(calculation.result, 2.5)

    def test_post_endpoint_invalid_input(self):
        url = reverse('calculate')
        data = {'operation': 'add', 'num1': 'abc', 'num2': 2.0}
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('error', response.data)
        self.assertEqual(Calculation.objects.count(), 0)

    def test_post_endpoint_subtract_positive(self):
        url = reverse('calculate')
        data = {'operation': 'subtract', 'num1': 10.5, 'num2': 5.25}
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['result'], 5.25)
        self.assertEqual(Calculation.objects.count(), 1)
        calculation = Calculation.objects.first()
        self.assertEqual(calculation.num1, 10.5)
        self.assertEqual(calculation.num2, 5.25)
        self.assertEqual(calculation.operation, '-')
        self.assertEqual(calculation.result, 5.25)

    def test_post_endpoint_subtract_negative(self):
        url = reverse('calculate')
        data = {'operation': 'subtract', 'num1': 5.0, 'num2': 12.5}
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['result'], -7.5)
        self.assertEqual(Calculation.objects.count(), 1)
        calculation = Calculation.objects.first()
        self.assertEqual(calculation.num1, 5.0)
        self.assertEqual(calculation.num2, 12.5)
        self.assertEqual(calculation.operation, '-')
        self.assertEqual(calculation.result, -7.5)

    def test_post_endpoint_subtract_invalid_input(self):
        url = reverse('calculate')
        data = {'operation': 'subtract', 'num1': 'abc', 'num2': 5.0}
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('error', response.data)
        self.assertEqual(Calculation.objects.count(), 0)

    def test_post_endpoint_subtract_missing_input(self):
        url = reverse('calculate')
        data = {'operation': 'subtract', 'num1': 10.0}
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('error', response.data)
        self.assertEqual(Calculation.objects.count(), 0)

    def test_post_endpoint_multiply_positive(self):
        url = reverse('calculate')
        data = {'operation': 'multiply', 'num1': 2.5, 'num2': 4.0}
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['result'], 10.0)
        self.assertEqual(Calculation.objects.count(), 1)
        calculation = Calculation.objects.first()
        self.assertEqual(calculation.num1, 2.5)
        self.assertEqual(calculation.num2, 4.0)
        self.assertEqual(calculation.operation, '*')
        self.assertEqual(calculation.result, 10.0)

    def test_post_endpoint_multiply_negative(self):
        url = reverse('calculate')
        data = {'operation': 'multiply', 'num1': -3.0, 'num2': 5.0}
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['result'], -15.0)
        self.assertEqual(Calculation.objects.count(), 1)
        calculation = Calculation.objects.first()
        self.assertEqual(calculation.num1, -3.0)
        self.assertEqual(calculation.num2, 5.0)
        self.assertEqual(calculation.operation, '*')
        self.assertEqual(calculation.result, -15.0)

    def test_post_endpoint_multiply_invalid_input(self):
        url = reverse('calculate')
        data = {'operation': 'multiply', 'num1': 'abc', 'num2': 5.0}
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('error', response.data)
        self.assertEqual(Calculation.objects.count(), 0)

    def test_post_endpoint_multiply_missing_input(self):
        url = reverse('calculate')
        data = {'operation': 'multiply', 'num1': 2.0}
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('error', response.data)
        self.assertEqual(Calculation.objects.count(), 0)

    def test_post_endpoint_divide_positive(self):
        url = reverse('calculate')
        data = {'operation': 'divide', 'num1': 10.0, 'num2': 2.0}
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['result'], 5.0)
        self.assertEqual(Calculation.objects.count(), 1)
        calculation = Calculation.objects.first()
        self.assertEqual(calculation.num1, 10.0)
        self.assertEqual(calculation.num2, 2.0)
        self.assertEqual(calculation.operation, '/')
        self.assertEqual(calculation.result, 5.0)

    def test_post_endpoint_divide_negative(self):
        url = reverse('calculate')
        data = {'operation': 'divide', 'num1': -10.0, 'num2': -2.0}
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['result'], 5.0)
        self.assertEqual(Calculation.objects.count(), 1)
        calculation = Calculation.objects.first()
        self.assertEqual(calculation.num1, -10.0)
        self.assertEqual(calculation.num2, -2.0)
        self.assertEqual(calculation.operation, '/')
        self.assertEqual(calculation.result, 5.0)

    def test_post_endpoint_divide_by_zero(self):
        url = reverse('calculate')
        data = {'operation': 'divide', 'num1': 10.0, 'num2': 0.0}
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('error', response.data)
        self.assertEqual(Calculation.objects.count(), 0)

    def test_post_endpoint_divide_invalid_input(self):
        url = reverse('calculate')
        data = {'operation': 'divide', 'num1': 'abc', 'num2': 2.0}
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('error', response.data)
        self.assertEqual(Calculation.objects.count(), 0)

    def test_post_endpoint_clear(self):
        url = reverse('calculate')
        data = {'operation': 'add', 'num1': 5.0, 'num2': 5.0}
        self.client.post(url, data, format='json')

        data = {'operation': 'clear'}
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['result'], 0.0)

        response = self.client.get(url)
        self.assertEqual(response.data['result'], 0.0)

    def test_post_endpoint_unsupported_operation(self):
        url = reverse('calculate')
        data = {'operation': 'exponentiation', 'num1': 5.0, 'num2': 5.0}
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('error', response.data)

    def test_post_endpoint_large_numbers(self):
        url = reverse('calculate')
        data = {'operation': 'add', 'num1': 1e308, 'num2': 1e308}
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)  # Or 400, depending on how you want to handle overflow

    def test_post_endpoint_float_precision(self):
        url = reverse('calculate')
        data = {'operation': 'add', 'num1': 0.123456789, 'num2': 0.987654321}
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)