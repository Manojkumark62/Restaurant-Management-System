from fastapi import Depends, HTTPException, status

from dependencies.auth import get_current_user


def role_required(*roles):

    def checker(current_user=Depends(get_current_user)):

        if current_user.role.role_name not in roles:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Permission denied"
            )

        return current_user

    return checker