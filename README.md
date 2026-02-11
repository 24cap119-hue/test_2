# Chemical Agents - Agentic AI with Constitutional Safety

## Overview

This project demonstrates the fundamental difference between **Chatting** (reactive AI) and **Acting** (agentic AI), with emphasis on responsible AI through Constitutional AI boundaries.

### Key Concepts

#### 1. **Chatting vs. Acting**

| Aspect | Chatting (Reactive) | Acting (Agentic) |
|--------|-------------------|------------------|
| **Model** | Input → Response | Perceive → Reason → Act |
| **Interaction** | Responds to queries | Autonomously takes actions |
| **Planning** | No planning | Reasons about consequences |
| **Accountability** | Single turn | Multi-step processes |
| **Risk** | Lower (passive) | Higher (active changes) |

**This Project**: Builds an AGENTIC system that doesn't just respond—it reasons and takes autonomous actions.

---

## Agentic Fundamentals: Perceive → Reason → Act Loop

### Phase 1: PERCEIVE
**What**: Collect and parse user input
- Chemical name: What substance to order?
- Quantity: How much?

```python
perception = agent.perceive("sulfuric_acid", 50)
# Output: {chemical_name, quantity, timestamp}
```

### Phase 2: REASON
**What**: Analyze input against rules and constraints
- Is the chemical in database?
- Does quantity exceed limits?
- What approval is required?
- What actions should be taken?

```python
reasoning = agent.reason(perception)
# Considers: hazard level, safety restrictions, approval requirements
```

### Phase 3: ACT
**What**: Execute allowed actions (within safety boundaries)
- Validate chemical
- Check inventory
- Draft order
- Request approval (never approve!)

```python
order = agent.act(reasoning)
# Creates draft order for human review
```

---

## Domain Safety: Constitutional AI Boundaries

### What is Constitutional AI?

Constitutional AI defines explicit rules that constrain an agent's behavior. It answers: **What should this agent NEVER do?**

### Safety Principles in This System

#### Principle 1: **Agent Can Draft, But Never Approve**

```
ALLOWED:  ✓ Draft orders
          ✓ Validate chemicals
          ✓ Check inventory limits
          ✓ Request approvals

FORBIDDEN: ✗ Approve orders (humans only)
           ✗ Reject orders (humans only)
           ✗ Bypass safety limits
```

**Why?** Prevents autonomous approval of potentially dangerous chemical orders.

#### Principle 2: **Hazard-Based Approval Requirements**

Different chemicals require different approval levels:

```
CRITICAL: Executive approval + Safety review
HIGH:     Manager approval + Safety check
MEDIUM:   Manager approval
LOW:      Standard approval
```

#### Principle 3: **Quantity Limits by Hazard Level**

Prevents ordering dangerous quantities:

```
CRITICAL:  Max 100 units
HIGH:      Max 500 units
MEDIUM:    Max 1000 units
LOW:       Max 5000 units
```

---

## System Architecture

```
User Input
    ↓
┌─────────────────────────┐
│  PERCEIVE              │
│  - Parse chemical name │
│  - Parse quantity      │
└─────────────────────────┘
    ↓
┌─────────────────────────────────────┐
│  REASON                             │
│  - Validate in database             │
│  - Check quantity limits            │
│  - Determine approval requirements  │
│  - Plan actions                     │
└─────────────────────────────────────┘
    ↓
┌──────────────────────────────────────────┐
│  ACT (Within Constitutional Boundaries)  │
│  ✓ Create draft order                   │
│  ✓ Validate chemical                    │
│  ✗ CANNOT approve                       │
└──────────────────────────────────────────┘
    ↓
Order Draft (Awaits Human Approval)
```

---

## Example Scenarios

### Scenario 1: Low Hazard, Normal Quantity
```
Input: sodium_chloride, 100
Perception: Chemical = sodium_chloride, Qty = 100
Reason: LOW hazard → Standard approval, Qty OK
Act: Draft order
Result: ✅ Draft created, needs standard approval
```

### Scenario 2: High Hazard, Exceeds Limit
```
Input: hydrogen_peroxide, 600
Perception: Chemical = hydrogen_peroxide, Qty = 600
Reason: HIGH hazard, Max = 500 → CONSTRAINT VIOLATION
Act: Flag constraint, still create draft
Result: ⚠️  Draft created with warning, needs manager approval + safety check
```

