from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException
import models, schemas
import boto3
import jwt
from datetime import datetime
import requests
import math
import random
import asyncio
from pathlib import Path


def convert_to_datetime(date_string):
    if date_string is None:
        return datetime.now()
    from fastapi import HTTPException

    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            date_part = date_string.split("T")[0]
            try:
                return datetime.strptime(date_part, "%Y-%m-%d")
            except ValueError:
                raise HTTPException(
                    status_code=422,
                    detail=f"Improper format in datetime: {date_string}",
                )
    else:
        try:
            return datetime.strptime(date_string, "%Y-%m-%d")
        except ValueError:
            raise HTTPException(
                status_code=422, detail=f"Improper format in datetime: {date_string}"
            )


async def get_user_groups(db: Session):

    query = db.query(models.UserGroups)

    user_groups_all = query.all()
    user_groups_all = (
        [new_data.to_dict() for new_data in user_groups_all]
        if user_groups_all
        else user_groups_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_groups_all": user_groups_all},
    }
    return res


async def get_expenses(db: Session):

    query = db.query(models.Expenses)

    expenses_all = query.all()
    expenses_all = (
        [new_data.to_dict() for new_data in expenses_all]
        if expenses_all
        else expenses_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"expenses_all": expenses_all},
    }
    return res


async def get_reminders_reminder_id(db: Session, reminder_id: int):

    query = db.query(models.Reminders)
    query = query.filter(and_(models.Reminders.reminder_id == reminder_id))

    reminders_one = query.first()

    reminders_one = (
        (
            reminders_one.to_dict()
            if hasattr(reminders_one, "to_dict")
            else vars(reminders_one)
        )
        if reminders_one
        else reminders_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"reminders_one": reminders_one},
    }
    return res


async def post_reminders(db: Session, raw_data: schemas.PostReminders):
    group_id: int = raw_data.group_id
    title: str = raw_data.title
    due_date: datetime.date = convert_to_datetime(raw_data.due_date)
    amount: str = raw_data.amount
    status: str = raw_data.status

    record_to_be_added = {
        "title": title,
        "amount": amount,
        "status": status,
        "due_date": due_date,
        "group_id": group_id,
    }
    new_reminders = models.Reminders(**record_to_be_added)
    db.add(new_reminders)
    db.commit()
    db.refresh(new_reminders)
    reminders_inserted_record = new_reminders.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"reminders_inserted_record": reminders_inserted_record},
    }
    return res


async def get_group_members(db: Session):

    query = db.query(models.GroupMembers)

    group_members_all = query.all()
    group_members_all = (
        [new_data.to_dict() for new_data in group_members_all]
        if group_members_all
        else group_members_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"group_members_all": group_members_all},
    }
    return res


async def delete_expenses_expense_id(db: Session, expense_id: int):

    query = db.query(models.Expenses)
    query = query.filter(and_(models.Expenses.expense_id == expense_id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        expenses_deleted = record_to_delete.to_dict()
    else:
        expenses_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"expenses_deleted": expenses_deleted},
    }
    return res


async def put_group_members_member_id(
    db: Session, raw_data: schemas.PutGroupMembersMemberId
):
    member_id: int = raw_data.member_id
    group_id: int = raw_data.group_id
    user_id: int = raw_data.user_id
    role: str = raw_data.role

    query = db.query(models.GroupMembers)
    query = query.filter(and_(models.GroupMembers.member_id == member_id))
    group_members_edited_record = query.first()

    if group_members_edited_record:
        for key, value in {
            "role": role,
            "user_id": user_id,
            "group_id": group_id,
            "member_id": member_id,
        }.items():
            setattr(group_members_edited_record, key, value)

        db.commit()

        db.refresh(group_members_edited_record)

        group_members_edited_record = (
            group_members_edited_record.to_dict()
            if hasattr(group_members_edited_record, "to_dict")
            else vars(group_members_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"group_members_edited_record": group_members_edited_record},
    }
    return res


async def delete_group_members_member_id(db: Session, member_id: int):

    query = db.query(models.GroupMembers)
    query = query.filter(and_(models.GroupMembers.member_id == member_id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        group_members_deleted = record_to_delete.to_dict()
    else:
        group_members_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"group_members_deleted": group_members_deleted},
    }
    return res


async def get_categories(db: Session):

    query = db.query(models.Categories)

    categories_all = query.all()
    categories_all = (
        [new_data.to_dict() for new_data in categories_all]
        if categories_all
        else categories_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"categories_all": categories_all},
    }
    return res


