import unittest
from unittest.mock import MagicMock, patch
from sqlalchemy.orm import Session
from app.services.sharepoint.sync_manager import SyncManager
from app.models import Document, SharePointSyncLog

class TestSyncManager(unittest.TestCase):
    def test_queue_document_for_sync(self):
        # Create a mock database session
        db = MagicMock(spec=Session)

        # Create a mock document
        document = Document(id="doc_id")

        # Create an instance of the SyncManager
        sync_manager = SyncManager(db)

        # Call the method to be tested
        sync_manager.queue_document_for_sync(document)

        # Assert that the sync log was added to the database
        db.add.assert_called_once()
        db.commit.assert_called_once()

    @patch("app.services.sharepoint.sync_manager.RoutingEngine")
    @patch("app.services.sharepoint.sync_manager.UploadService")
    def test_process_sync_queue(self, mock_upload_service, mock_routing_engine):
        # Create a mock database session
        db = MagicMock(spec=Session)

        # Create mock data
        sync_log = SharePointSyncLog(document_id="doc_id", sync_status="pending")
        document = Document(id="doc_id")
        routing_rule = MagicMock()

        # Configure the mock session to return the mock data
        db.query.return_value.filter_by.return_value.all.return_value = [sync_log]
        db.query.return_value.get.return_value = document

        # Configure the mock services
        mock_routing_engine.return_value.determine_route.return_value = routing_rule
        mock_upload_service.return_value.upload_document_to_sharepoint.return_value = {"id": "item_id"}

        # Create an instance of the SyncManager
        sync_manager = SyncManager(db)

        # Call the method to be tested
        sync_manager.process_sync_queue()

        # Assert that the sync log was updated correctly
        self.assertEqual(sync_log.sync_status, "success")
        self.assertEqual(sync_log.sharepoint_item_id, "item_id")
        db.commit.assert_called_once()

if __name__ == "__main__":
    unittest.main()
