from sqlalchemy.orm import Session
from model.risk_table import Risk


def get_dashboard(db: Session):

    # Total risks count
    total = db.query(Risk).count()

    # Count by status
    open_risks        = db.query(Risk).filter(Risk.status == "Open").count()
    assigned_risks    = db.query(Risk).filter(Risk.status == "Assigned").count()
    in_progress_risks = db.query(Risk).filter(Risk.status == "In Progress").count()
    resolved_risks    = db.query(Risk).filter(Risk.status == "Resolved").count()
    closed_risks      = db.query(Risk).filter(Risk.status == "Closed").count()

    # Count by priority
    low_risks      = db.query(Risk).filter(Risk.priority == "Low").count()
    medium_risks   = db.query(Risk).filter(Risk.priority == "Medium").count()
    high_risks     = db.query(Risk).filter(Risk.priority == "High").count()
    critical_risks = db.query(Risk).filter(Risk.priority == "Critical").count()

    return {
        "total_risks"     : total,
        "by_status": {
            "open"        : open_risks,
            "assigned"    : assigned_risks,
            "in_progress" : in_progress_risks,
            "resolved"    : resolved_risks,
            "closed"      : closed_risks
        },
        "by_priority": {
            "low"         : low_risks,
            "medium"      : medium_risks,
            "high"        : high_risks,
            "critical"    : critical_risks
        }
    }