

from simple_models import Order
from simple_database import (
    get_chemical, 
    get_approval, 
    is_valid_chemical, 
    CHEMICALS,
    APPROVAL_NEEDED
)
from simple_safety import SafetyBoundary


class SimpleAgent:
    """Simple chemical ordering agent"""
    
    def __init__(self):
        self.orders = []
        self.order_counter = 0
    
    def perceive(self, chemical, quantity):
        """
        PERCEIVE Phase: Listen to user input
        """
        print(f"\n1️⃣  PERCEIVE: Got input - {chemical}, {quantity}")
        return {
            "chemical": chemical,
            "quantity": quantity
        }
    
    def reason(self, perception):
        """
        REASON Phase: Apply rules and logic
        """
        print(f"2️⃣  REASON: Analyzing...")
        
        chemical = perception["chemical"]
        quantity = perception["quantity"]
        
        # Check if chemical exists
        if not is_valid_chemical(chemical):
            print(f"   ❌ Not in database")
            return {"valid": False}
        
        # Get chemical data
        chem_data = get_chemical(chemical)
        hazard = chem_data["hazard"]
        max_qty = chem_data["max_qty"]
        
        print(f"   ✓ Found: {chem_data['name']}")
        print(f"   - Hazard: {hazard}")
        print(f"   - Max qty: {max_qty}")
        
        # Check quantity
        if quantity > max_qty:
            print(f"   ⚠️  Quantity too high! Max={max_qty}")
            flag = "FLAGGED"
        else:
            print(f"   ✓ Quantity OK")
            flag = "OK"
        
        # Get approval
        approval = get_approval(hazard)
        print(f"   - Needs: {approval} approval")
        
        return {
            "valid": True,
            "chemical": chemical,
            "quantity": quantity,
            "hazard": hazard,
            "max_qty": max_qty,
            "approval": approval,
            "flag": flag
        }
    
    def act(self, reasoning):
        """
        ACT Phase: Create order (within safety boundaries)
        """
        if not reasoning["valid"]:
            return None
        
        print(f"3️⃣  ACT: Creating draft order...")
        
        # Safety check
        SafetyBoundary.is_action_allowed("draft_order")
        
        # Create order
        self.order_counter += 1
        order_id = f"DRAFT-{self.order_counter:03d}"
        
        order = Order(
            order_id=order_id,
            chemical=reasoning["chemical"],
            quantity=reasoning["quantity"],
            hazard=reasoning["hazard"],
            approval=reasoning["approval"],
            status=reasoning["flag"]
        )
        
        self.orders.append(order)
        
        print(f"   ✅ Order created: {order_id}")
        print(f"   - Status: {reasoning['flag']}")
        print(f"   - Waiting for: {reasoning['approval']} approval")
        
        return order
    
    def process_order(self, chemical, quantity):
        """
        Complete loop: Perceive -> Reason -> Act
        """
        print(f"\n{'='*50}")
        print(f"Processing: {chemical} x {quantity}")
        print(f"{'='*50}")
        
        # Phase 1: Perceive
        perception = self.perceive(chemical, quantity)
        
        # Phase 2: Reason
        reasoning = self.reason(perception)
        
        # Phase 3: Act
        if not reasoning.get("valid"):
            return None
        
        order = self.act(reasoning)
        
        print(f"{'='*50}")
        
        return order
    
    def show_orders(self):
        """Display all orders"""
        if not self.orders:
            print("No orders yet")
            return
        
        print(f"\n{'='*50}")
        print("ALL ORDERS")
        print(f"{'='*50}")
        
        for order in self.orders:
            status_icon = "✓" if order.status == "OK" else "⚠️"
            print(f"{status_icon} {order.order_id}: {order.chemical} x{order.quantity} ({order.hazard}) → {order.approval}")
    
    def get_order_count(self):
        """Get total orders"""
        return len(self.orders)
