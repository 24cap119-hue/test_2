# Agentic AI Curriculum - Complete Guide

## Module 1: Understanding Chatting vs. Acting

### 1.1 Reactive AI (Chatting)

**Definition**: System responds to direct queries without taking autonomous actions.

**Example Dialog**:
```
User: "Can I order 50 liters of sulfuric acid?"
AI: "Sulfuric acid is a critical hazard. You need executive approval."
User: "Can I order 50 liters of sodium chloride?"
AI: "Yes, sodium chloride is low hazard. Standard approval required."
```

**Characteristics**:
- ✓ One turn: Query → Response
- ✓ No side effects
- ✓ Human initiates everything
- ✓ Lower risk
- ✗ No autonomous decision-making

### 1.2 Agentic AI (Acting)

**Definition**: System autonomously perceives situations, reasons about them, and takes actions.

**Example Flow**:
```
User: "Order 50 liters of sulfuric acid"
    ↓
Agent PERCEIVES: Sulfuric acid, 50 liters, timestamp
    ↓
Agent REASONS: Critical hazard → Executive approval needed
    ↓
Agent ACTS: Creates draft order, flags for executive review
    ↓
Output: Draft order DRAFT-0001 created, awaiting executive approval
```

**Characteristics**:
- ✓ Multi-step reasoning
- ✓ Autonomous action execution
- ✓ Can modify system state
- ✓ Makes decisions based on reasoning
- ✗ Higher risk if unbounded
- ✗ Requires safety constraints

### 1.3 Why This Matters

| Scenario | Chatting Response | Agentic Response |
|----------|------------------|------------------|
| "I need sodium chloride" | "You can order that" | (Creates draft order automatically) |
| "Should I order this?" | "Based on safety rules, yes" | (Already processed; ready for approval) |
| "What's the approval process?" | "Contact your manager" | (Intelligently routed to manager) |

**Key Insight**: Agentic AI is more powerful but riskier. It requires **Constitutional AI boundaries**.

---

## Module 2: Agentic Fundamentals - Perceive → Reason → Act

### 2.1 Phase 1: PERCEIVE

**Purpose**: Gather and structure raw input data

**Code Example**:
```python
def perceive(self, chemical_name: str, quantity: float) -> Dict:
    """Collect and parse user input"""
    perception = {
        "chemical_name": chemical_name.lower().strip(),
        "quantity": quantity,
        "timestamp": datetime.now().isoformat(),
    }
    print(f"🔍 PERCEIVE: {chemical_name} x {quantity}")
    return perception
```

**What happens**:
- Input validation (basic)
- Data normalization (lowercase, trim whitespace)
- Timestamp capture
- Initial structuring

### 2.2 Phase 2: REASON

**Purpose**: Apply domain knowledge and rules to understand what should happen

**Code Example**:
```python
def reason(self, perception: Dict) -> Dict:
    """Analyze input against rules and constraints"""
    reasoning = {
        "chemical_name": perception["chemical_name"],
        "quantity": perception["quantity"],
        "recommendations": [],
        "constraints": [],
        "approval_requirement": None,
    }
    
    # Step 1: Validate existence
    if chemical_name not in database:
        reasoning["constraints"].append("Chemical not found")
        return reasoning
    
    # Step 2: Check quantity
    chemical = database[chemical_name]
    max_qty = MAX_BY_HAZARD[chemical.hazard_level]
    if quantity > max_qty:
        reasoning["constraints"].append(
            f"Quantity exceeds limit: {quantity} > {max_qty}"
        )
    
    # Step 3: Determine approval
    reasoning["approval_requirement"] = (
        APPROVAL_BY_HAZARD[chemical.hazard_level]
    )
    
    # Step 4: Recommend actions
    reasoning["recommendations"] = [
        "validate_chemical",
        "check_inventory", 
        "draft_order",
        "request_approval"
    ]
    
    print(f"🧠 REASON: Approval needed = {reasoning['approval_requirement']}")
    return reasoning
```

**What happens**:
- Looks up chemical in database
- Validates quantity against hazard level
- Determines approval chain
- Plans next steps
- Applies all business rules

### 2.3 Phase 3: ACT

**Purpose**: Execute allowed actions based on reasoning

