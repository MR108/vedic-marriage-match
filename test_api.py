import unittest
import json
from app import create_app

class APITestCase(unittest.TestCase):
    def setUp(self):
        self.app = create_app()
        self.client = self.app.test_client()
        self.app.testing = True

    def test_calculate_chart_success(self):
        payload = {
            "dob": "2023-01-01",
            "tob": "12:00",
            "lat": 12.9716,
            "lon": 77.5946,
            "tz": 5.5
        }
        response = self.client.post('/api/calculate-chart', 
                                    data=json.dumps(payload),
                                    content_type='application/json')
        
        self.assertEqual(response.status_code, 200)
        data = json.loads(response.data)
        self.assertEqual(data['status'], 'success')
        self.assertIn('Sun', data['data'])
        self.assertIn('Ascendant', data['data'])

    def test_calculate_chart_invalid_input(self):
        payload = {
            "dob": "invalid-date",
            "tob": "12:00",
            "lat": 12.9716,
            "lon": 77.5946,
            "tz": 5.5
        }
        response = self.client.post('/api/calculate-chart', 
                                    data=json.dumps(payload),
                                    content_type='application/json')
        self.assertEqual(response.status_code, 400)

    def test_calculate_chart_missing_field(self):
        payload = {
            "dob": "2023-01-01",
            # Missing tob
            "lat": 12.9716,
            "lon": 77.5946,
            "tz": 5.5
        }
        response = self.client.post('/api/calculate-chart', 
                                    data=json.dumps(payload),
                                    content_type='application/json')
        self.assertEqual(response.status_code, 400)

if __name__ == '__main__':
    unittest.main()
