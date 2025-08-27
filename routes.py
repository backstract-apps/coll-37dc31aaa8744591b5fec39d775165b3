from fastapi import APIRouter, Request, Depends, HTTPException, UploadFile,Query, Form
from sqlalchemy.orm import Session
from typing import List,Annotated
import service, models, schemas
from fastapi import Query
from database import SessionLocal, engine

models.Base.metadata.create_all(bind=engine)

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.get('/products/')
async def get_products(db: Session = Depends(get_db)):
    try:
        return await service.get_products(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/products/product_id')
async def get_products_product_id(product_id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_products_product_id(db, product_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/products/')
async def post_products(raw_data: schemas.PostProducts, db: Session = Depends(get_db)):
    try:
        return await service.post_products(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/products/product_id/')
async def put_products_product_id(raw_data: schemas.PutProductsProductId, db: Session = Depends(get_db)):
    try:
        return await service.put_products_product_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/contacts/contact_id')
async def get_contacts_contact_id(contact_id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_contacts_contact_id(db, contact_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/contacts/contact_id/')
async def put_contacts_contact_id(raw_data: schemas.PutContactsContactId, db: Session = Depends(get_db)):
    try:
        return await service.put_contacts_contact_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/companies/')
async def post_companies(raw_data: schemas.PostCompanies, db: Session = Depends(get_db)):
    try:
        return await service.post_companies(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/companies/company_id')
async def delete_companies_company_id(company_id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_companies_company_id(db, company_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/companies/')
async def get_companies(db: Session = Depends(get_db)):
    try:
        return await service.get_companies(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/companies/company_id/')
async def put_companies_company_id(raw_data: schemas.PutCompaniesCompanyId, db: Session = Depends(get_db)):
    try:
        return await service.put_companies_company_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/interactions/interaction_id')
async def get_interactions_interaction_id(interaction_id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_interactions_interaction_id(db, interaction_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/companies/company_id')
async def get_companies_company_id(company_id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_companies_company_id(db, company_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/deals/deal_id')
async def get_deals_deal_id(deal_id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_deals_deal_id(db, deal_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/deals/')
async def post_deals(raw_data: schemas.PostDeals, db: Session = Depends(get_db)):
    try:
        return await service.post_deals(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/deals/deal_id/')
async def put_deals_deal_id(raw_data: schemas.PutDealsDealId, db: Session = Depends(get_db)):
    try:
        return await service.put_deals_deal_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/contacts/contact_id')
async def delete_contacts_contact_id(contact_id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_contacts_contact_id(db, contact_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/interactions/')
async def get_interactions(db: Session = Depends(get_db)):
    try:
        return await service.get_interactions(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/deal_products/deal_product_id')
async def get_deal_products_deal_product_id(deal_product_id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_deal_products_deal_product_id(db, deal_product_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/contacts/')
async def get_contacts(db: Session = Depends(get_db)):
    try:
        return await service.get_contacts(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/contacts/')
async def post_contacts(raw_data: schemas.PostContacts, db: Session = Depends(get_db)):
    try:
        return await service.post_contacts(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/employees/')
async def get_employees(db: Session = Depends(get_db)):
    try:
        return await service.get_employees(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/employees/')
async def post_employees(raw_data: schemas.PostEmployees, db: Session = Depends(get_db)):
    try:
        return await service.post_employees(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/employees/employee_id/')
async def put_employees_employee_id(raw_data: schemas.PutEmployeesEmployeeId, db: Session = Depends(get_db)):
    try:
        return await service.put_employees_employee_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/employees/employee_id')
async def delete_employees_employee_id(employee_id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_employees_employee_id(db, employee_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/deals/')
async def get_deals(db: Session = Depends(get_db)):
    try:
        return await service.get_deals(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/employees/employee_id')
async def get_employees_employee_id(employee_id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_employees_employee_id(db, employee_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/deal_products/')
async def post_deal_products(raw_data: schemas.PostDealProducts, db: Session = Depends(get_db)):
    try:
        return await service.post_deal_products(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/deal_products/deal_product_id/')
async def put_deal_products_deal_product_id(raw_data: schemas.PutDealProductsDealProductId, db: Session = Depends(get_db)):
    try:
        return await service.put_deal_products_deal_product_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/interactions/')
async def post_interactions(raw_data: schemas.PostInteractions, db: Session = Depends(get_db)):
    try:
        return await service.post_interactions(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/interactions/interaction_id/')
async def put_interactions_interaction_id(raw_data: schemas.PutInteractionsInteractionId, db: Session = Depends(get_db)):
    try:
        return await service.put_interactions_interaction_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/interactions/interaction_id')
async def delete_interactions_interaction_id(interaction_id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_interactions_interaction_id(db, interaction_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/deals/deal_id')
async def delete_deals_deal_id(deal_id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_deals_deal_id(db, deal_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/deal_products/')
async def get_deal_products(db: Session = Depends(get_db)):
    try:
        return await service.get_deal_products(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/products/product_id')
async def delete_products_product_id(product_id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_products_product_id(db, product_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/deal_products/deal_product_id')
async def delete_deal_products_deal_product_id(deal_product_id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_deal_products_deal_product_id(db, deal_product_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/companies_copy')
async def post_companies_copy(raw_data: schemas.PostCompaniesCopy, db: Session = Depends(get_db)):
    try:
        return await service.post_companies_copy(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