async def delete_user_groups_group_id(db: Session, group_id: int):

    query = db.query(models.UserGroups)
    query = query.filter(and_(models.UserGroups.group_id == group_id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        user_groups_deleted = record_to_delete.to_dict()
    else:
        user_groups_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_groups_deleted": user_groups_deleted},
    }
    return res


async def post_categories(db: Session, raw_data: schemas.PostCategories):
    category_name: str = raw_data.category_name

    record_to_be_added = {"category_name": category_name}
    new_categories = models.Categories(**record_to_be_added)
    db.add(new_categories)
    db.commit()
    db.refresh(new_categories)
    categories_inserted_record = new_categories.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"categories_inserted_record": categories_inserted_record},
    }
    return res


async def get_reminders(db: Session):

    query = db.query(models.Reminders)

    reminders_all = query.all()
    reminders_all = (
        [new_data.to_dict() for new_data in reminders_all]
        if reminders_all
        else reminders_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"reminders_all": reminders_all},
    }
    return res


async def delete_categories_category_id(db: Session, category_id: int):

    query = db.query(models.Categories)
    query = query.filter(and_(models.Categories.category_id == category_id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        categories_deleted = record_to_delete.to_dict()
    else:
        categories_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"categories_deleted": categories_deleted},
    }
    return res


async def post_users(db: Session, raw_data: schemas.PostUsers):
    name: str = raw_data.name
    email: str = raw_data.email
    password: str = raw_data.password
    created_at: datetime.datetime = raw_data.created_at

    record_to_be_added = {
        "name": name,
        "email": email,
        "password": password,
        "created_at": created_at,
    }
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    db.refresh(new_users)
    users_inserted_record = new_users.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_inserted_record": users_inserted_record},
    }
    return res


async def put_users_user_id(db: Session, raw_data: schemas.PutUsersUserId):
    user_id: int = raw_data.user_id
    name: str = raw_data.name
    email: str = raw_data.email
    password: str = raw_data.password
    created_at: datetime.datetime = raw_data.created_at

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.user_id == user_id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "name": name,
            "email": email,
            "user_id": user_id,
            "password": password,
            "created_at": created_at,
        }.items():
            setattr(users_edited_record, key, value)

        db.commit()

        db.refresh(users_edited_record)

        users_edited_record = (
            users_edited_record.to_dict()
            if hasattr(users_edited_record, "to_dict")
            else vars(users_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_edited_record": users_edited_record},
    }
    return res


async def post_notes(db: Session, raw_data: schemas.PostNotes):
    group_id: int = raw_data.group_id
    user_id: int = raw_data.user_id
    note_text: str = raw_data.note_text
    created_at: datetime.datetime = raw_data.created_at

    record_to_be_added = {
        "user_id": user_id,
        "group_id": group_id,
        "note_text": note_text,
        "created_at": created_at,
    }
    new_notes = models.Notes(**record_to_be_added)
    db.add(new_notes)
    db.commit()
    db.refresh(new_notes)
    notes_inserted_record = new_notes.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"notes_inserted_record": notes_inserted_record},
    }
    return res


async def get_categories_category_id(db: Session, category_id: int):

    query = db.query(models.Categories)
    query = query.filter(and_(models.Categories.category_id == category_id))

    categories_one = query.first()

    categories_one = (
        (
            categories_one.to_dict()
            if hasattr(categories_one, "to_dict")
            else vars(categories_one)
        )
        if categories_one
        else categories_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"categories_one": categories_one},
    }
    return res


async def get_notes(db: Session):

    query = db.query(models.Notes)

    notes_all = query.all()
    notes_all = (
        [new_data.to_dict() for new_data in notes_all] if notes_all else notes_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"notes_all": notes_all},
    }
    return res


async def get_group_members_member_id(db: Session, member_id: int):

    query = db.query(models.GroupMembers)
    query = query.filter(and_(models.GroupMembers.member_id == member_id))

    group_members_one = query.first()

    group_members_one = (
        (
            group_members_one.to_dict()
            if hasattr(group_members_one, "to_dict")
            else vars(group_members_one)
        )
        if group_members_one
        else group_members_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"group_members_one": group_members_one},
    }
    return res


