from fastapi import HTTPException, status


def registered_user_check(role_id):
    if role_id!= 1:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Unauthorized access: Access permitted only for registered users"
            )

def admin_user_check(role_id):
    if role_id!= 2:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Unauthorized access: Access permitted only for admins"
            )