import unittest
from unittest.mock import MagicMock
from sqlalchemy.orm import Session
from app.services.sharepoint.routing_engine import RoutingEngine
from app.models import Document, Correspondent, DocType, SharePointRoutingRule

class TestRoutingEngine(unittest.TestCase):
    def test_determine_route(self):
        # Create a mock database session
        db = MagicMock(spec=Session)

        # Create mock data
        document = Document(
            correspondent=Correspondent(name="Test Client"),
            doctype=DocType(name="Invoice"),
        )
        routing_rule = SharePointRoutingRule(
            project_client="Test Client",
            document_type="Invoice",
            target_site_id="site_id",
            target_library_id="library_id",
        )

        # Configure the mock session to return the mock data
        db.query.return_value.filter_by.return_value.first.return_value = routing_rule

        # Create an instance of the RoutingEngine
        routing_engine = RoutingEngine(db)

        # Call the method to be tested
        result = routing_engine.determine_route(document)

        # Assert that the result is correct
        self.assertEqual(result, routing_rule)

if __name__ == "__main__":
    unittest.main()
