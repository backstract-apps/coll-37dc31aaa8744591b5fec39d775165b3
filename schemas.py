from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Companies(BaseModel):
    name: Optional[str]=None
    address: Optional[str]=None
    industry: Optional[str]=None


class ReadCompanies(BaseModel):
    name: Optional[str]=None
    address: Optional[str]=None
    industry: Optional[str]=None
    class Config:
        from_attributes = True


class Contacts(BaseModel):
    company_id: Optional[int]=None
    name: Optional[str]=None
    email: Optional[str]=None
    phone_number: Optional[str]=None


class ReadContacts(BaseModel):
    company_id: Optional[int]=None
    name: Optional[str]=None
    email: Optional[str]=None
    phone_number: Optional[str]=None
    class Config:
        from_attributes = True


class Employees(BaseModel):
    name: Optional[str]=None
    role: Optional[str]=None


class ReadEmployees(BaseModel):
    name: Optional[str]=None
    role: Optional[str]=None
    class Config:
        from_attributes = True


class Interactions(BaseModel):
    contact_id: Optional[int]=None
    employee_id: Optional[int]=None
    type: Optional[str]=None
    timestamp: Optional[Any]=None
    summary: Optional[str]=None


class ReadInteractions(BaseModel):
    contact_id: Optional[int]=None
    employee_id: Optional[int]=None
    type: Optional[str]=None
    timestamp: Optional[Any]=None
    summary: Optional[str]=None
    class Config:
        from_attributes = True


class Deals(BaseModel):
    company_id: Optional[int]=None
    contact_id: Optional[int]=None
    employee_id: Optional[int]=None
    value: Optional[float]=None
    stage: Optional[str]=None
    expected_close_date: Optional[datetime.date]=None


class ReadDeals(BaseModel):
    company_id: Optional[int]=None
    contact_id: Optional[int]=None
    employee_id: Optional[int]=None
    value: Optional[float]=None
    stage: Optional[str]=None
    expected_close_date: Optional[datetime.date]=None
    class Config:
        from_attributes = True


class Products(BaseModel):
    name: Optional[str]=None
    description: Optional[str]=None
    price: Optional[float]=None


class ReadProducts(BaseModel):
    name: Optional[str]=None
    description: Optional[str]=None
    price: Optional[float]=None
    class Config:
        from_attributes = True


class DealProducts(BaseModel):
    deal_id: Optional[int]=None
    product_id: Optional[int]=None


class ReadDealProducts(BaseModel):
    deal_id: Optional[int]=None
    product_id: Optional[int]=None
    class Config:
        from_attributes = True




class PostProducts(BaseModel):
    name: Optional[str]=None
    description: Optional[str]=None
    price: Optional[str]=None

    class Config:
        from_attributes = True



class PutProductsProductId(BaseModel):
    product_id: Optional[int]=None
    name: Optional[str]=None
    description: Optional[str]=None
    price: Optional[str]=None

    class Config:
        from_attributes = True



class PutContactsContactId(BaseModel):
    contact_id: Optional[int]=None
    company_id: Optional[int]=None
    name: Optional[str]=None
    email: Optional[str]=None
    phone_number: Optional[str]=None

    class Config:
        from_attributes = True



class PostCompanies(BaseModel):
    name: Optional[str]=None
    address: Optional[str]=None
    industry: Optional[str]=None

    class Config:
        from_attributes = True



class PutCompaniesCompanyId(BaseModel):
    company_id: Optional[int]=None
    name: Optional[str]=None
    address: Optional[str]=None
    industry: Optional[str]=None

    class Config:
        from_attributes = True



class PostDeals(BaseModel):
    company_id: Optional[int]=None
    contact_id: Optional[int]=None
    employee_id: Optional[int]=None
    value: Optional[str]=None
    stage: Optional[str]=None
    expected_close_date: Optional[Any]=None

    class Config:
        from_attributes = True



class PutDealsDealId(BaseModel):
    deal_id: Optional[int]=None
    company_id: Optional[int]=None
    contact_id: Optional[int]=None
    employee_id: Optional[int]=None
    value: Optional[str]=None
    stage: Optional[str]=None
    expected_close_date: Optional[Any]=None

    class Config:
        from_attributes = True



class PostContacts(BaseModel):
    company_id: Optional[int]=None
    name: Optional[str]=None
    email: Optional[str]=None
    phone_number: Optional[str]=None

    class Config:
        from_attributes = True



class PostEmployees(BaseModel):
    name: Optional[str]=None
    role: Optional[str]=None

    class Config:
        from_attributes = True



class PutEmployeesEmployeeId(BaseModel):
    employee_id: Optional[int]=None
    name: Optional[str]=None
    role: Optional[str]=None

    class Config:
        from_attributes = True



class PostDealProducts(BaseModel):
    deal_id: Optional[int]=None
    product_id: Optional[int]=None

    class Config:
        from_attributes = True



class PutDealProductsDealProductId(BaseModel):
    deal_product_id: Optional[int]=None
    deal_id: Optional[int]=None
    product_id: Optional[int]=None

    class Config:
        from_attributes = True



class PostInteractions(BaseModel):
    contact_id: Optional[int]=None
    employee_id: Optional[int]=None
    type: Optional[str]=None
    timestamp: Optional[str]=None
    summary: Optional[str]=None

    class Config:
        from_attributes = True



class PutInteractionsInteractionId(BaseModel):
    interaction_id: Optional[int]=None
    contact_id: Optional[int]=None
    employee_id: Optional[int]=None
    type: Optional[str]=None
    timestamp: Optional[str]=None
    summary: Optional[str]=None

    class Config:
        from_attributes = True



class PostCompaniesCopy(BaseModel):
    name: Optional[str]=None
    address: Optional[str]=None
    industry: Optional[str]=None

    class Config:
        from_attributes = True

