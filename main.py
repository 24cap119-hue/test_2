"""
Main Application - Interactive Chemical Agent Interface
Run from root directory: python main.py
"""

from simple_core import SimpleAgent
from simple_safety import SafetyBoundary


def print_header():
    """Print application header"""
    print("\n" + "="*70)
    print("🧪 CHEMICAL AGENTS - Agentic AI with Constitutional Safety")
    print("="*70)
    print("\nThis application demonstrates:")
    print("  ✓ Agentic AI: Perceive -> Reason -> Act loop")
    print("  ✓ Constitutional AI: Safety boundaries for responsible AI")
    print("  ✓ Domain Safety: Agent can DRAFT but never APPROVE orders")
    print("\n" + "="*70)


def print_available_chemicals():
    """Print available chemicals"""
    print("\n📦 Available Chemicals in Database:")
    print("  1. salt - Sodium Chloride (LOW hazard)")
    print("  2. peroxide - Hydrogen Peroxide (HIGH hazard)")
    print("  3. acid - Sulfuric Acid (CRITICAL hazard)")


def print_safety_rules():
    """Print Constitutional AI safety rules"""
    print("\n🔐 Constitutional AI Safety Rules:")
    boundary = SafetyBoundary()
    boundary.print_boundaries()


def format_order_display(order: dict):
    """Format order for display"""
    if not order:
        return "No order found"


def interactive_mode(agent: SimpleAgent):
    """Interactive mode - process orders from user input"""
    print("\n" + "="*70)
    print("🎯 INTERACTIVE MODE - Submit Chemical Orders")
    print("="*70)
    
    while True:
        print("\n" + "-"*70)
        print("Options:")
        print("  1. Submit new order")
        print("  2. View available chemicals")
        print("  3. View safety rules")
        print("  4. View all orders")
        print("  5. Exit")
        print("-"*70)
        
        choice = input("\nSelect option (1-5): ").strip()
        
        if choice == "1":
            print_available_chemicals()
            
            chemical_name = input("\nEnter chemical name (salt/peroxide/acid): ").strip()
            
            try:
                quantity = float(input("Enter quantity: "))
                if quantity <= 0:
                    print("❌ Quantity must be positive")
                    continue
            except ValueError:
                print("❌ Invalid quantity format")
                continue
            
            # Process through agentic loop
            result = agent.process_order(chemical_name, int(quantity))
            
            if result:
                print("\n📊 Order Summary:")
                print(f"✅ Draft order created: {result.order_id}")
                print(f"   Chemical: {result.chemical}")
                print(f"   Quantity: {result.quantity}")
                print(f"   Status: {result.status}")
                print(f"   Hazard: {result.hazard}")
        
        elif choice == "2":
            print_available_chemicals()
        
        elif choice == "3":
            print_safety_rules()
        
        elif choice == "4":
            print("\n📋 All Orders:")
            agent.show_orders()
        
        elif choice == "5":
            print("\n👋 Goodbye!")
            break
        
        else:
            print("❌ Invalid option")


def demo_mode(agent: SimpleAgent):
    """Demo mode - run preset examples"""
    print("\n" + "="*70)
    print("🎬 DEMO MODE - Preset Examples")
    print("="*70)
    
    examples = [
        ("salt", 100, "✅ Low hazard, standard quantity"),
        ("salt", 10000, "⚠️  Low hazard, exceeds threshold"),
        ("peroxide", 300, "⚠️  High hazard, requires manager approval"),
        ("acid", 50, "🔴 Critical hazard, requires executive approval"),
        ("unknown_chemical", 10, "❌ Chemical not in database"),
    ]
    
    print("\nRunning demo scenarios...\n")
    
    for chemical, qty, description in examples:
        print(f"\n📌 Scenario: {description}")
        print(f"   Ordering: {chemical} x {qty}")
        
        result = agent.process_order(chemical, qty)
        
        if result:
            print(f"\n   ✅ Draft Order Created: {result.order_id}")
            print(f"      Status: {result.status}")
            print(f"      Approval Required: {result.approval}")
        else:
            print(f"\n   ❌ Order processing failed")
    
    print("\n" + "="*70)
    print("✅ Demo completed - All draft orders await human approval")
    print("="*70)


def main():
    """Main entry point"""
    print_header()
    
    # Initialize agent
    agent = SimpleAgent()
    
    print("\n🚀 Application started")
    print("\nSelect mode:")
    print("  1. Interactive mode (submit orders manually)")
    print("  2. Demo mode (preset examples)")
    
    mode = input("\nSelect mode (1-2): ").strip()
    
    if mode == "1":
        interactive_mode(agent)
    elif mode == "2":
        demo_mode(agent)
    else:
        print("❌ Invalid mode selection")


if __name__ == "__main__":
    main()
