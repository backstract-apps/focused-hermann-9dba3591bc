from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class JournalEntries(BaseModel):
    user_id: int
    milestone_day: int
    photo_url: str
    caption: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadJournalEntries(BaseModel):
    user_id: int
    milestone_day: int
    photo_url: str
    caption: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Tasks(BaseModel):
    day_number: int
    category: str
    task_option_index: int
    title: str
    description: Optional[str]=None
    icon_url: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadTasks(BaseModel):
    day_number: int
    category: str
    task_option_index: int
    title: str
    description: Optional[str]=None
    icon_url: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class UserProfiles(BaseModel):
    user_id: int
    name: str
    goal_intention: Optional[str]=None
    challenge_start_date_dt: Optional[Any]=None
    notification_preferences: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadUserProfiles(BaseModel):
    user_id: int
    name: str
    goal_intention: Optional[str]=None
    challenge_start_date_dt: Optional[Any]=None
    notification_preferences: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class UserTaskSelections(BaseModel):
    user_id: int
    day_number: int
    log_date_dt: Any
    task_id: int
    is_completed: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None


class ReadUserTaskSelections(BaseModel):
    user_id: int
    day_number: int
    log_date_dt: Any
    task_id: int
    is_completed: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Users(BaseModel):
    email: str
    password: str
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: str
    password: str
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PostPlatformAuthPackageMaysonAuthUserLogin(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: str = Field(..., max_length=255)
    password: str = Field(..., max_length=255)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: str = Field(..., max_length=100)
    email: str = Field(..., max_length=255)
    password: str = Field(..., max_length=255)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostTasks(BaseModel):
    day_number: int = Field(...)
    category: str = Field(..., max_length=10)
    task_option_index: int = Field(...)
    title: str = Field(..., max_length=255)
    description: Optional[str]=None
    icon_url: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutTasksId(BaseModel):
    id: str = Field(..., max_length=100)
    day_number: int = Field(...)
    category: str = Field(..., max_length=10)
    task_option_index: int = Field(...)
    title: str = Field(..., max_length=255)
    description: Optional[str]=None
    icon_url: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUserTaskSelections(BaseModel):
    user_id: int = Field(...)
    day_number: int = Field(...)
    log_date_dt: str = Field(..., max_length=100)
    task_id: int = Field(...)
    is_completed: Optional[int]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUserTaskSelectionsId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: int = Field(...)
    day_number: int = Field(...)
    log_date_dt: str = Field(..., max_length=100)
    task_id: int = Field(...)
    is_completed: Optional[int]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUserProfiles(BaseModel):
    user_id: int = Field(...)
    name: str = Field(..., max_length=100)
    goal_intention: Optional[str]=None
    challenge_start_date_dt: Optional[str]=None
    notification_preferences: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostJournalEntries(BaseModel):
    user_id: int = Field(...)
    milestone_day: int = Field(...)
    photo_url: str = Field(..., max_length=100)
    caption: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutJournalEntriesId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: int = Field(...)
    milestone_day: int = Field(...)
    photo_url: str = Field(..., max_length=100)
    caption: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserRegister(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PutUserProfilesId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: int = Field(...)
    name: str = Field(..., max_length=100)
    goal_intention: Optional[str]=None
    challenge_start_date_dt: Optional[str]=None
    notification_preferences: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetTasksIdQueryParams(BaseModel):
    """Query parameter validation for get_tasks_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteTasksIdQueryParams(BaseModel):
    """Query parameter validation for delete_tasks_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUserTaskSelectionsIdQueryParams(BaseModel):
    """Query parameter validation for get_user_task_selections_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUserTaskSelectionsIdQueryParams(BaseModel):
    """Query parameter validation for delete_user_task_selections_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUserProfilesIdQueryParams(BaseModel):
    """Query parameter validation for get_user_profiles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetJournalEntriesIdQueryParams(BaseModel):
    """Query parameter validation for get_journal_entries_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteJournalEntriesIdQueryParams(BaseModel):
    """Query parameter validation for delete_journal_entries_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUserProfilesIdQueryParams(BaseModel):
    """Query parameter validation for delete_user_profiles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
