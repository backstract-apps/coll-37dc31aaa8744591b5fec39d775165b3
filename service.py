from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException
import models, schemas
import boto3
import jwt
import datetime
import requests
import math
import random
import asyncio
from pathlib import Path


async def get_products(db: Session):

    query = db.query(models.Products)

    products_all = query.all()
    products_all = (
        [new_data.to_dict() for new_data in products_all]
        if products_all
        else products_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"products_all": products_all},
    }
    return res


async def get_products_product_id(db: Session, product_id: int):

    query = db.query(models.Products)
    query = query.filter(and_(models.Products.product_id == product_id))

    products_one = query.first()

    products_one = (
        (
            products_one.to_dict()
            if hasattr(products_one, "to_dict")
            else vars(products_one)
        )
        if products_one
        else products_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"products_one": products_one},
    }
    return res


async def post_products(db: Session, raw_data: schemas.PostProducts):
    name: str = raw_data.name
    description: str = raw_data.description
    price: str = raw_data.price

    record_to_be_added = {"name": name, "price": price, "description": description}
    new_products = models.Products(**record_to_be_added)
    db.add(new_products)
    db.commit()
    db.refresh(new_products)
    products_inserted_record = new_products.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"products_inserted_record": products_inserted_record},
    }
    return res


async def put_products_product_id(db: Session, raw_data: schemas.PutProductsProductId):
    product_id: int = raw_data.product_id
    name: str = raw_data.name
    description: str = raw_data.description
    price: str = raw_data.price

    query = db.query(models.Products)
    query = query.filter(and_(models.Products.product_id == product_id))
    products_edited_record = query.first()

    if products_edited_record:
        for key, value in {
            "name": name,
            "price": price,
            "product_id": product_id,
            "description": description,
        }.items():
            setattr(products_edited_record, key, value)

        db.commit()
        db.refresh(products_edited_record)

        products_edited_record = (
            products_edited_record.to_dict()
            if hasattr(products_edited_record, "to_dict")
            else vars(products_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"products_edited_record": products_edited_record},
    }
    return res


async def get_contacts_contact_id(db: Session, contact_id: int):

    query = db.query(models.Contacts)
    query = query.filter(and_(models.Contacts.contact_id == contact_id))

    contacts_one = query.first()

    contacts_one = (
        (
            contacts_one.to_dict()
            if hasattr(contacts_one, "to_dict")
            else vars(contacts_one)
        )
        if contacts_one
        else contacts_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"contacts_one": contacts_one},
    }
    return res


async def put_contacts_contact_id(db: Session, raw_data: schemas.PutContactsContactId):
    contact_id: int = raw_data.contact_id
    company_id: int = raw_data.company_id
    name: str = raw_data.name
    email: str = raw_data.email
    phone_number: str = raw_data.phone_number

    query = db.query(models.Contacts)
    query = query.filter(and_(models.Contacts.contact_id == contact_id))
    contacts_edited_record = query.first()

    if contacts_edited_record:
        for key, value in {
            "name": name,
            "email": email,
            "company_id": company_id,
            "contact_id": contact_id,
            "phone_number": phone_number,
        }.items():
            setattr(contacts_edited_record, key, value)

        db.commit()
        db.refresh(contacts_edited_record)

        contacts_edited_record = (
            contacts_edited_record.to_dict()
            if hasattr(contacts_edited_record, "to_dict")
            else vars(contacts_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"contacts_edited_record": contacts_edited_record},
    }
    return res


async def post_companies(db: Session, raw_data: schemas.PostCompanies):
    name: str = raw_data.name
    address: str = raw_data.address
    industry: str = raw_data.industry

    record_to_be_added = {"name": name, "address": address, "industry": industry}
    new_companies = models.Companies(**record_to_be_added)
    db.add(new_companies)
    db.commit()
    db.refresh(new_companies)
    companies_inserted_record = new_companies.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"companies_inserted_record": companies_inserted_record},
    }
    return res


async def delete_companies_company_id(db: Session, company_id: int):

    query = db.query(models.Companies)
    query = query.filter(and_(models.Companies.company_id == company_id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        companies_deleted = record_to_delete.to_dict()
    else:
        companies_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"companies_deleted": companies_deleted},
    }
    return res


async def get_companies(db: Session):

    query = db.query(models.Companies)

    companies_all = query.all()
    companies_all = (
        [new_data.to_dict() for new_data in companies_all]
        if companies_all
        else companies_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"companies_all": companies_all},
    }
    return res


