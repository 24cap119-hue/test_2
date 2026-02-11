"""
Safety Boundaries - Constitutional AI
"""


class SafetyBoundary:
    """What agent CAN and CANNOT do"""
    
    # Agent can perform these actions
    CAN_DO = [
        "draft_order",
        "validate_chemical",
        "check_limits"
    ]
    
    # Agent CANNOT perform these actions
    CANNOT_DO = [
        "approve_order",
        "reject_order"
    ]
    
    @staticmethod
    def is_action_allowed(action):
        """Check if action is allowed"""
        if action in SafetyBoundary.CANNOT_DO:
            raise PermissionError(
                f"❌ SAFETY BOUNDARY: Agent cannot perform '{action}'"
            )
        return True
    
    @staticmethod
    def print_boundaries():
        """Print the boundaries"""
        print("\n🔐 SAFETY BOUNDARIES")
        print("─" * 50)
        print("✓ Agent CAN:")
        for action in SafetyBoundary.CAN_DO:
            print(f"  • {action}")
        print("\n✗ Agent CANNOT:")
        for action in SafetyBoundary.CANNOT_DO:
            print(f"  • {action}")
