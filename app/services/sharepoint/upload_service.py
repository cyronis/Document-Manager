from sqlalchemy.orm import Session
from .graph_client import GraphClient
from ...models import Document

class UploadService:
    def __init__(self, db: Session):
        self.db = db
        self.graph_client = GraphClient()

    def upload_document_to_sharepoint(self, document: Document, site_id: str, library_id: str):
        """
        Uploads a document to the specified SharePoint site and library.
        """
        with open(document.file_path, "rb") as f:
            file_content = f.read()

        try:
            upload_result = self.graph_client.upload_document(
                site_id, library_id, document.filename, file_content, {}
            )
            return upload_result
        except Exception as e:
            # Log the error
            print(f"Error uploading document: {e}")
            return None
