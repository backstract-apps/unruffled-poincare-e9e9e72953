from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class Users(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Profiles(BaseModel):
    user_id: Optional[Union[int, float]]=None
    full_name: Optional[str]=None


class ReadProfiles(BaseModel):
    user_id: Optional[Union[int, float]]=None
    full_name: Optional[str]=None
    class Config:
        from_attributes = True


class Trips(BaseModel):
    owner_id: Optional[Union[int, float]]=None
    title: Optional[str]=None
    start_date_dt: Optional[Any]=None
    end_date_dt: Optional[Any]=None
    budget_limit: Optional[float]=None


class ReadTrips(BaseModel):
    owner_id: Optional[Union[int, float]]=None
    title: Optional[str]=None
    start_date_dt: Optional[Any]=None
    end_date_dt: Optional[Any]=None
    budget_limit: Optional[float]=None
    class Config:
        from_attributes = True


class Activities(BaseModel):
    trip_id: Optional[Union[int, float]]=None
    title: Optional[str]=None
    category: Optional[str]=None
    start_time_dt: Optional[Any]=None
    cost: Optional[float]=None


class ReadActivities(BaseModel):
    trip_id: Optional[Union[int, float]]=None
    title: Optional[str]=None
    category: Optional[str]=None
    start_time_dt: Optional[Any]=None
    cost: Optional[float]=None
    class Config:
        from_attributes = True


class TripUsers(BaseModel):
    trip_id: int
    user_id: int
    role: Optional[str]=None


class ReadTripUsers(BaseModel):
    trip_id: int
    user_id: int
    role: Optional[str]=None
    class Config:
        from_attributes = True




class PostTripUsers(BaseModel):
    trip_id: Union[int, float] = Field(...)
    user_id: Union[int, float] = Field(...)
    role: Optional[str]=None

    class Config:
        from_attributes = True



class PostActivities(BaseModel):
    trip_id: Optional[Union[int, float]]=None
    title: Optional[str]=None
    category: Optional[str]=None
    start_time_dt: Optional[str]=None
    cost: Optional[Any]=None

    class Config:
        from_attributes = True



class PutActivitiesId(BaseModel):
    id: Union[int, float] = Field(...)
    trip_id: Optional[Union[int, float]]=None
    title: Optional[str]=None
    category: Optional[str]=None
    start_time_dt: Optional[str]=None
    cost: Optional[Any]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: Union[int, float] = Field(...)
    email: Optional[str]=None
    password: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostTrips(BaseModel):
    owner_id: Optional[Union[int, float]]=None
    title: Optional[str]=None
    start_date_dt: Optional[str]=None
    end_date_dt: Optional[str]=None
    budget_limit: Optional[Any]=None

    class Config:
        from_attributes = True



class PutTripsId(BaseModel):
    id: Union[int, float] = Field(...)
    owner_id: Optional[Union[int, float]]=None
    title: Optional[str]=None
    start_date_dt: Optional[str]=None
    end_date_dt: Optional[str]=None
    budget_limit: Optional[Any]=None

    class Config:
        from_attributes = True



class PostProfiles(BaseModel):
    user_id: Optional[Union[int, float]]=None
    full_name: Optional[str]=None

    class Config:
        from_attributes = True



class PutProfilesId(BaseModel):
    id: Union[int, float] = Field(...)
    user_id: Optional[Union[int, float]]=None
    full_name: Optional[str]=None

    class Config:
        from_attributes = True



class PutTripUsersTripId(BaseModel):
    trip_id: Union[int, float] = Field(...)
    user_id: Union[int, float] = Field(...)
    role: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetTripUsersTripIdQueryParams(BaseModel):
    """Query parameter validation for get_trip_users_trip_id"""
    trip_id: Optional[Union[int, float]] = Field(None)

    class Config:
        populate_by_name = True


class GetActivitiesIdQueryParams(BaseModel):
    """Query parameter validation for get_activities_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteActivitiesIdQueryParams(BaseModel):
    """Query parameter validation for delete_activities_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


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


class GetTripsIdQueryParams(BaseModel):
    """Query parameter validation for get_trips_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteTripsIdQueryParams(BaseModel):
    """Query parameter validation for delete_trips_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetProfilesIdQueryParams(BaseModel):
    """Query parameter validation for get_profiles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteTripUsersTripIdQueryParams(BaseModel):
    """Query parameter validation for delete_trip_users_trip_id"""
    trip_id: Optional[Union[int, float]] = Field(None)

    class Config:
        populate_by_name = True


class DeleteProfilesIdQueryParams(BaseModel):
    """Query parameter validation for delete_profiles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
