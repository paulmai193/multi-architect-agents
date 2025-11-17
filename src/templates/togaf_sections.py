def architecture_vision_template(ctx):
    return f"""# Architecture Vision

## Executive Summary
- **Title:** {ctx['title']}
- **Horizon:** {ctx['horizon']}
- **Business Drivers:** {', '.join(ctx['business_drivers'])}

## Architecture Principles
- Maximize reuse
- Cloud-first, API-first, event-driven
- Security & privacy by design
- Observability as a first-class concern

## Stakeholders & Concerns
{format_stakeholders(ctx['stakeholders'])}

## Scope
- Regions: {', '.join(ctx['regions'])}
- In-scope capabilities: ecommerce, POS, OMS, customer 360, loyalty, analytics
- Out-of-scope: legacy back-office modernization (phase-aligned)

## Value & Outcomes
- Revenue +25% YoY, time-to-ship -30%, unified CX

## High-Level Target State
- Headless composable commerce, unified identity, centralized event backbone, modern data platform

"""

def business_architecture_template(ctx):
    return f"""# Business Architecture

## Capability Map (Level 1-2)
- Marketing, Commerce, Fulfillment, Customer, Analytics

## Value Streams
1. Discover -> Evaluate -> Purchase -> Fulfill -> Service -> Loyalty

## Business Processes (overview)
- Order-to-Cash, Returns, Campaign-to-Conversion

## Organization & RACI
{format_raci()}

## Policies & Constraints
- Budget: {ctx['budget']}
- Compliance: {', '.join(ctx['compliance'])}

"""

def information_systems_architecture_template(ctx):
    return f"""# Information Systems Architecture

## Application Services
- Product Catalog, Pricing, Cart, Checkout, Payments, OMS, Loyalty, Identity, Analytics

## Data Domains
- Product, Order, Customer, Inventory, Loyalty, Events

## Logical Data Model (excerpt)
```mermaid
classDiagram
  class Customer {
    +id: UUID
    +email: string
    +loyaltyId: string
  }
  class Order {
    +id: UUID
    +status: enum
    +total: money
  }
  Customer "1" --> "*" Order : places
```

## Integration
- Synchronous: REST/GraphQL
- Asynchronous: Event backbone (Kafka/PubSub), CDC where feasible

"""

def technology_architecture_template(ctx):
    return f"""# Technology Architecture

## Platform Choices
- Cloud: Managed Kubernetes, Serverless for edges
- Data: Lakehouse, Columnar warehouse
- Messaging: Kafka/PubSub, Schema registry
- API: Gateway + WAF, OAuth2/OIDC

## Environments
- Dev / Test / Staging / Prod, blue/green for critical paths

## Observability
- Traces, metrics, logs, SLOs, error budgets

"""

def opportunities_and_solutions_template(ctx):
    return f"""# Opportunities & Solutions

## Option Analysis
- Buy vs Build vs Compose: favor composable SaaS where it accelerates time-to-market

## Reference Architecture
- Commerce core + OMS + CDP + Event backbone + Data platform

## Solution Building Blocks (SBB) & Architecture Building Blocks (ABB)
- SBB: Managed Kafka, API Gateway, Auth, CI/CD
- ABB: Customer 360 domain, Order orchestration, Pricing

"""

def migration_plan_template(ctx):
    return f"""# Migration Plan (12 months, 3 waves)

## Waves
1. Wave 1 (Months 1-4): MVP ecommerce, identity, basic OMS
2. Wave 2 (Months 5-8): Loyalty, advanced OMS, analytics
3. Wave 3 (Months 9-12): POS integration, personalization

## Dependencies
- Identity before loyalty, catalog before pricing

## Cutover Strategy
- Strangler pattern, coexistence for POS

"""

def governance_and_change_template(ctx):
    return f"""# Implementation Governance & Architecture Change Management

## Governance
- Architecture Review Board (ARB)
- Design Authorities per domain
- Checkpoints at Define -> Design -> Build -> Run

## Change Management
- RFC workflow, impact analysis, traceability

"""

def requirements_traceability_template(ctx):
    rows = "
".join([f"| {i+1} | {r['name']} | {r.get('metric','')} | {r.get('status','Planned')} |" for i, r in enumerate(ctx['nfrs'])])
    return f"""# Requirements Management (Traceability)

| ID | Requirement | Metric | Status |
|----|-------------|--------|--------|
{rows}

"""

def format_stakeholders(stakeholders):
    lines = []
    for s in stakeholders:
        lines.append(f"- **{s['name']}** — concerns: {', '.join(s['concerns'])}")
    return "
".join(lines)

def format_raci():
    return """| Role | R | A | C | I |
|------|---|---|---|---|
| VP Digital | R | A | C | I |
| CISO |  | A | C | I |
| Domain Leads | R |  | C | I |
| Enterprise Architect |  | A | C | I |
| Solution Architect | R |  | C | I |
"""
