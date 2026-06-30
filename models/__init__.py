from database import Base

# Import all models so they are registered with SQLAlchemy
from models.user import User
from models.role import Role
from models.restaurant import Restaurant
from models.category import Category
from models.customer import Customer
from models.restaurant_table import RestaurantTable
from models.menu_item import MenuItem
from models.order import Order
from models.order_item import OrderItem
from models.kitchen_order import KitchenOrder
from models.bill import Bill
from models.inventory import Inventory
from models.ingredient import Ingredient
from models.notification import Notification
from models.audit_log import AuditLog
from models.refresh_token import RefreshToken