async def put_user_groups_group_id(db: Session, raw_data: schemas.PutUserGroupsGroupId):
    group_id: int = raw_data.group_id
    group_name: str = raw_data.group_name
    created_by: int = raw_data.created_by
    created_at: datetime.datetime = raw_data.created_at

    query = db.query(models.UserGroups)
    query = query.filter(and_(models.UserGroups.group_id == group_id))
    user_groups_edited_record = query.first()

    if user_groups_edited_record:
        for key, value in {
            "group_id": group_id,
            "created_at": created_at,
            "created_by": created_by,
            "group_name": group_name,
        }.items():
            setattr(user_groups_edited_record, key, value)

        db.commit()

        db.refresh(user_groups_edited_record)

        user_groups_edited_record = (
            user_groups_edited_record.to_dict()
            if hasattr(user_groups_edited_record, "to_dict")
            else vars(user_groups_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_groups_edited_record": user_groups_edited_record},
    }
    return res


async def delete_notes_note_id(db: Session, note_id: int):

    query = db.query(models.Notes)
    query = query.filter(and_(models.Notes.note_id == note_id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        notes_deleted = record_to_delete.to_dict()
    else:
        notes_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"notes_deleted": notes_deleted},
    }
    return res


async def get_user_groups_group_id(db: Session, group_id: int):

    query = db.query(models.UserGroups)
    query = query.filter(and_(models.UserGroups.group_id == group_id))

    user_groups_one = query.first()

    user_groups_one = (
        (
            user_groups_one.to_dict()
            if hasattr(user_groups_one, "to_dict")
            else vars(user_groups_one)
        )
        if user_groups_one
        else user_groups_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_groups_one": user_groups_one},
    }
    return res


async def get_users(db: Session):

    query = db.query(models.Users)

    users_all = query.all()
    users_all = (
        [new_data.to_dict() for new_data in users_all] if users_all else users_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_all": users_all},
    }
    return res


async def post_group_members(db: Session, raw_data: schemas.PostGroupMembers):
    group_id: int = raw_data.group_id
    user_id: int = raw_data.user_id
    role: str = raw_data.role

    record_to_be_added = {"role": role, "user_id": user_id, "group_id": group_id}
    new_group_members = models.GroupMembers(**record_to_be_added)
    db.add(new_group_members)
    db.commit()
    db.refresh(new_group_members)
    group_members_inserted_record = new_group_members.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"group_members_inserted_record": group_members_inserted_record},
    }
    return res


async def get_expenses_expense_id(db: Session, expense_id: int):

    query = db.query(models.Expenses)
    query = query.filter(and_(models.Expenses.expense_id == expense_id))

    expenses_one = query.first()

    expenses_one = (
        (
            expenses_one.to_dict()
            if hasattr(expenses_one, "to_dict")
            else vars(expenses_one)
        )
        if expenses_one
        else expenses_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"expenses_one": expenses_one},
    }
    return res


async def get_users_user_id(db: Session, user_id: int):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.user_id == user_id))

    users_one = query.first()

    users_one = (
        (users_one.to_dict() if hasattr(users_one, "to_dict") else vars(users_one))
        if users_one
        else users_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_one": users_one},
    }
    return res


async def put_expenses_expense_id(db: Session, raw_data: schemas.PutExpensesExpenseId):
    expense_id: int = raw_data.expense_id
    group_id: int = raw_data.group_id
    user_id: int = raw_data.user_id
    category_id: int = raw_data.category_id
    amount: str = raw_data.amount
    expense_date: datetime.date = convert_to_datetime(raw_data.expense_date)
    note: str = raw_data.note
    created_at: datetime.datetime = raw_data.created_at

    query = db.query(models.Expenses)
    query = query.filter(and_(models.Expenses.expense_id == expense_id))
    expenses_edited_record = query.first()

    if expenses_edited_record:
        for key, value in {
            "note": note,
            "amount": amount,
            "user_id": user_id,
            "group_id": group_id,
            "created_at": created_at,
            "expense_id": expense_id,
            "category_id": category_id,
            "expense_date": expense_date,
        }.items():
            setattr(expenses_edited_record, key, value)

        db.commit()

        db.refresh(expenses_edited_record)

        expenses_edited_record = (
            expenses_edited_record.to_dict()
            if hasattr(expenses_edited_record, "to_dict")
            else vars(expenses_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"expenses_edited_record": expenses_edited_record},
    }
    return res


async def post_user_groups(db: Session, raw_data: schemas.PostUserGroups):
    group_name: str = raw_data.group_name
    created_by: int = raw_data.created_by
    created_at: datetime.datetime = raw_data.created_at

    record_to_be_added = {
        "created_at": created_at,
        "created_by": created_by,
        "group_name": group_name,
    }
    new_user_groups = models.UserGroups(**record_to_be_added)
    db.add(new_user_groups)
    db.commit()
    db.refresh(new_user_groups)
    user_groups_inserted_record = new_user_groups.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_groups_inserted_record": user_groups_inserted_record},
    }
    return res


