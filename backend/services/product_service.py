from fastapi import HTTPException
from sqlmodel import Session, select
from schemas.product import Product, ProductUpdate


def create_product(session: Session, product: Product):
    session.add(product)
    session.commit()
    session.refresh(product)
    return product


def get_products(session: Session, category: str | None = None, search: str | None = None):
    query = select(Product)
    if category:
        query = query.where(Product.category == category)
    if search:
        query = query.where(Product.name.contains(search))
    return session.exec(query).all()


def get_product_by_id(session: Session, product_id: int):
    product = session.get(Product, product_id)
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    return product


def update_product(session: Session, product_id: int, updated: ProductUpdate):
    product = get_product_by_id(session, product_id)
    for key, value in updated.model_dump(exclude_unset=True).items():
        setattr(product, key, value)
    session.add(product)
    session.commit()
    session.refresh(product)
    return product


def delete_product(session: Session, product_id: int):
    product = get_product_by_id(session, product_id)
    session.delete(product)
    session.commit()
    return {"message": "Product deleted"}