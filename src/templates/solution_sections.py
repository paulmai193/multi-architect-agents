def sa_overview_template(ctx):
    return f"""# Solution Architecture Overview

## Context
- Problem: {ctx['title']}
- Drivers: {', '.join(ctx['business_drivers'])}
- Constraints: {', '.join(ctx['constraints'])}

## Non-Functional Requirements (key)
{format_nfrs(ctx['nfrs'])}

## Solution Summary
- Composable commerce, unified identity, OMS, loyalty, analytics on event-driven backbone
"""

def sa_security_quality_template(ctx):
    return f"""# Security, Compliance & Quality

## Threat Model (STRIDE)
- Spoofing: enforce OIDC, mTLS internally
- Tampering: immutability in event logs, WORM policies
- Repudiation: audit trails, signed events
- Information Disclosure: encryption at-rest/in-transit, tokenization for PCI
- DoS: autoscaling, rate-limits, circuit breakers
- Elevation of Privilege: least-privilege, JIT access

## Compliance Mapping
- GDPR: data subject rights, minimization, DPO workflows
- PCI-DSS: network segmentation, vaulting, SAQ-D where applicable

## Quality
- SLOs, error budgets, automated quality gates in CI/CD
"""

def sa_appendices_template(ctx):
    return f"""# Appendices

## Assumptions
- Vendor SLAs meet availability targets
- Data residency allowed in target regions

## Decisions (ADR excerpt)
- ADR-001: Event backbone -> Kafka
- ADR-002: Auth -> Managed OIDC provider

## Glossary
- PDP: Product Detail Page
- CDP: Customer Data Platform
"""

def sa_diagrams_header():
    return "# Solution Architecture Diagrams
"

def archimate_catalogs(ctx):
    return f"""## ArchiMate Catalogs (Simplified)

### Motivation
| Driver | Goal | Outcome |
|--------|------|---------|
| Growth | +25% digital revenue | Increased repeat purchase |

### Strategy
| Capability | Resource | Course of Action |
|-----------|----------|------------------|
| Commerce | Product content | Headless & composable |

### Core Elements
| Layer | Element | Notes |
|------|---------|-------|
| Business | Customer Service | Omnichannel support |
| Application | Commerce Service | Cart, checkout |
| Technology | API Gateway | North-south control |
"""

def format_nfrs(nfrs):
    return "
".join([f"- **{n['name']}**: {n.get('metric','TBD')}" for n in nfrs])
