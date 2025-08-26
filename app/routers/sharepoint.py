from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from .. import database
from ..schemas import sharepoint_schemas
from ..services.sharepoint import site_crawler, routing_engine

router = APIRouter(
    prefix="/sharepoint",
    tags=["sharepoint"],
    responses={404: {"description": "Not found"}},
)

from ..models import sharepoint_models

@router.get("/sites", response_model=list[sharepoint_schemas.SharePointSite])
def get_sites(db: Session = Depends(database.get_db)):
    sites = db.query(sharepoint_models.SharePointSite).all()
    return sites

@router.post("/sites/crawl", status_code=202)
def crawl_sites(db: Session = Depends(database.get_db)):
    crawler = site_crawler.SiteCrawler(db)
    crawler.crawl_and_store_sites()
    return {"message": "Site crawl initiated"}

@router.get("/routing-rules", response_model=list[sharepoint_schemas.SharePointRoutingRule])
def get_routing_rules(db: Session = Depends(database.get_db)):
    rules = db.query(sharepoint_models.SharePointRoutingRule).all()
    return rules

@router.post("/routing-rules", response_model=sharepoint_schemas.SharePointRoutingRule)
def create_routing_rule(
    rule: sharepoint_schemas.SharePointRoutingRuleCreate, db: Session = Depends(database.get_db)
):
    db_rule = sharepoint_models.SharePointRoutingRule(**rule.dict())
    db.add(db_rule)
    db.commit()
    db.refresh(db_rule)
    return db_rule