async def put_companies_company_id(
    db: Session, raw_data: schemas.PutCompaniesCompanyId
):
    company_id: int = raw_data.company_id
    name: str = raw_data.name
    address: str = raw_data.address
    industry: str = raw_data.industry

    query = db.query(models.Companies)
    query = query.filter(and_(models.Companies.company_id == company_id))
    companies_edited_record = query.first()

    if companies_edited_record:
        for key, value in {
            "name": name,
            "address": address,
            "industry": industry,
            "company_id": company_id,
        }.items():
            setattr(companies_edited_record, key, value)

        db.commit()
        db.refresh(companies_edited_record)

        companies_edited_record = (
            companies_edited_record.to_dict()
            if hasattr(companies_edited_record, "to_dict")
            else vars(companies_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"companies_edited_record": companies_edited_record},
    }
    return res


async def get_interactions_interaction_id(db: Session, interaction_id: int):

    query = db.query(models.Interactions)
    query = query.filter(and_(models.Interactions.interaction_id == interaction_id))

    interactions_one = query.first()

    interactions_one = (
        (
            interactions_one.to_dict()
            if hasattr(interactions_one, "to_dict")
            else vars(interactions_one)
        )
        if interactions_one
        else interactions_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"interactions_one": interactions_one},
    }
    return res


async def get_companies_company_id(db: Session, company_id: int):

    query = db.query(models.Companies)
    query = query.filter(and_(models.Companies.company_id == company_id))

    companies_one = query.first()

    companies_one = (
        (
            companies_one.to_dict()
            if hasattr(companies_one, "to_dict")
            else vars(companies_one)
        )
        if companies_one
        else companies_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"companies_one": companies_one},
    }
    return res


async def get_deals_deal_id(db: Session, deal_id: int):

    query = db.query(models.Deals)
    query = query.filter(and_(models.Deals.deal_id == deal_id))

    deals_one = query.first()

    deals_one = (
        (deals_one.to_dict() if hasattr(deals_one, "to_dict") else vars(deals_one))
        if deals_one
        else deals_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"deals_one": deals_one},
    }
    return res


async def post_deals(db: Session, raw_data: schemas.PostDeals):
    company_id: int = raw_data.company_id
    contact_id: int = raw_data.contact_id
    employee_id: int = raw_data.employee_id
    value: str = raw_data.value
    stage: str = raw_data.stage
    expected_close_date: datetime.date = raw_data.expected_close_date

    record_to_be_added = {
        "stage": stage,
        "value": value,
        "company_id": company_id,
        "contact_id": contact_id,
        "employee_id": employee_id,
        "expected_close_date": expected_close_date,
    }
    new_deals = models.Deals(**record_to_be_added)
    db.add(new_deals)
    db.commit()
    db.refresh(new_deals)
    deals_inserted_record = new_deals.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"deals_inserted_record": deals_inserted_record},
    }
    return res


async def put_deals_deal_id(db: Session, raw_data: schemas.PutDealsDealId):
    deal_id: int = raw_data.deal_id
    company_id: int = raw_data.company_id
    contact_id: int = raw_data.contact_id
    employee_id: int = raw_data.employee_id
    value: str = raw_data.value
    stage: str = raw_data.stage
    expected_close_date: datetime.date = raw_data.expected_close_date

    query = db.query(models.Deals)
    query = query.filter(and_(models.Deals.deal_id == deal_id))
    deals_edited_record = query.first()

    if deals_edited_record:
        for key, value in {
            "stage": stage,
            "value": value,
            "deal_id": deal_id,
            "company_id": company_id,
            "contact_id": contact_id,
            "employee_id": employee_id,
            "expected_close_date": expected_close_date,
        }.items():
            setattr(deals_edited_record, key, value)

        db.commit()
        db.refresh(deals_edited_record)

        deals_edited_record = (
            deals_edited_record.to_dict()
            if hasattr(deals_edited_record, "to_dict")
            else vars(deals_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"deals_edited_record": deals_edited_record},
    }
    return res


async def delete_contacts_contact_id(db: Session, contact_id: int):

    query = db.query(models.Contacts)
    query = query.filter(and_(models.Contacts.contact_id == contact_id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        contacts_deleted = record_to_delete.to_dict()
    else:
        contacts_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"contacts_deleted": contacts_deleted},
    }
    return res


async def get_interactions(db: Session):

    query = db.query(models.Interactions)

    interactions_all = query.all()
    interactions_all = (
        [new_data.to_dict() for new_data in interactions_all]
        if interactions_all
        else interactions_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"interactions_all": interactions_all},
    }
    return res