async def get_notes_note_id(db: Session, note_id: int):

    query = db.query(models.Notes)
    query = query.filter(and_(models.Notes.note_id == note_id))

    notes_one = query.first()

    notes_one = (
        (notes_one.to_dict() if hasattr(notes_one, "to_dict") else vars(notes_one))
        if notes_one
        else notes_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"notes_one": notes_one},
    }
    return res


async def post_expenses(db: Session, raw_data: schemas.PostExpenses):
    group_id: int = raw_data.group_id
    user_id: int = raw_data.user_id
    category_id: int = raw_data.category_id
    amount: str = raw_data.amount
    expense_date: datetime.date = convert_to_datetime(raw_data.expense_date)
    note: str = raw_data.note
    created_at: datetime.datetime = raw_data.created_at

    record_to_be_added = {
        "note": note,
        "amount": amount,
        "user_id": user_id,
        "group_id": group_id,
        "created_at": created_at,
        "category_id": category_id,
        "expense_date": expense_date,
    }
    new_expenses = models.Expenses(**record_to_be_added)
    db.add(new_expenses)
    db.commit()
    db.refresh(new_expenses)
    expenses_inserted_record = new_expenses.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"expenses_inserted_record": expenses_inserted_record},
    }
    return res


async def put_categories_category_id(
    db: Session, raw_data: schemas.PutCategoriesCategoryId
):
    category_id: int = raw_data.category_id
    category_name: str = raw_data.category_name

    query = db.query(models.Categories)
    query = query.filter(and_(models.Categories.category_id == category_id))
    categories_edited_record = query.first()

    if categories_edited_record:
        for key, value in {
            "category_id": category_id,
            "category_name": category_name,
        }.items():
            setattr(categories_edited_record, key, value)

        db.commit()

        db.refresh(categories_edited_record)

        categories_edited_record = (
            categories_edited_record.to_dict()
            if hasattr(categories_edited_record, "to_dict")
            else vars(categories_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"categories_edited_record": categories_edited_record},
    }
    return res


async def put_notes_note_id(db: Session, raw_data: schemas.PutNotesNoteId):
    note_id: int = raw_data.note_id
    group_id: int = raw_data.group_id
    user_id: int = raw_data.user_id
    note_text: str = raw_data.note_text
    created_at: datetime.datetime = raw_data.created_at

    query = db.query(models.Notes)
    query = query.filter(and_(models.Notes.note_id == note_id))
    notes_edited_record = query.first()

    if notes_edited_record:
        for key, value in {
            "note_id": note_id,
            "user_id": user_id,
            "group_id": group_id,
            "note_text": note_text,
            "created_at": created_at,
        }.items():
            setattr(notes_edited_record, key, value)

        db.commit()

        db.refresh(notes_edited_record)

        notes_edited_record = (
            notes_edited_record.to_dict()
            if hasattr(notes_edited_record, "to_dict")
            else vars(notes_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"notes_edited_record": notes_edited_record},
    }
    return res


async def put_reminders_reminder_id(
    db: Session, raw_data: schemas.PutRemindersReminderId
):
    reminder_id: int = raw_data.reminder_id
    group_id: int = raw_data.group_id
    title: str = raw_data.title
    due_date: datetime.date = convert_to_datetime(raw_data.due_date)
    amount: str = raw_data.amount
    status: str = raw_data.status

    query = db.query(models.Reminders)
    query = query.filter(and_(models.Reminders.reminder_id == reminder_id))
    reminders_edited_record = query.first()

    if reminders_edited_record:
        for key, value in {
            "title": title,
            "amount": amount,
            "status": status,
            "due_date": due_date,
            "group_id": group_id,
            "reminder_id": reminder_id,
        }.items():
            setattr(reminders_edited_record, key, value)

        db.commit()

        db.refresh(reminders_edited_record)

        reminders_edited_record = (
            reminders_edited_record.to_dict()
            if hasattr(reminders_edited_record, "to_dict")
            else vars(reminders_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"reminders_edited_record": reminders_edited_record},
    }
    return res


async def delete_users_user_id(db: Session, user_id: int):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.user_id == user_id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        users_deleted = record_to_delete.to_dict()
    else:
        users_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_deleted": users_deleted},
    }
    return res


async def delete_reminders_reminder_id(db: Session, reminder_id: int):

    query = db.query(models.Reminders)
    query = query.filter(and_(models.Reminders.reminder_id == reminder_id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        reminders_deleted = record_to_delete.to_dict()
    else:
        reminders_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"reminders_deleted": reminders_deleted},
    }
    return res
