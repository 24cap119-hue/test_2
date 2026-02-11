

from simple_core import SimpleAgent
from simple_safety import SafetyBoundary


def demo():
    """Run demo with test cases"""
    print("\n🤖 SIMPLE CHEMICAL AGENT DEMO\n")
    
    agent = SimpleAgent()
    
    # Test cases
    tests = [
        ("salt", 100, "✓ Low hazard, OK qty"),
        ("salt", 10000, "⚠️  Low hazard, TOO MUCH qty"),
        ("peroxide", 300, "✓ High hazard, OK qty"),
        ("acid", 50, "✓ Critical hazard, OK qty"),
        ("unknown", 10, "❌ Not in database"),
    ]
    
    for chemical, qty, desc in tests:
        print(f"\n📌 {desc}")
        agent.process_order(chemical, qty)
    
    # Show results
    agent.show_orders()
    
    # Show boundaries
    SafetyBoundary.print_boundaries()


if __name__ == "__main__":
    demo()
