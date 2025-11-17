from typing import Dict
from src.llm.prompts import EA_SYSTEM_PROMPT, EA_TASK_PROMPT
from src.templates.togaf_sections import (
    architecture_vision_template, business_architecture_template,
    information_systems_architecture_template, technology_architecture_template,
    opportunities_and_solutions_template, migration_plan_template,
    governance_and_change_template, requirements_traceability_template
)

class EnterpriseArchitectAgent:
    def __init__(self, llm):
        self.llm = llm
        self.system_prompt = EA_SYSTEM_PROMPT

    def _normalize_ctx(self, charter: Dict):
        return {
            "title": charter.get("title", "Architecture Initiative"),
            "horizon": charter.get("delimiters", {}).get("horizon", "12 months"),
            "business_drivers": charter.get("business_drivers", []),
            "budget": next((c for c in charter.get("constraints", []) if c.lower().startswith("budget")), "Budget: TBD"),
            "compliance": ["GDPR", "PCI-DSS"],
            "regions": charter.get("regions", ["Global"]),
            "stakeholders": charter.get("stakeholders", []),
            "nfrs": charter.get("non_functional_requirements", []),
        }

    def generate_documents(self, charter: Dict) -> Dict[str, str]:
        ctx = self._normalize_ctx(charter)
        parts = {
            "vision": architecture_vision_template(ctx),
            "business": business_architecture_template(ctx),
            "is": information_systems_architecture_template(ctx),
            "tech": technology_architecture_template(ctx),
            "ops_solutions": opportunities_and_solutions_template(ctx),
            "migration": migration_plan_template(ctx),
            "governance": governance_and_change_template(ctx),
            "reqs": requirements_traceability_template(ctx),
        }
        return parts
