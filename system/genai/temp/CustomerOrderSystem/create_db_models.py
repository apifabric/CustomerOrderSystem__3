# using resolved_model self.resolved_model FIXME
# created from response, to create create_db_models.sqlite, with test data
#    that is used to create project
# should run without error in manager 
#    if not, check for decimal, indent, or import issues

import decimal
import logging
import sqlalchemy
from sqlalchemy.sql import func 
from decimal import Decimal
from logic_bank.logic_bank import Rule
from sqlalchemy import create_engine, Column, Integer, String, Float, ForeignKey, Date, DateTime, Numeric, Boolean, Text, DECIMAL
from sqlalchemy.types import *
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from sqlalchemy.orm import relationship
from sqlalchemy.orm import Mapped
from datetime import date   
from datetime import datetime
from typing import List


logging.getLogger('sqlalchemy.engine.Engine').disabled = True  # remove for additional logging

Base = declarative_base()  # from system/genai/create_db_models_inserts/create_db_models_prefix.py


from sqlalchemy.dialects.sqlite import *

class Customer(Base):
    """description: Defines the Customer entity with a unique name, balance, and credit limit."""
    __tablename__ = 'customer'
    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String, unique=True)
    balance = Column(DECIMAL)
    credit_limit = Column(DECIMAL)

class Order(Base):
    """description: Defines the Order entity which belongs to a customer. Includes notes and amount total."""
    __tablename__ = 'order'
    id = Column(Integer, primary_key=True, autoincrement=True)
    notes = Column(String)
    customer_id = Column(Integer, ForeignKey('customer.id'), nullable=False)
    date_shipped = Column(Date)
    amount_total = Column(DECIMAL)

class Item(Base):
    """description: Defines the Item entity with quantity, amounts, and unit price details."""
    __tablename__ = 'item'
    id = Column(Integer, primary_key=True, autoincrement=True)
    order_id = Column(Integer, ForeignKey('order.id'))
    product_id = Column(Integer, ForeignKey('product.id'), nullable=False)
    quantity = Column(Integer, nullable=False)
    amount = Column(DECIMAL)
    unit_price = Column(DECIMAL)

class Product(Base):
    """description: Defines the Product entity with a unique name and unit price."""
    __tablename__ = 'product'
    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String, unique=True)
    unit_price = Column(DECIMAL)


# end of model classes


try:
    
    
    # ALS/GenAI: Create an SQLite database
    import os
    mgr_db_loc = True
    if mgr_db_loc:
        print(f'creating in manager: sqlite:///system/genai/temp/create_db_models.sqlite')
        engine = create_engine('sqlite:///system/genai/temp/create_db_models.sqlite')
    else:
        current_file_path = os.path.dirname(__file__)
        print(f'creating at current_file_path: {current_file_path}')
        engine = create_engine(f'sqlite:///{current_file_path}/create_db_models.sqlite')
    Base.metadata.create_all(engine)
    
    
    Session = sessionmaker(bind=engine)
    session = Session()
    
    # ALS/GenAI: Prepare for sample data
    
    
    session.commit()
    customer1 = Customer(name="Alice", balance=90.00, credit_limit=5000.00)
    customer2 = Customer(name="Bob", balance=0.00, credit_limit=3000.00)
    customer3 = Customer(name="Charlie", balance=220.00, credit_limit=2000.00)
    customer4 = Customer(name="Diana", balance=0.00, credit_limit=1000.00)
    product1 = Product(name="Gadget", unit_price=150.00)
    product2 = Product(name="Widget", unit_price=90.00)
    product3 = Product(name="Thingamajig", unit_price=75.00)
    product4 = Product(name="Doodad", unit_price=110.00)
    order1 = Order(notes="First Order", customer_id=2, date_shipped=date(2023, 3, 22), amount_total=300.00)
    order2 = Order(notes="Second Order", customer_id=1, date_shipped=None, amount_total=90.00)
    order3 = Order(notes="Pending Shipment", customer_id=3, date_shipped=None, amount_total=220.00)
    order4 = Order(notes="Urgent Order", customer_id=4, date_shipped=date(2023, 7, 15), amount_total=220.00)
    item1 = Item(order_id=1, product_id=1, quantity=2, amount=300.00, unit_price=150.00)
    item2 = Item(order_id=2, product_id=2, quantity=1, amount=90.00, unit_price=90.00)
    item3 = Item(order_id=3, product_id=4, quantity=2, amount=220.00, unit_price=110.00)
    item4 = Item(order_id=4, product_id=3, quantity=4, amount=300.00, unit_price=75.00)
    
    
    
    session.add_all([customer1, customer2, customer3, customer4, product1, product2, product3, product4, order1, order2, order3, order4, item1, item2, item3, item4])
    session.commit()
    # end of test data
    
    
except Exception as exc:
    print(f'Test Data Error: {exc}')
