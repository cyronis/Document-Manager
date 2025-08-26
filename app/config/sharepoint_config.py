import os

SHAREPOINT_CONFIG = {
    "auth": {
        "tenant_id": os.getenv("SHAREPOINT_TENANT_ID"),
        "client_id": os.getenv("SHAREPOINT_CLIENT_ID"),
        "client_secret": os.getenv("SHAREPOINT_CLIENT_SECRET"),
        "scope": "https://graph.microsoft.com/.default"
    },
    "domain": os.getenv("SHAREPOINT_DOMAIN", "yourcompany.sharepoint.com"),
    "sync": {
        "mode": "copy",  # copy | move | link
        "retry_attempts": 3,
        "retry_delay": 60,  # seconds
        "batch_size": 10
    },
    "notifications": {
        "enabled": True,
        "clearing_position_role": "sharepoint_admin",
        "notification_channels": ["email", "in_app"]
    },
    "routing": {
        "default_library": "Documents",
        "create_library_if_missing": True,
        "require_site_approval": True
    }
}