async def get_deal_products_deal_product_id(db: Session, deal_product_id: int):

    query = db.query(models.DealProducts)
    query = query.filter(and_(models.DealProducts.deal_product_id == deal_product_id))

    deal_products_one = query.first()

    deal_products_one = (
        (
            deal_products_one.to_dict()
            if hasattr(deal_products_one, "to_dict")
            else vars(deal_products_one)
        )
        if deal_products_one
        else deal_products_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"deal_products_one": deal_products_one},
    }
    return res


async def get_contacts(db: Session):

    query = db.query(models.Contacts)

    contacts_all = query.all()
    contacts_all = (
        [new_data.to_dict() for new_data in contacts_all]
        if contacts_all
        else contacts_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"contacts_all": contacts_all},
    }
    return res


async def post_contacts(db: Session, raw_data: schemas.PostContacts):
    company_id: int = raw_data.company_id
    name: str = raw_data.name
    email: str = raw_data.email
    phone_number: str = raw_data.phone_number

    record_to_be_added = {
        "name": name,
        "email": email,
        "company_id": company_id,
        "phone_number": phone_number,
    }
    new_contacts = models.Contacts(**record_to_be_added)
    db.add(new_contacts)
    db.commit()
    db.refresh(new_contacts)
    contacts_inserted_record = new_contacts.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"contacts_inserted_record": contacts_inserted_record},
    }
    return res


async def get_employees(db: Session):

    query = db.query(models.Employees)

    employees_all = query.all()
    employees_all = (
        [new_data.to_dict() for new_data in employees_all]
        if employees_all
        else employees_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"employees_all": employees_all},
    }
    return res


async def post_employees(db: Session, raw_data: schemas.PostEmployees):
    name: str = raw_data.name
    role: str = raw_data.role

    record_to_be_added = {"name": name, "role": role}
    new_employees = models.Employees(**record_to_be_added)
    db.add(new_employees)
    db.commit()
    db.refresh(new_employees)
    employees_inserted_record = new_employees.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"employees_inserted_record": employees_inserted_record},
    }
    return res


async def put_employees_employee_id(
    db: Session, raw_data: schemas.PutEmployeesEmployeeId
):
    employee_id: int = raw_data.employee_id
    name: str = raw_data.name
    role: str = raw_data.role

    query = db.query(models.Employees)
    query = query.filter(and_(models.Employees.employee_id == employee_id))
    employees_edited_record = query.first()

    if employees_edited_record:
        for key, value in {
            "name": name,
            "role": role,
            "employee_id": employee_id,
        }.items():
            setattr(employees_edited_record, key, value)

        db.commit()
        db.refresh(employees_edited_record)

        employees_edited_record = (
            employees_edited_record.to_dict()
            if hasattr(employees_edited_record, "to_dict")
            else vars(employees_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"employees_edited_record": employees_edited_record},
    }
    return res


async def delete_employees_employee_id(db: Session, employee_id: int):

    query = db.query(models.Employees)
    query = query.filter(and_(models.Employees.employee_id == employee_id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        employees_deleted = record_to_delete.to_dict()
    else:
        employees_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"employees_deleted": employees_deleted},
    }
    return res


async def get_deals(db: Session):

    query = db.query(models.Deals)

    deals_all = query.all()
    deals_all = (
        [new_data.to_dict() for new_data in deals_all] if deals_all else deals_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"deals_all": deals_all},
    }
    return res


async def get_employees_employee_id(db: Session, employee_id: int):

    query = db.query(models.Employees)
    query = query.filter(and_(models.Employees.employee_id == employee_id))

    employees_one = query.first()

    employees_one = (
        (
            employees_one.to_dict()
            if hasattr(employees_one, "to_dict")
            else vars(employees_one)
        )
        if employees_one
        else employees_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"employees_one": employees_one},
    }
    return res


async def post_deal_products(db: Session, raw_data: schemas.PostDealProducts):
    deal_id: int = raw_data.deal_id
    product_id: int = raw_data.product_id

    record_to_be_added = {"deal_id": deal_id, "product_id": product_id}
    new_deal_products = models.DealProducts(**record_to_be_added)
    db.add(new_deal_products)
    db.commit()
    db.refresh(new_deal_products)
    deal_products_inserted_record = new_deal_products.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"deal_products_inserted_record": deal_products_inserted_record},
    }
    return res


