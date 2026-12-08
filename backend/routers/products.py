from fastapi import APIRouter, Depends
from sqlmodel import Session
from database.connection import get_session
from schemas.product import Product, ProductUpdate
from services import product_service

router = APIRouter(prefix="/products", tags=["Products"])


@router.post("/", status_code=201)
def create_product(product: Product, session: Session = Depends(get_session)):
    return product_service.create_product(session, product)


@router.get("/")
def get_products(
    category: str | None = None,
    search: str | None = None,
    session: Session = Depends(get_session)
):
    return product_service.get_products(session, category, search)


@router.get("/{product_id}")
def get_product(product_id: int, session: Session = Depends(get_session)):
    return product_service.get_product_by_id(session, product_id)


@router.patch("/{product_id}")
def update_product(
    product_id: int,
    updated: ProductUpdate,
    session: Session = Depends(get_session)
):
    return product_service.update_product(session, product_id, updated)


@router.delete("/{product_id}")
def delete_product(product_id: int, session: Session = Depends(get_session)):
    return product_service.delete_product(session, product_id)