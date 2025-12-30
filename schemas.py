from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Categories(BaseModel):
    category_name: str


class ReadCategories(BaseModel):
    category_name: str
    class Config:
        from_attributes = True


class Expenses(BaseModel):
    group_id: int
    user_id: int
    category_id: int
    amount: Any
    expense_date: datetime.date
    note: Optional[str]=None
    created_at: Optional[datetime.time]=None


class ReadExpenses(BaseModel):
    group_id: int
    user_id: int
    category_id: int
    amount: Any
    expense_date: datetime.date
    note: Optional[str]=None
    created_at: Optional[datetime.time]=None
    class Config:
        from_attributes = True


class UserGroups(BaseModel):
    group_name: str
    created_by: Optional[int]=None
    created_at: Optional[datetime.time]=None


class ReadUserGroups(BaseModel):
    group_name: str
    created_by: Optional[int]=None
    created_at: Optional[datetime.time]=None
    class Config:
        from_attributes = True


class Users(BaseModel):
    name: str
    email: Optional[str]=None
    password: str
    created_at: Optional[datetime.time]=None


class ReadUsers(BaseModel):
    name: str
    email: Optional[str]=None
    password: str
    created_at: Optional[datetime.time]=None
    class Config:
        from_attributes = True


class GroupMembers(BaseModel):
    group_id: int
    user_id: int
    role: Optional[Any]=None


class ReadGroupMembers(BaseModel):
    group_id: int
    user_id: int
    role: Optional[Any]=None
    class Config:
        from_attributes = True


class Notes(BaseModel):
    group_id: int
    user_id: int
    note_text: str
    created_at: Optional[datetime.time]=None


class ReadNotes(BaseModel):
    group_id: int
    user_id: int
    note_text: str
    created_at: Optional[datetime.time]=None
    class Config:
        from_attributes = True


class Reminders(BaseModel):
    group_id: int
    title: Optional[str]=None
    due_date: datetime.date
    amount: Optional[Any]=None
    status: Optional[Any]=None


class ReadReminders(BaseModel):
    group_id: int
    title: Optional[str]=None
    due_date: datetime.date
    amount: Optional[Any]=None
    status: Optional[Any]=None
    class Config:
        from_attributes = True




class PostReminders(BaseModel):
    group_id: int = Field(...)
    title: Optional[str]=None
    due_date: Any = Field(...)
    amount: Optional[str]=None
    status: Optional[str]=None

    class Config:
        from_attributes = True



class PutGroupMembersMemberId(BaseModel):
    member_id: int = Field(...)
    group_id: int = Field(...)
    user_id: int = Field(...)
    role: Optional[str]=None

    class Config:
        from_attributes = True



class PostCategories(BaseModel):
    category_name: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    name: str = Field(..., max_length=100)
    email: Optional[str]=None
    password: str = Field(..., max_length=255)
    created_at: Optional[Any]=None

    class Config:
        from_attributes = True



class PutUsersUserId(BaseModel):
    user_id: int = Field(...)
    name: str = Field(..., max_length=100)
    email: Optional[str]=None
    password: str = Field(..., max_length=255)
    created_at: Optional[Any]=None

    class Config:
        from_attributes = True



class PostNotes(BaseModel):
    group_id: int = Field(...)
    user_id: int = Field(...)
    note_text: str = Field(..., max_length=100)
    created_at: Optional[Any]=None

    class Config:
        from_attributes = True



class PutUserGroupsGroupId(BaseModel):
    group_id: int = Field(...)
    group_name: str = Field(..., max_length=100)
    created_by: Optional[int]=None
    created_at: Optional[Any]=None

    class Config:
        from_attributes = True



class PostGroupMembers(BaseModel):
    group_id: int = Field(...)
    user_id: int = Field(...)
    role: Optional[str]=None

    class Config:
        from_attributes = True



class PutExpensesExpenseId(BaseModel):
    expense_id: int = Field(...)
    group_id: int = Field(...)
    user_id: int = Field(...)
    category_id: int = Field(...)
    amount: str = Field(..., max_length=100)
    expense_date: Any = Field(...)
    note: Optional[str]=None
    created_at: Optional[Any]=None

    class Config:
        from_attributes = True