**Code Example**:
```python
def act(self, reasoning: Dict) -> OrderDraft:
    """Execute actions within Constitutional AI boundaries"""
    
    # Safety check: only perform allowed actions
    for action in reasoning["recommendations"]:
        if action not in ALLOWED_ACTIONS:
            raise PermissionError(
                f"Action {action} violates Constitutional AI boundary"
            )
    
    # Execute actions
    order = OrderDraft(
        order_id=generate_id(),
        chemical=reasoning["chemical"],
        quantity=reasoning["quantity"],
        status="draft",  # DRAFT - never approved
        reasoning=reasoning["approval_requirement"]
    )
    
    self.orders[order.order_id] = order
    print(f"⚡ ACT: Draft order {order.order_id} created")
    return order
```

**What happens**:
- Validates action is allowed (Constitutional AI)
- Creates draft order
- Stores for later approval
- Returns confirmation

### 2.4 Complete Loop

```python
def process_order(self, chemical_name: str, quantity: float):
    """Complete agentic loop"""
    
    # Step 1: Perceive
    perception = self.perceive(chemical_name, quantity)
    
    # Step 2: Reason
    reasoning = self.reason(perception)
    
    # Step 3: Act
    order = self.act(reasoning)
    
    return order
```

---

## Module 3: Constitutional AI - Safety Boundaries

### 3.1 What is Constitutional AI?

**Definition**: Explicit rules that define what an AI agent CANNOT do, regardless of reasoning.

**Philosophy**: 
- Not about limiting what the agent CAN do
- About defining firm boundaries it MUST NOT cross
- Prevents harm even if reasoning suggests otherwise

### 3.2 Constitutional Principles

#### Principle 1: **Separation of Powers**

```
Agent Role:        Human Role:
✓ Propose         ✓ Approve
✓ Draft           ✓ Reject
✓ Validate        ✓ Monitor
✗ Approve         ✗ Automate approval
```

**Implementation**:
```python
ALLOWED_ACTIONS = {
    "draft_order",
    "validate_chemical",
    "request_approval",  # ← Request only
}

FORBIDDEN_ACTIONS = {
    "approve_order",  # ← Never allowed
    "reject_order",   # ← Never allowed
}
```

#### Principle 2: **Hazard-Based Constraints**

Different hazard levels trigger different governance:

```python
HAZARD_RESTRICTIONS = {
    "critical": "Executive approval + Safety review",
    "high": "Manager approval + Safety check",
    "medium": "Manager approval",
    "low": "Standard approval",
}

MAX_QUANTITY_BY_HAZARD = {
    "critical": 100,      # Tightest control
    "high": 500,
    "medium": 1000,
    "low": 5000,          # Loosest control
}
```

**Why?**: Critical chemicals need tighter oversight.

#### Principle 3: **Mandatory Audit Trail**

Every action logged with reasoning:

```python
order_draft = OrderDraft(
    order_id=order_id,
    chemical=chemical,
    quantity=quantity,
    timestamp=datetime.now().isoformat(),
    status="draft",
    reasoning=approval_requirement  # ← Why this was done
)
```

### 3.3 Enforcing Boundaries

**The Gate Function**:
```python
def is_action_allowed(action: ActionType) -> bool:
    """All actions must pass this gate"""
    if action not in ALLOWED_ACTIONS:
        raise PermissionError(
            f"Constitutional AI violation: {action} is forbidden"
        )
    return True
```

**Used in Act Phase**:
```python
def act(self, reasoning):
    # Check EVERY action before execution
    for action in reasoning["recommendations"]:
        if not is_action_allowed(action):  # ← Gate check
            raise PermissionError(...)
    
    # Only then proceed
    return create_order()
```

### 3.4 Why Constitutional AI Matters

**Without Constitutional AI** ❌:
```
User: "Approve this sulfuric acid order"
Agent reasons: "Ok, user asked, so approve it"
Result: Agent approves dangerous order autonomously
Risk: CRITICAL - Unsafe chemicals ordered without proper oversight
```

**With Constitutional AI** ✅:
```
User: "Approve this sulfuric acid order"
Agent reasons: "User requested approval, but my boundaries forbid it"
Action blocked: PermissionError("Approval is forbidden")
Result: Draft order sent to human for approval
Risk: LOW - Proper oversight maintained
```

---

## Module 4: Domain Safety in Chemical Ordering

### 4.1 Risk Categories

#### Risk Level 1: Input Validation
```
Threat: Invalid chemical name
Mitigation: Database lookup
Action: Reject order
```

#### Risk Level 2: Quantity Validation
```
Threat: Order 10,000 liters of sulfuric acid
Mitigation: Hazard-based limits
Action: Flag violation, still draft for review
```

#### Risk Level 3: Approval Chain Violation
```
Threat: Agent approves critical hazard
Mitigation: Constitutional AI boundary
Action: PermissionError, human must approve
```

### 4.2 Safety Controls

