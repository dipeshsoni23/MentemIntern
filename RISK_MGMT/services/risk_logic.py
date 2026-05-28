from sqlalchemy.orm import Session
from model.risk_table import Risk
from schemas.risk_validation import RiskCreate,RiskUpdate
from fastapi import HTTPException
from model.user_table import User
from model.activity_table import ActivityLog

#create new risk
def create_risk(db:Session, data:RiskCreate):
    new_risk=Risk(
        title       = data.title,
        description = data.description,
        priority    = data.priority,
        status      = data.status,
        category    = data.category,
        assigned_to = data.assigned_to,
        created_by  = data.created_by,
        due_date    = data.due_date
    )
    db.add(new_risk)
    db.commit()
    db.refresh(new_risk)
    
    
    # Log the activity

    log = ActivityLog(
        risk_id = new_risk.id,
        user_id = new_risk.id,
        action  = f"Risk created: {new_risk.title}"
    )
    db.add(log)
    db.commit()

    return new_risk
   


def get_all_risks(db:Session):
    
    risks=db.query(Risk).all()
    return risks

def get_risk_by_id(db: Session, risk_id: int):
    risk = db.query(Risk).filter(Risk.id==risk_id).first()
    
    if not risk:
        raise HTTPException(status_code=404,detail="risk does not exist")
    
    return risk

def update_risk(db: Session, risk_id: int, data: RiskUpdate):
    
    risk = get_risk_by_id(db, risk_id)
    
    
    if data.title is not None:
        risk.title = data.title

    if data.description is not None:
        risk.description = data.description

    if data.priority is not None:
        risk.priority = data.priority

    if data.status is not None:
        risk.status = data.status

    if data.category is not None:
        risk.category = data.category

    if data.assigned_to is not None:
        risk.assigned_to = data.assigned_to

    if data.due_date is not None:
        risk.due_date = data.due_date

    
    db.commit()
    db.refresh(risk)
    
    return risk

def delete_risk(db: Session, risk_id: int):
    risk = get_risk_by_id(db, risk_id)
    db.delete(risk)
    db.commit()
    
    return {"message":f"Risk {risk_id} deleted"}

#for allowing status transition

Valid_Transistions= {
    "Open":["Assigned"],
    "Assigned":["In Progress"],
    "In Progress" : ["Resolved"],
    "Resolved"    : ["Closed"],
    "Closed"      : []
}

# These roles are allowed for each transition
Transition_Roles = {
    "Open-Assigned"        : ["Manager", "Admin"],
    "Assigned-In Progress" : ["Employee", "Manager", "Admin"],
    "In Progress-Resolved" : ["Employee", "Manager", "Admin"],
    "Resolved-Closed"      : ["Admin"]
}

def update_risk_status(db:Session, risk_id: int, new_status: str, current_user: dict):
    
    #find the risk by ID
    risk=get_risk_by_id(db, risk_id)
    
    #check if new status is a valid status word
    all_status= ["Open","Assigned","In Progress","Resolved","Closed"]
    
    
    if new_status not in all_status:
        raise HTTPException(status_code=400,detail=f"Invalid status:'{new_status}'. "f"Valid satutuses are:{all_status} ")
    
    #get current status of the risk
    current_status= risk.status
    
    #check if transition is allowed
    
    allowed_next=Valid_Transistions.get(current_status,[])
    
    
    if new_status not in allowed_next:
        raise HTTPException(status_code=400,detail=f"Cannot move from '{current_status}' to '{new_status}' "f" Allowed next status : {allowed_next}")
    
    #check if user role is allowed for this transition 

    transition_key=f"{current_status}-{new_status} "
    allowed_roles=Transition_Roles.get(transition_key,[])

    if current_user["role"] not in allowed_roles:
        raise HTTPException(status_code=403,detail=f"your role '{current_user['role']}' cannot make"f"this transition. Allowed roles:{allowed_roles}")

    #all checks passed- update the status
    risk.status= new_status
    db.commit()
    db.refresh(risk)

    
     # Log the activity automatically
    log = ActivityLog(
        risk_id = risk_id,
        user_id = current_user["id"],
        action  = f"Status changed: {current_status} → {new_status}"
    )
    db.add(log)
    db.commit()


    return risk    


def assign_risk(db: Session, risk_id: int,
                user_id: int, current_user: dict):

    #  Check if role is Manager or Admin
    if current_user["role"] not in ["Manager", "Admin"]:
        raise HTTPException(
            status_code=403,
            detail="Only Manager or Admin can assign risks"
        )

    # Find the risk
    risk = get_risk_by_id(db, risk_id)

    # Check if user exists
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(
            status_code=404,
            detail=f"User with ID {user_id} does not exist"
        )

    #  Assign the risk to user
    risk.assigned_to = user_id

    #Change status to Assigned automatically
    risk.status = "Assigned"

    db.commit()
    db.refresh(risk)
    
     # Log the activity automatically
    log = ActivityLog(
        risk_id = risk_id,
        user_id = current_user["id"],
        action  = f"Risk assigned to {user.name} by {current_user['role']}"
    )
    db.add(log)
    db.commit()
    
    return risk


def get_my_risks(db: Session, current_user: dict):

    # Get logged in user ID from token
    user_id = current_user["id"]

    # Return only risks assigned to this user
    risks = db.query(Risk).filter(Risk.assigned_to == user_id).all()
    return risks


def get_filtered_risks(db: Session, status: str = None,
                       priority: str = None, assigned_to: int = None):

    # Start with all risks
    query = db.query(Risk)

    # Apply filters only if they are provided
    if status is not None:
        query = query.filter(Risk.status == status)

    if priority is not None:
        query = query.filter(Risk.priority == priority)

    if assigned_to is not None:
        query = query.filter(Risk.assigned_to == assigned_to)

    return query.all()


def search_risks(db: Session, title: str = None, status: str = None,
                 priority: str = None, assigned_to: int = None,
                 skip: int = 0, limit: int = 10):

    query = db.query(Risk)

    # Filter by title search
    if title is not None:
        query = query.filter(Risk.title.ilike(f"%{title}%"))

    # Filter by status
    if status is not None:
        query = query.filter(Risk.status == status)

    # Filter by priority
    if priority is not None:
        query = query.filter(Risk.priority == priority)

    # Filter by assigned user
    if assigned_to is not None:
        query = query.filter(Risk.assigned_to == assigned_to)

    # Apply pagination
    return query.offset(skip).limit(limit).all()