from sqlalchemy.orm import Session
from ...models import sharepoint_models, Document

class RoutingEngine:
    def __init__(self, db: Session):
        self.db = db

    def determine_route(self, document: Document):
        """
        Determines the SharePoint site and library for a given document.
        """
        project_client = self._get_project_client(document)
        document_type = self._get_document_type(document)

        routing_rule = (
            self.db.query(sharepoint_models.SharePointRoutingRule)
            .filter_by(project_client=project_client, document_type=document_type)
            .first()
        )

        return routing_rule

    def _get_project_client(self, document: Document) -> str:
        """
        Extracts the project/client from the document's metadata.
        """
        if document.correspondent:
            return document.correspondent.name
        return "default"

    def _get_document_type(self, document: Document) -> str:
        """
        Extracts the document type from the document's metadata.
        """
        if document.doctype:
            return document.doctype.name
        return "default"
