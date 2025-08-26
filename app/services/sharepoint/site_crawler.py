from sqlalchemy.orm import Session
from .graph_client import GraphClient
from ...models import sharepoint_models

class SiteCrawler:
    def __init__(self, db: Session):
        self.db = db
        self.graph_client = GraphClient()

    def crawl_and_store_sites(self):
        """
        Crawl SharePoint sites using the Graph API and store them in the database.
        """
        try:
            sites = self.graph_client.get_sites()
            if sites:
                for site_data in sites:
                    self._update_or_create_site(site_data)
        except Exception as e:
            # Log the error
            print(f"Error crawling sites: {e}")

    def _update_or_create_site(self, site_data: dict):
        """
        Update an existing site or create a new one in the database.
        """
        site = self.db.query(sharepoint_models.SharePointSite).filter_by(site_id=site_data["id"]).first()
        if not site:
            new_site = sharepoint_models.SharePointSite(
                site_id=site_data["id"],
                site_url=site_data["webUrl"],
                site_name=site_data["displayName"],
                project_client="default",  # Placeholder
            )
            self.db.add(new_site)
            self.db.commit()
