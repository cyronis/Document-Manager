from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime

class SharePointSiteBase(BaseModel):
    site_id: str
    site_url: str
    site_name: str
    project_client: str

class SharePointSiteCreate(SharePointSiteBase):
    pass

class SharePointSite(SharePointSiteBase):
    id: str
    is_active: bool
    requires_approval: bool
    approved_by: Optional[str]
    created_at: datetime

    class Config:
        orm_mode = True

class SharePointLibraryBase(BaseModel):
    site_id: str
    library_id: str
    library_name: str
    document_type: str

class SharePointLibraryCreate(SharePointLibraryBase):
    pass

class SharePointLibrary(SharePointLibraryBase):
    id: str

    class Config:
        orm_mode = True

class SharePointRoutingRuleBase(BaseModel):
    project_client: str
    document_type: str
    target_site_id: str
    target_library_id: str
    priority: int
    is_active: bool

class SharePointRoutingRuleCreate(SharePointRoutingRuleBase):
    pass

class SharePointRoutingRule(SharePointRoutingRuleBase):
    id: str

    class Config:
        orm_mode = True
