from sqlalchemy.orm import Session
from ...models import Document, sharepoint_models
from .routing_engine import RoutingEngine
from .upload_service import UploadService

class SyncManager:
    def __init__(self, db: Session):
        self.db = db

    def queue_document_for_sync(self, document: Document):
        """
        Adds a document to the synchronization queue.
        """
        sync_log = sharepoint_models.SharePointSyncLog(
            document_id=document.id,
            sync_status="pending",
        )
        self.db.add(sync_log)
        self.db.commit()

    def process_sync_queue(self):
        """
        Processes the synchronization queue and uploads documents to SharePoint.
        """
        pending_syncs = self.db.query(sharepoint_models.SharePointSyncLog).filter_by(sync_status="pending").all()
        routing_engine = RoutingEngine(self.db)
        upload_service = UploadService(self.db)

        for sync_log in pending_syncs:
            document = self.db.query(Document).get(sync_log.document_id)
            routing_rule = routing_engine.determine_route(document)

            if routing_rule:
                upload_result = upload_service.upload_document_to_sharepoint(
                    document, routing_rule.target_site_id, routing_rule.target_library_id
                )
                if upload_result:
                    sync_log.sync_status = "success"
                    sync_log.sharepoint_item_id = upload_result["id"]
                else:
                    sync_log.sync_status = "failed"
            else:
                sync_log.sync_status = "no_rule"
            
            self.db.commit()
