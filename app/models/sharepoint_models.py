from sqlalchemy import Column, String, Text, DateTime, Boolean, ForeignKey, Integer
from sqlalchemy.sql import func
from ..database import Base

class SharePointSite(Base):
    __tablename__ = "sharepoint_sites"
    
    id = Column(String, primary_key=True)
    site_id = Column(String, unique=True)  # SharePoint site ID
    site_url = Column(String, nullable=False)
    site_name = Column(String, nullable=False)
    project_client = Column(String, nullable=False, index=True)  # Key for routing
    is_active = Column(Boolean, default=True)
    requires_approval = Column(Boolean, default=False)
    approved_by = Column(String, ForeignKey("users.id"))
    created_at = Column(DateTime(timezone=True))
    
class SharePointLibrary(Base):
    __tablename__ = "sharepoint_libraries"
    
    id = Column(String, primary_key=True)
    site_id = Column(String, ForeignKey("sharepoint_sites.id"))
    library_id = Column(String)  # SharePoint library ID
    library_name = Column(String)
    document_type = Column(String, index=True)  # invoice, contract, buildingplan
    
class SharePointRoutingRule(Base):
    __tablename__ = "sharepoint_routing_rules"
    
    id = Column(String, primary_key=True)
    project_client = Column(String, nullable=False)
    document_type = Column(String, nullable=False)
    target_site_id = Column(String, ForeignKey("sharepoint_sites.id"))
    target_library_id = Column(String, ForeignKey("sharepoint_libraries.id"))
    priority = Column(Integer, default=0)
    is_active = Column(Boolean, default=True)
    
class SharePointSyncLog(Base):
    __tablename__ = "sharepoint_sync_logs"
    
    id = Column(String, primary_key=True)
    document_id = Column(String, ForeignKey("documents.id"))
    sharepoint_site_id = Column(String)
    sharepoint_item_id = Column(String)
    sync_status = Column(String)  # pending, success, failed, review
    error_message = Column(Text)
    retry_count = Column(Integer, default=0)
    notified_to = Column(String)  # clearing position user
    synced_at = Column(DateTime(timezone=True))

class ClearingPosition(Base):
    __tablename__ = "clearing_positions"
    
    id = Column(String, primary_key=True)
    user_id = Column(String, ForeignKey("users.id"))
    notification_email = Column(String)
    is_active = Column(Boolean, default=True)
    notification_types = Column(Text)  # JSON: ["sync_error", "approval_required"]
