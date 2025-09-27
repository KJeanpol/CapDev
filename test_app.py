import unittest
from unittest.mock import patch, Mock
from app import process_csv_from_url

class TestProcessCSV(unittest.TestCase):

    @patch("requests.get")
    def test_process_csv_success(self, mock_get):
        # Simular respuesta de requests
        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.text = "value\n1\n2\n3\n"
        mock_get.return_value = mock_response

        result = process_csv_from_url("http://fake-url.com")
        self.assertEqual(result["average"], 2.0)
        self.assertEqual(result["count"], 3)

    @patch("requests.get")
    def test_process_csv_no_numbers(self, mock_get):
        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.text = "value\nabc\nxyz\n"
        mock_get.return_value = mock_response

        with self.assertRaises(ValueError):
            process_csv_from_url("http://fake-url.com")

if __name__ == "__main__":
    unittest.main()