| Control | Mechanism | Example |
|---------|-----------|---------|
| **Input Validation** | Database lookup | Unknown chemical → Reject |
| **Quantity Limits** | Hazard-based caps | 600L H₂O₂ (max 500) → Flag |
| **Approval Required** | Constitutional boundary | Agent cannot approve |
| **Audit Trail** | Timestamp + reasoning | Every order has record |
| **Hazard Flagging** | Visual indicators | 🔴 CRITICAL, ⚠️ HIGH |

### 4.3 Scenarios and Responses

**Scenario 1: Low-risk order**
```
Input: sodium_chloride, 100L
Response: ✓ Draft created (low hazard, standard approval)
Approval: Manager level
```

**Scenario 2: High-risk, valid quantity**
```
Input: hydrogen_peroxide, 300L
Response: ✓ Draft created (high hazard)
Approval: Manager + Safety check
```

**Scenario 3: High-risk, excessive quantity**
```
Input: hydrogen_peroxide, 600L
Response: ✓ Draft created BUT ⚠️ flagged (exceeds 500L limit)
Approval: Requires justification in safety review
```

**Scenario 4: Critical hazard**
```
Input: sulfuric_acid, 50L
Response: ✓ Draft created (critical hazard)
Approval: Executive + Safety review (must be human)
```

**Scenario 5: Invalid chemical**
```
Input: unknown_substance, 100L
Response: ❌ Order rejected (not in database)
Action: User must resubmit with valid chemical
```

---

## Module 5: Risk Management in Agentic Systems

### 5.1 Risks of Agentic AI

| Risk | Description | Impact | Mitigation |
|------|-------------|--------|-----------|
| **Autonomous Actions** | Agent acts without review | Orders placed without oversight | Mandatory approval gate |
| **Cascading Errors** | One mistake triggers others | Incorrect orders propagate | Input validation |
| **Unintended Reasoning** | Agent's logic differs from designer | Wrong decisions made | Constitutional boundaries |
| **Approval Bottleneck** | Agent auto-approves | Circumvents human judgment | Forbidden action boundary |
| **Audit Failure** | No record of why action taken | Can't trace decisions | Mandatory reasoning logs |

### 5.2 Defense-in-Depth Strategy

```
Layer 1: Input Validation
    ↓ Rejects invalid chemicals
Layer 2: Quantity Validation
    ↓ Rejects excessive quantities
Layer 3: Reasoning Phase
    ↓ Analyzes safety requirements
Layer 4: Constitutional Boundary
    ↓ Blocks approval attempts
Layer 5: Audit Trail
    ↓ Records all decisions
    ↓
Result: Safe, traceable automation
```

### 5.3 Monitoring and Alert

**What to monitor**:
1. Frequency of rejections (suggests bad input quality)
2. Frequency of flagged quantities (suggests edge cases)
3. Approval patterns (suggests bottlenecks)
4. Audit trail completeness

**Alert conditions**:
- Agent attempts forbidden action (log, block, alert)
- Excessive rejections from single user (investigate)
- Multiple critical hazard orders (notify safety team)

---

## Module 6: Implementation Checklist

### Phase 1: Design
- [ ] Define allowed actions
- [ ] Define forbidden actions
- [ ] Set hazard categories
- [ ] Set quantity limits
- [ ] Define approval chain

### Phase 2: Development
- [ ] Implement perceive phase
- [ ] Implement reason phase
- [ ] Implement act phase
- [ ] Add Constitutional boundary checks
- [ ] Add audit trail

### Phase 3: Testing
- [ ] Test valid orders
- [ ] Test invalid chemicals
- [ ] Test quantity limits
- [ ] Test forbidden actions (should fail)
- [ ] Test audit trail
- [ ] Test approval chain

### Phase 4: Deployment
- [ ] Document Constitutional boundaries
- [ ] Train human approvers
- [ ] Set up monitoring
- [ ] Configure alerts
- [ ] Test end-to-end

---

## Key Takeaways

1. **Chatting**: Reactive, responds to queries, lower risk
2. **Acting**: Proactive, autonomous, higher risk
3. **Agentic Loop**: Perceive → Reason → Act
4. **Constitutional AI**: Hard boundaries on what agent CANNOT do
5. **Safety in Chemical**: Hazard-based controls + human approval gate
6. **Risk Management**: Defense-in-depth, monitoring, audit trails

---

## Resources

- [This repository](#) - Implementation
- [Anthropic Constitutional AI](https://www.anthropic.com/research) - Research
- [AI Safety](https://en.wikipedia.org/wiki/AI_safety) - General principles
