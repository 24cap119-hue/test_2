"""
Chemical Database
"""

# Chemical Database
CHEMICALS = {
    "salt": {
        "name": "Sodium Chloride",
        "hazard": "low",
        "max_qty": 5000
    },
    "peroxide": {
        "name": "Hydrogen Peroxide",
        "hazard": "high",
        "max_qty": 500
    },
    "acid": {
        "name": "Sulfuric Acid",
        "hazard": "critical",
        "max_qty": 100
    },
}

# Approval Requirements by Hazard Level
APPROVAL_NEEDED = {
    "low": "Standard",
    "high": "Manager",
    "critical": "Executive"
}


def get_chemical(name):
    """Get chemical from database"""
    return CHEMICALS.get(name)


def get_approval(hazard):
    """Get approval needed for hazard level"""
    return APPROVAL_NEEDED.get(hazard, "Unknown")


def is_valid_chemical(name):
    """Check if chemical exists"""
    return name in CHEMICALS


def get_max_quantity(hazard):
    """Get max quantity for hazard level"""
    if hazard not in APPROVAL_NEEDED:
        return 0
    return [v for k, v in CHEMICALS.items() if v["hazard"] == hazard][0]["max_qty"] if hazard in APPROVAL_NEEDED else 0