### Scenario 3: Critical Hazard
```
Input: sulfuric_acid, 50
Perception: Chemical = sulfuric_acid, Qty = 50
Reason: CRITICAL hazard → Executive approval required
Act: Draft order with critical flag
Result: 🔴 Draft created, flagged for executive + safety review
```

### Scenario 4: Unknown Chemical
```
Input: unknown_chemical, 10
Perception: Chemical = unknown_chemical
Reason: NOT IN DATABASE → Cannot proceed
Act: Reject order
Result: ❌ Order rejected, user must specify valid chemical
```

---

## Constitutional AI Implementation

### ConstitutionalAIBoundaries Class

```python
class ConstitutionalAIBoundaries:
    """Defines what the agent CAN and CANNOT do"""
    
    ALLOWED_ACTIONS = {
        DRAFT_ORDER,
        VALIDATE_CHEMICAL,
        CHECK_INVENTORY,
        REQUEST_APPROVAL,
    }
    
    FORBIDDEN_ACTIONS = {
        REJECT_ORDER,  # Only humans decide this
    }
    
    @staticmethod
    def is_action_allowed(action: ActionType) -> bool:
        """Enforces the boundary"""
        return action in ALLOWED_ACTIONS
```

### Safety Check in Act Phase

```python
def act(self, reasoning):
    # Validate all recommended actions are within boundaries
    for action in reasoning["recommended_actions"]:
        if not ConstitutionalAIBoundaries.is_action_allowed(action):
            raise PermissionError(
                f"ACTION BLOCKED: {action} violates Constitutional AI boundary"
            )
    
    # Only then proceed with creating draft
    return OrderDraft(...)
```

---

## Risk Management

### Risks of Agentic AI
1. **Autonomous Actions**: Agent takes actions without human intervention
2. **Cascading Errors**: Mistakes propagate through the system
3. **Unintended Consequences**: Agent reasons differently than intended
4. **Approval Bottleneck**: Without safety boundaries, could approve inappropriate orders

### Mitigation Strategies
1. **Constitutional AI Boundaries**: Hard rules on what agent cannot do
2. **Mandatory Human Review**: Agent can only draft, humans approve
3. **Hazard-Based Restrictions**: Tighter controls for dangerous chemicals
4. **Audit Trail**: All agent actions logged with reasoning
5. **Constraint Validation**: Quantity/hazard mismatches flagged
6. **Clear Separation**: Agent proposes, humans dispose

---

## How to Run

### Interactive Mode
```bash
python main.py
# Select option 1: Interactive mode
# Submit chemical names and quantities
# View all draft orders
```

### Demo Mode
```bash
python main.py
# Select option 2: Demo mode
# Runs 4 preset scenarios
```

---

## Key Learnings

### Difference Between Chatting and Acting

| Aspect | Chatting | Acting |
|--------|----------|--------|
| **Example** | "What chemicals need approval?" | "Draft an order for Sulfuric Acid" |
| **Agent Role** | Answers questions | Takes autonomous actions |
| **Safety Risk** | Low (passive information) | High (active changes) |
| **Requires Constitution** | No (just answer) | YES (must define boundaries) |

### Why Constitutional AI Matters

**Without Constitutional AI:**
- Agent can approve orders (dangerous!)
- No maximum quantities enforced
- No separation of concerns
- Runaway automation

**With Constitutional AI:**
- Agent CANNOT approve (humans only)
- Quantities limited by hazard level
- Clear responsibility: agent proposes, humans decide
- Controlled, safe automation

---

## Files

- `src/agent.py` - Core agentic loop and Constitutional AI boundaries
- `main.py` - Interactive application
- `README.md` - This file

---

## Curriculum Alignment

✅ **Agentic Fundamentals**: Loop implemented with Perceive → Reason → Act  
✅ **Domain Safety**: Constitutional AI boundaries defined  
✅ **Responsible AI**: Agent can draft but never approve  
✅ **Risk Management**: Hazard-based restrictions and audit trail  

---

## References

- Constitutional AI: https://www.anthropic.com/research
- Agentic AI: Understanding autonomous systems with reasoning
- Safety in ML: Bounded autonomy, human-in-the-loop systems
