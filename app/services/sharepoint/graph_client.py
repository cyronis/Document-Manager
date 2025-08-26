import msal
import requests
from ...config.sharepoint_config import SHAREPOINT_CONFIG

class GraphClient:
    def __init__(self):
        self.tenant_id = SHAREPOINT_CONFIG["auth"]["tenant_id"]
        self.client_id = SHAREPOINT_CONFIG["auth"]["client_id"]
        self.client_secret = SHAREPOINT_CONFIG["auth"]["client_secret"]
        self.scope = SHAREPOINT_CONFIG["auth"]["scope"]
        self.authority = f"https://login.microsoftonline.com/{self.tenant_id}"
        self.client_app = msal.ConfidentialClientApplication(
            self.client_id, authority=self.authority, client_credential=self.client_secret
        )
        self.token = None

    def get_app_only_token(self):
        """Get application-only access token"""
        if not self.token:
            token_result = self.client_app.acquire_token_for_client(scopes=[self.scope])
            if "access_token" in token_result:
                self.token = token_result["access_token"]
            else:
                raise Exception("Could not acquire access token")
        return self.token
        
    def get_sites(self):
        """Discover all SharePoint sites"""
        token = self.get_app_only_token()
        headers = {"Authorization": f"Bearer {token}"}
        response = requests.get(
            "https://graph.microsoft.com/v1.0/sites?search=*", headers=headers
        )
        response.raise_for_status()
        return response.json().get("value", [])
        
    def create_document_library(self, site_id, library_name):
        """Create new document library with approval"""
        pass
        
    def upload_document(self, site_id, library_id, file_name, file_content, metadata):
        """Upload document with metadata"""
        token = self.get_app_only_token()
        headers = {
            "Authorization": f"Bearer {token}",
            "Content-Type": "application/octet-stream",
        }
        upload_url = f"https://graph.microsoft.com/v1.0/sites/{site_id}/drives/{library_id}/root:/{file_name}:/content"
        response = requests.put(upload_url, headers=headers, data=file_content)
        response.raise_for_status()
        return response.json()
