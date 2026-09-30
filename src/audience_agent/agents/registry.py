from .inventory import InventoryAgent
from .size import SizeAgent
from .duplicates import DuplicateAgent
from .change import SizeChangeAgent
from .create import CreateAgent
from .optimize import OptimizeAgent
from .buying_group import BuyingGroupAgent
AGENTS={"inventory":InventoryAgent(),"size":SizeAgent(),"duplicates":DuplicateAgent(),"size_change":SizeChangeAgent(),"create":CreateAgent(),"optimize":OptimizeAgent(),"buying_group":BuyingGroupAgent()}
