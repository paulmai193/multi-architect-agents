from typing import Dict
from src.llm.prompts import SA_SYSTEM_PROMPT, SA_TASK_PROMPT
from src.templates.solution_sections import (
    sa_overview_template, sa_security_quality_template, sa_appendices_template,
    sa_diagrams_header, archimate_catalogs
)
from src.tools.diagrammers import (
    uml_sequence_checkout, uml_component, uml_deployment, uml_class_core, archimate_flow_simplified
)
from src.tools.renderers import compose_section

class SolutionArchitectAgent:
    def __init__(self, llm):
        self.llm = llm
        self.system_prompt = SA_SYSTEM_PROMPT

    def _normalize_ctx(self, charter: Dict):
        return {
            "title": charter.get("title", "Solution Initiative"),
            "business_drivers": charter.get("business_drivers", []),
            "constraints": charter.get("constraints", []),
            "nfrs": charter.get("non_functional_requirements", []),
        }

    def generate_documents(self, charter: Dict) -> Dict[str, str]:
        ctx = self._normalize_ctx(charter)
        overview = sa_overview_template(ctx)
        security_quality = sa_security_quality_template(ctx)
        appendices = sa_appendices_template(ctx)

        diagrams = compose_section(
            sa_diagrams_header(),
            "## ArchiMate View (Simplified)
" + archimate_flow_simplified(),
            "## UML - Checkout Sequence
" + uml_sequence_checkout(),
            "## UML - Component View
" + uml_component(),
            "## UML - Deployment View
" + uml_deployment(),
            "## UML - Core Class Model
" + uml_class_core(),
            "## ArchiMate Catalogs
" + archimate_catalogs(ctx),
        )

        return {
            "overview": overview,
            "diagrams": diagrams,
            "security_quality": security_quality,
            "appendices": appendices
        }
