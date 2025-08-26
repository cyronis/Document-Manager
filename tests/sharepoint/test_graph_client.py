import unittest
from unittest.mock import patch, MagicMock
from app.services.sharepoint.graph_client import GraphClient

class TestGraphClient(unittest.TestCase):
    @patch("msal.ConfidentialClientApplication")
    def test_get_app_only_token(self, mock_msal_client):
        # Mock the MSAL client and its methods
        mock_app = MagicMock()
        mock_msal_client.return_value = mock_app
        mock_app.acquire_token_for_client.return_value = {"access_token": "test_token"}

        # Create an instance of the GraphClient
        graph_client = GraphClient()

        # Call the method to be tested
        token = graph_client.get_app_only_token()

        # Assert that the token is correct
        self.assertEqual(token, "test_token")

    @patch("requests.get")
    @patch("app.services.sharepoint.graph_client.GraphClient.get_app_only_token")
    def test_get_sites(self, mock_get_token, mock_requests_get):
        # Mock the get_app_only_token method
        mock_get_token.return_value = "test_token"

        # Mock the requests.get method
        mock_response = MagicMock()
        mock_response.json.return_value = {"value": [{"id": "1", "name": "Test Site"}]}
        mock_requests_get.return_value = mock_response

        # Create an instance of the GraphClient
        graph_client = GraphClient()

        # Call the method to be tested
        sites = graph_client.get_sites()

        # Assert that the sites are correct
        self.assertEqual(len(sites), 1)
        self.assertEqual(sites[0]["id"], "1")
        self.assertEqual(sites[0]["name"], "Test Site")

if __name__ == "__main__":
    unittest.main()