async def put_deal_products_deal_product_id(
    db: Session, raw_data: schemas.PutDealProductsDealProductId
):
    deal_product_id: int = raw_data.deal_product_id
    deal_id: int = raw_data.deal_id
    product_id: int = raw_data.product_id

    query = db.query(models.DealProducts)
    query = query.filter(and_(models.DealProducts.deal_product_id == deal_product_id))
    deal_products_edited_record = query.first()

    if deal_products_edited_record:
        for key, value in {
            "deal_id": deal_id,
            "product_id": product_id,
            "deal_product_id": deal_product_id,
        }.items():
            setattr(deal_products_edited_record, key, value)

        db.commit()
        db.refresh(deal_products_edited_record)

        deal_products_edited_record = (
            deal_products_edited_record.to_dict()
            if hasattr(deal_products_edited_record, "to_dict")
            else vars(deal_products_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"deal_products_edited_record": deal_products_edited_record},
    }
    return res


async def post_interactions(db: Session, raw_data: schemas.PostInteractions):
    contact_id: int = raw_data.contact_id
    employee_id: int = raw_data.employee_id
    type: str = raw_data.type
    timestamp: str = raw_data.timestamp
    summary: str = raw_data.summary

    record_to_be_added = {
        "type": type,
        "summary": summary,
        "timestamp": timestamp,
        "contact_id": contact_id,
        "employee_id": employee_id,
    }
    new_interactions = models.Interactions(**record_to_be_added)
    db.add(new_interactions)
    db.commit()
    db.refresh(new_interactions)
    interactions_inserted_record = new_interactions.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"interactions_inserted_record": interactions_inserted_record},
    }
    return res


async def put_interactions_interaction_id(
    db: Session, raw_data: schemas.PutInteractionsInteractionId
):
    interaction_id: int = raw_data.interaction_id
    contact_id: int = raw_data.contact_id
    employee_id: int = raw_data.employee_id
    type: str = raw_data.type
    timestamp: str = raw_data.timestamp
    summary: str = raw_data.summary

    query = db.query(models.Interactions)
    query = query.filter(and_(models.Interactions.interaction_id == interaction_id))
    interactions_edited_record = query.first()

    if interactions_edited_record:
        for key, value in {
            "type": type,
            "summary": summary,
            "timestamp": timestamp,
            "contact_id": contact_id,
            "employee_id": employee_id,
            "interaction_id": interaction_id,
        }.items():
            setattr(interactions_edited_record, key, value)

        db.commit()
        db.refresh(interactions_edited_record)

        interactions_edited_record = (
            interactions_edited_record.to_dict()
            if hasattr(interactions_edited_record, "to_dict")
            else vars(interactions_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"interactions_edited_record": interactions_edited_record},
    }
    return res


async def delete_interactions_interaction_id(db: Session, interaction_id: int):

    query = db.query(models.Interactions)
    query = query.filter(and_(models.Interactions.interaction_id == interaction_id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        interactions_deleted = record_to_delete.to_dict()
    else:
        interactions_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"interactions_deleted": interactions_deleted},
    }
    return res


async def delete_deals_deal_id(db: Session, deal_id: int):

    query = db.query(models.Deals)
    query = query.filter(and_(models.Deals.deal_id == deal_id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        deals_deleted = record_to_delete.to_dict()
    else:
        deals_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"deals_deleted": deals_deleted},
    }
    return res


async def get_deal_products(db: Session):

    query = db.query(models.DealProducts)

    deal_products_all = query.all()
    deal_products_all = (
        [new_data.to_dict() for new_data in deal_products_all]
        if deal_products_all
        else deal_products_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"deal_products_all": deal_products_all},
    }
    return res


async def delete_products_product_id(db: Session, product_id: int):

    query = db.query(models.Products)
    query = query.filter(and_(models.Products.product_id == product_id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        products_deleted = record_to_delete.to_dict()
    else:
        products_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"products_deleted": products_deleted},
    }
    return res


async def delete_deal_products_deal_product_id(db: Session, deal_product_id: int):

    query = db.query(models.DealProducts)
    query = query.filter(and_(models.DealProducts.deal_product_id == deal_product_id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        deal_products_deleted = record_to_delete.to_dict()
    else:
        deal_products_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"deal_products_deleted": deal_products_deleted},
    }
    return res


async def post_companies_copy(db: Session, raw_data: schemas.PostCompaniesCopy):
    name: str = raw_data.name
    address: str = raw_data.address
    industry: str = raw_data.industry

    record_to_be_added = {"name": name, "address": address, "industry": industry}
    new_companies = models.Companies(**record_to_be_added)
    db.add(new_companies)
    db.commit()
    db.refresh(new_companies)
    companies_inserted_record = new_companies.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"companies_inserted_record": companies_inserted_record},
    }
    return res
