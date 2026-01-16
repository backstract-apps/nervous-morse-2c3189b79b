from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Users(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    role: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    role: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Products(BaseModel):
    sku: Optional[str]=None
    name: Optional[str]=None
    unit_price: Optional[float]=None
    cas_number: Optional[str]=None
    purity_percent: Optional[float]=None


class ReadProducts(BaseModel):
    sku: Optional[str]=None
    name: Optional[str]=None
    unit_price: Optional[float]=None
    cas_number: Optional[str]=None
    purity_percent: Optional[float]=None
    class Config:
        from_attributes = True


class Inventory(BaseModel):
    product_id: int
    current_stock_level: Optional[int]=None
    batch_id: Optional[str]=None
    coa_document_url: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadInventory(BaseModel):
    product_id: int
    current_stock_level: Optional[int]=None
    batch_id: Optional[str]=None
    coa_document_url: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Orders(BaseModel):
    user_id: Optional[int]=None
    total_amount: Optional[float]=None
    status: Optional[str]=None
    tracking_number: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadOrders(BaseModel):
    user_id: Optional[int]=None
    total_amount: Optional[float]=None
    status: Optional[str]=None
    tracking_number: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class OrderItems(BaseModel):
    order_id: Optional[int]=None
    product_id: Optional[int]=None
    quantity: Optional[int]=None
    unit_price_at_purchase: Optional[float]=None
    created_at_dt: Optional[Any]=None


class ReadOrderItems(BaseModel):
    order_id: Optional[int]=None
    product_id: Optional[int]=None
    quantity: Optional[int]=None
    unit_price_at_purchase: Optional[float]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PostOrders(BaseModel):
    user_id: Optional[int]=None
    total_amount: Optional[Any]=None
    status: Optional[str]=None
    tracking_number: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutOrdersId(BaseModel):
    id: int = Field(...)
    user_id: Optional[int]=None
    total_amount: Optional[Any]=None
    status: Optional[str]=None
    tracking_number: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostInventory(BaseModel):
    product_id: int = Field(...)
    current_stock_level: Optional[int]=None
    batch_id: Optional[str]=None
    coa_document_url: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutInventoryProductId(BaseModel):
    product_id: int = Field(...)
    current_stock_level: Optional[int]=None
    batch_id: Optional[str]=None
    coa_document_url: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostProducts(BaseModel):
    sku: Optional[str]=None
    name: Optional[str]=None
    unit_price: Optional[Any]=None
    cas_number: Optional[str]=None
    purity_percent: Optional[Any]=None

    class Config:
        from_attributes = True



class PutProductsId(BaseModel):
    id: int = Field(...)
    sku: Optional[str]=None
    name: Optional[str]=None
    unit_price: Optional[Any]=None
    cas_number: Optional[str]=None
    purity_percent: Optional[Any]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: int = Field(...)
    email: Optional[str]=None
    password_hash: Optional[str]=None
    role: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostOrderItems(BaseModel):
    order_id: Optional[int]=None
    product_id: Optional[int]=None
    quantity: Optional[int]=None
    unit_price_at_purchase: Optional[Any]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutOrderItemsId(BaseModel):
    id: int = Field(...)
    order_id: Optional[int]=None
    product_id: Optional[int]=None
    quantity: Optional[int]=None
    unit_price_at_purchase: Optional[Any]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    role: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class DeleteOrdersIdQueryParams(BaseModel):
    """Query parameter validation for delete_orders_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteInventoryProductIdQueryParams(BaseModel):
    """Query parameter validation for delete_inventory_product_id"""
    product_id: Optional[int] = Field(None)

    class Config:
        populate_by_name = True


class GetProductsIdQueryParams(BaseModel):
    """Query parameter validation for get_products_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteProductsIdQueryParams(BaseModel):
    """Query parameter validation for delete_products_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteOrderItemsIdQueryParams(BaseModel):
    """Query parameter validation for delete_order_items_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetOrdersIdQueryParams(BaseModel):
    """Query parameter validation for get_orders_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetOrderItemsIdQueryParams(BaseModel):
    """Query parameter validation for get_order_items_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetInventoryProductIdQueryParams(BaseModel):
    """Query parameter validation for get_inventory_product_id"""
    product_id: Optional[int] = Field(None)

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
