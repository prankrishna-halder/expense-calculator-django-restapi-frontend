from django.test import TestCase

# Create your tests here.
# Write tests for the Expense model and ExpenseViewSet here.
from .models import Expense
from rest_framework.test import APITestCase
from rest_framework import status
from django.urls import reverse 
class ExpenseModelTest(TestCase):
    def setUp(self):
        self.expense = Expense.objects.create(
            name="Test Expense",
            amount=100.00,
            category="Test Category"
        )

    def test_expense_creation(self):
        self.assertEqual(self.expense.name, "Test Expense")
        self.assertEqual(self.expense.amount, 100.00)
        self.assertEqual(self.expense.category, "Test Category")

class ExpenseViewSetTest(APITestCase):
    def setUp(self):
        self.expense = Expense.objects.create(
            name="Test Expense",
            amount=100.00,
            category="Test Category"
        )

    def test_expense_list(self):
        response = self.client.get(reverse('expense-list'))
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)

    def test_expense_create(self):
        response = self.client.post(reverse('expense-list'), data={
            'name': 'New Expense',
            'amount': 50.00,
            'category': 'New Category'
        })
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)

    def test_expense_detail(self):
        response = self.client.get(reverse('expense-detail', args=[self.expense.id]))
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_expense_update(self):
        response = self.client.put(reverse('expense-detail', args=[self.expense.id]), data={
            'name': 'Updated Expense',
            'amount': 150.00,
            'category': 'Updated Category'
        })
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_expense_delete(self):
        response = self.client.delete(reverse('expense-detail', args=[self.expense.id]))
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertEqual(Expense.objects.count(), 0)    
        