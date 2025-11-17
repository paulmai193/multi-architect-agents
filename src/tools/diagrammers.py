def uml_sequence_checkout():
    return """```mermaid
sequenceDiagram
  participant U as User
  participant W as WebApp
  participant C as CartService
  participant P as PaymentGateway
  participant O as OMS

  U->>W: Place order
  W->>C: Checkout(cartId)
  C-->>W: OrderDraft
  W->>P: Authorize(amount, token)
  P-->>W: AuthOK(authId)
  W->>O: CreateOrder(draft, authId)
  O-->>W: OrderConfirmed(orderId)
  W-->>U: Confirmation(orderId)
```"""

def uml_component():
    return """```mermaid
graph LR
  subgraph Web
    A[Web Frontend]
  end
  subgraph Backend
    B[API Gateway]
    C[Commerce Service]
    D[Identity Service]
    E[OMS]
    F[Loyalty]
  end
  subgraph Infra
    G[(Kafka)]
    H[(DB)]
  end
  A-->B
  B-->C
  B-->D
  C-->|events|G
  E-->|events|G
  C-->H
  E-->H
```"""

def uml_deployment():
    return """```mermaid
graph TB
  subgraph Prod[Kubernetes - Prod]
    gw[API Gateway Pod]
    com[Commerce Pod]
    oms[OMS Pod]
    idp[ID Service Pod]
    kafka[(Kafka Cluster)]
    db[(Managed DB)]
  end
  gw-->com
  gw-->idp
  com-->kafka
  oms-->kafka
  com-->db
  oms-->db
```"""

def uml_class_core():
    return """```mermaid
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
```"""

def archimate_flow_simplified():
    return """```mermaid
flowchart LR
  classDef Business fill:#f6f9c9,stroke:#888;
  classDef Application fill:#c9e9ff,stroke:#888;
  classDef Technology fill:#e8d1ff,stroke:#888;

  B1[<<Business Process>> Order-to-Cash]:::Business
  A1[<<Application Component>> Commerce Service]:::Application
  A2[<<Application Component>> OMS]:::Application
  T1[<<Technology Service>> API Gateway]:::Technology
  T2[<<Technology Service>> Event Backbone]:::Technology

  B1 --> A1
  A1 --> T1
  A1 --> T2
  A1 --> A2
```"""
