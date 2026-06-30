from sqlalchemy.orm import Session
from models.role import Role

def seed_roles(db: Session):

    default_roles = ["Admin", "Manager", "Waiter", "Chef", "Customer"]

    for role_name in default_roles:

        existing = db.query(Role).filter(Role.role_name == role_name).first()

        if not existing:
            db.add(Role(role_name=role_name))

    db.commit()