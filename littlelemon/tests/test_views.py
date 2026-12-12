from django.test import TestCase
from rest_framework.test import APIClient

from restaurant.models import Menu
from restaurant.serializers import MenuSerializer


class MenuViewTest(TestCase):
    def setUp(self):
        Menu.objects.create(title="IceCream", price=80, inventory=100)
        Menu.objects.create(title="Pasta", price=120, inventory=50)
        self.client = APIClient()

    def test_getall(self):
        response = self.client.get("/restaurant/menu/items/")
        expected_data = MenuSerializer(Menu.objects.all(), many=True).data

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data, expected_data)
