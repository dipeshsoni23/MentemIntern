from fastapi import HTTPException
from auth.auth_bearer import get_current_user

#only admin allowed
def admin(current_user:dict):
    if current_user["role"] != "Admin":
        raise HTTPException(status_code=403,detail="Only For Admin")
    return current_user

#Admin and manager allowed
def manager_or_admin(current_user: dict):
    if current_user["role"] not in ["Admin", "Manager"]:
        raise HTTPException(
            status_code=403,
            detail="Only for  Admin and Manager ")
    return current_user
    
    
#al allowed (login is compulsary)
def all_roles(current_user:dict):
    return current_user