class PostUserGroups(BaseModel):
    group_name: str = Field(..., max_length=100)
    created_by: Optional[int]=None
    created_at: Optional[Any]=None

    class Config:
        from_attributes = True



class PostExpenses(BaseModel):
    group_id: int = Field(...)
    user_id: int = Field(...)
    category_id: int = Field(...)
    amount: str = Field(..., max_length=100)
    expense_date: Any = Field(...)
    note: Optional[str]=None
    created_at: Optional[Any]=None

    class Config:
        from_attributes = True



class PutCategoriesCategoryId(BaseModel):
    category_id: int = Field(...)
    category_name: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PutNotesNoteId(BaseModel):
    note_id: int = Field(...)
    group_id: int = Field(...)
    user_id: int = Field(...)
    note_text: str = Field(..., max_length=100)
    created_at: Optional[Any]=None

    class Config:
        from_attributes = True



class PutRemindersReminderId(BaseModel):
    reminder_id: int = Field(...)
    group_id: int = Field(...)
    title: Optional[str]=None
    due_date: Any = Field(...)
    amount: Optional[str]=None
    status: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetRemindersReminderIdQueryParams(BaseModel):
    """Query parameter validation for get_reminders_reminder_id"""
    reminder_id: Optional[int] = Field(None)

    class Config:
        populate_by_name = True


class DeleteExpensesExpenseIdQueryParams(BaseModel):
    """Query parameter validation for delete_expenses_expense_id"""
    expense_id: Optional[int] = Field(None)

    class Config:
        populate_by_name = True


class DeleteGroupMembersMemberIdQueryParams(BaseModel):
    """Query parameter validation for delete_group_members_member_id"""
    member_id: Optional[int] = Field(None)

    class Config:
        populate_by_name = True


class DeleteUserGroupsGroupIdQueryParams(BaseModel):
    """Query parameter validation for delete_user_groups_group_id"""
    group_id: Optional[int] = Field(None)

    class Config:
        populate_by_name = True


class DeleteCategoriesCategoryIdQueryParams(BaseModel):
    """Query parameter validation for delete_categories_category_id"""
    category_id: Optional[int] = Field(None)

    class Config:
        populate_by_name = True


class GetCategoriesCategoryIdQueryParams(BaseModel):
    """Query parameter validation for get_categories_category_id"""
    category_id: Optional[int] = Field(None)

    class Config:
        populate_by_name = True


class GetGroupMembersMemberIdQueryParams(BaseModel):
    """Query parameter validation for get_group_members_member_id"""
    member_id: Optional[int] = Field(None)

    class Config:
        populate_by_name = True


class DeleteNotesNoteIdQueryParams(BaseModel):
    """Query parameter validation for delete_notes_note_id"""
    note_id: Optional[int] = Field(None)

    class Config:
        populate_by_name = True


class GetUserGroupsGroupIdQueryParams(BaseModel):
    """Query parameter validation for get_user_groups_group_id"""
    group_id: Optional[int] = Field(None)

    class Config:
        populate_by_name = True


class GetExpensesExpenseIdQueryParams(BaseModel):
    """Query parameter validation for get_expenses_expense_id"""
    expense_id: Optional[int] = Field(None)

    class Config:
        populate_by_name = True


class GetUsersUserIdQueryParams(BaseModel):
    """Query parameter validation for get_users_user_id"""
    user_id: int = Field(..., ge=1, description="User Id")

    class Config:
        populate_by_name = True


class GetNotesNoteIdQueryParams(BaseModel):
    """Query parameter validation for get_notes_note_id"""
    note_id: Optional[int] = Field(None)

    class Config:
        populate_by_name = True


class DeleteUsersUserIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_user_id"""
    user_id: int = Field(..., ge=1, description="User Id")

    class Config:
        populate_by_name = True


class DeleteRemindersReminderIdQueryParams(BaseModel):
    """Query parameter validation for delete_reminders_reminder_id"""
    reminder_id: Optional[int] = Field(None)

    class Config:
        populate_by_name = True
