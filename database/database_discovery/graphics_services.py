from database import models
import logging
from safrs import jsonapi_attr
from sqlalchemy.orm import relationship, remote, foreign
from functools import wraps # This convenience func preserves name and docstring
import decimal as decimal
from sqlalchemy import extract, func
from flask import request, jsonify
from safrs import jsonapi_rpc, SAFRSAPI
import safrs

"""
Graphics methods for database classes, created when: 
* `als genai create` contains prompts like: 'Graph Sales by Category', etc.
* `als add-graphics` --using the docs/graphics directory

Called by api/api_discovery/dashboard_services.py when admin app loaded

You typically do not alter this file - rebuilt on als genai--graphics.

"""

app_logger = logging.getLogger(__name__)


def add_method(cls):
  """
  Decorator to add method to class, e.g., db class group by query method

  Thanks to: https://mgarod.medium.com/dynamically-add-a-method-to-a-class-in-python-c49204b85bd6
  """
  def decorator(func):
    @wraps(func) 
    def wrapper(self, *args, **kwargs): 
      return func(*args, **kwargs)
    
    setattr(cls, func.__name__, wrapper)
    # Note we are not binding func, but wrapper which accepts self but does exactly the same as func
    return func # returning func means func can still be used normally
  return decorator

##############################
# generated services follow
##############################



@classmethod
@add_method(models.Product)
@jsonapi_rpc(http_methods=['GET', 'OPTIONS'])
def sales_by_product(*args, **kwargs):
    """        
    Complex query with multiple joins, for graphics, from 'Graph Sales by Category', etc.
    Test with Swagger.
    """
    if request.method == 'OPTIONS':
        return jsonify({ "result": "ok" })
        
    from database.models import Product, Item, Order
    db = safrs.DB
    session = db.session    # sqlalchemy.orm.scoping.scoped_session
    # Security.set_user_sa()  # an endpoint that requires no auth header (see also @bypass_security)

    # SQLAlchemy query
    query = (session.query(Product.name, func.sum(Item.amount)
            .label('TotalSales'))
            .join(Item, Product.id == Item.product_id)
            .filter(Order.date_shipped.is_not(None))
            .group_by(Product.name)
            .order_by(func.sum(Item.amount)
            .desc())) 
    # Execute query and fetch results
    results = query.all()
    from decimal import Decimal
    columns = ['Product' , 'Total Sales']
    results = [{columns[0]: row[0], columns[1]: round(float(row[1]), 2)} for row in results]
    title = 'Sales by Product'
    graph_type = 'Bar'.lower()
    json_results = {
        "results": results,
        "columns": columns,
        "title": title,
        "chart_type": graph_type,
        "xAxis": columns[0],
        "yAxis": columns[1],
    }
    
    return json_results 
@classmethod
@add_method(models.Customer)
@jsonapi_rpc(http_methods=['GET', 'OPTIONS'])
def sales_by_customer(*args, **kwargs):
    """        
    Complex query with multiple joins, for graphics, from 'Graph Sales by Category', etc.
    Test with Swagger.
    """
    if request.method == 'OPTIONS':
        return jsonify({ "result": "ok" })
        
    from database.models import Customer, Order
    db = safrs.DB
    session = db.session    # sqlalchemy.orm.scoping.scoped_session
    # Security.set_user_sa()  # an endpoint that requires no auth header (see also @bypass_security)

    # SQLAlchemy query
    query = (session.query(Customer.name, func.sum(Order.amount_total)
            .label('TotalCustomerSales'))
            .join(Order, Customer.id == Order.customer_id)
            .filter(Order.date_shipped.is_not(None))
            .group_by(Customer.name)
            .order_by(func.sum(Order.amount_total)
            .desc())) 
    # Execute query and fetch results
    results = query.all()
    from decimal import Decimal
    columns = ['Customer' , 'Total Sales']
    results = [{columns[0]: row[0], columns[1]: round(float(row[1]), 2)} for row in results]
    title = 'Sales by Customer'
    graph_type = 'Bar'.lower()
    json_results = {
        "results": results,
        "columns": columns,
        "title": title,
        "chart_type": graph_type,
        "xAxis": columns[0],
        "yAxis": columns[1],
    }
    
    return json_results 