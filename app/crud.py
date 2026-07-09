from sqlalchemy.orm import Session
from app import models, schemas
from typing import Optional, List


def create_user(db: Session, user: schemas.UserCreate):
    db_user = models.User(
        email=user.email,
        username=user.username,
        full_name=user.full_name,
        bio=user.bio
    )
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user


def get_users(db: Session, skip: int = 0, limit: int = 100, is_active: Optional[bool] = None):
    query = db.query(models.User)
    if is_active is not None:
        query = query.filter(models.User.is_active == is_active)
    return query.offset(skip).limit(limit).all()


def get_user_by_id(db: Session, user_id: int):
    return db.query(models.User).filter(models.User.id == user_id).first()


def get_user_by_email(db: Session, email: str):
    return db.query(models.User).filter(models.User.email == email).first()


def get_user_by_username(db: Session, username: str):
    return db.query(models.User).filter(models.User.username == username).first()


def update_user(db: Session, user_id: int, user_update: schemas.UserUpdate):
    db_user = get_user_by_id(db, user_id)
    if not db_user:
        return None
    update_data = user_update.dict(exclude_unset=True)
    for field, value in update_data.items():
        setattr(db_user, field, value)
    db.commit()
    db.refresh(db_user)
    return db_user


def delete_user(db: Session, user_id: int, soft_delete: bool = True):
    db_user = get_user_by_id(db, user_id)
    if not db_user:
        return None
    if soft_delete:
        setattr(db_user, "is_active", False)
        db.commit()
        db.refresh(db_user)
        return db_user
    else:
        db.delete(db_user)
        db.commit()
        return db_user


def delete_user_permanently(db: Session, user_id: int):
    db_user = get_user_by_id(db, user_id)
    if not db_user:
        return None
    db.delete(db_user)
    db.commit()
    return db_user


def count_users(db: Session, is_active: Optional[bool] = None):
    query = db.query(models.User)
    if is_active is not None:
        query = query.filter(models.User.is_active == is_active)
    return query.count()


def search_users(db: Session, search_term: str, skip: int = 0, limit: int = 100):
    return db.query(models.User).filter(
        (models.User.username.ilike(f"%{search_term}%")) |
        (models.User.email.ilike(f"%{search_term}%")) |
        (models.User.full_name.ilike(f"%{search_term}%"))
    ).offset(skip).limit(limit).all()


def get_recent_users(db: Session, limit: int = 10):
    return db.query(models.User).order_by(
        models.User.created_at.desc()
    ).limit(limit).all()


def create_users_bulk(db: Session, users: List[schemas.UserCreate]):
    db_users = []
    for user in users:
        db_user = models.User(
            email=user.email,
            username=user.username,
            full_name=user.full_name,
            bio=user.bio
        )
        db_users.append(db_user)
    db.add_all(db_users)
    db.commit()
    for db_user in db_users:
        db.refresh(db_user)
    return db_users
