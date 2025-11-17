import os
from typing import Dict

from src.llm.provider import LLMClient
from src.agents.enterprise_architect import EnterpriseArchitectAgent
from src.agents.solution_architect import SolutionArchitectAgent
from src.tools.renderers import write_md, compose_section
from src.tools.validators import (
    must_have_sections, must_have_codeblock,
    EA_REQUIRED, SA_REQUIRED
)
from src.llm.prompts import EA_SYSTEM_PROMPT, EA_TASK_PROMPT, SA_SYSTEM_PROMPT, SA_TASK_PROMPT


class Orchestrator:
    def __init__(self, config: Dict):
        self.config = config
        self.output_dir = config.get("io", {}).get("output_dir", "out")
        self.overwrite = config.get("io", {}).get("overwrite", True)
        self.validation = config.get("validation", {})
        self.generation = config.get("generation", {})
        self.llm = LLMClient(config=config)
        self.ea = EnterpriseArchitectAgent(llm=self.llm)
        self.sa = SolutionArchitectAgent(llm=self.llm)

    def _refine_text(self, system_prompt: str, task_prompt: str, draft: str, passes: int = 1) -> str:
        refined = draft
        for i in range(max(1, passes)):
            messages = [
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": task_prompt + "

Instructions:
- Preserve headings and section order.
- Keep outputs in Markdown only.
- Strengthen specificity, metrics, and traceability.
- Do NOT remove required sections or Mermaid blocks."},
                {"role": "user", "content": f"Draft (pass {i+1} input):
{refined}"}
            ]
            try:
                refined = self.llm.chat(messages)
            except Exception as ex:
                print(f"Refinement pass {i+1} failed: {ex}")
                return refined
        return refined

    def run(self, charter: Dict):
        # EA documents
        ea_docs = self.ea.generate_documents(charter)
        ea_assembled = compose_section(
            ea_docs["vision"],
            ea_docs["business"],
            ea_docs["is"],
            ea_docs["tech"],
            ea_docs["ops_solutions"],
            ea_docs["migration"],
            ea_docs["governance"],
            ea_docs["reqs"],
        )

        if self.validation.get("require_sections", True):
            assert must_have_sections(ea_assembled, EA_REQUIRED), "EA document missing required sections"

        write_md(os.path.join(self.output_dir, "01_Architecture_Vision.md"), ea_docs["vision"], self.overwrite)
        write_md(os.path.join(self.output_dir, "02_Business_Architecture.md"), ea_docs["business"], self.overwrite)
        write_md(os.path.join(self.output_dir, "03_Information_Systems_Architecture.md"), ea_docs["is"], self.overwrite)
        write_md(os.path.join(self.output_dir, "04_Technology_Architecture.md"), ea_docs["tech"], self.overwrite)
        write_md(os.path.join(self.output_dir, "05_Opportunities_and_Solutions.md"), ea_docs["ops_solutions"], self.overwrite)
        write_md(os.path.join(self.output_dir, "06_Migration_Plan.md"), ea_docs["migration"], self.overwrite)
        write_md(os.path.join(self.output_dir, "07_Governance_and_Change.md"), ea_docs["governance"], self.overwrite)
        write_md(os.path.join(self.output_dir, "08_Requirements_Traceability.md"), ea_docs["reqs"], self.overwrite)

        # SA documents
        sa_docs = self.sa.generate_documents(charter)
        sa_assembled = compose_section(
            sa_docs["overview"],
            sa_docs["diagrams"],
            sa_docs["security_quality"],
            sa_docs["appendices"]
        )

        if self.validation.get("require_sections", True):
            assert must_have_sections(sa_assembled, SA_REQUIRED), "SA document missing required sections"
        if self.validation.get("require_diagrams", True):
            assert must_have_codeblock(sa_docs["diagrams"], "mermaid"), "SA diagrams missing Mermaid code blocks"

        write_md(os.path.join(self.output_dir, "SA_Overview.md"), sa_docs["overview"], self.overwrite)
        write_md(os.path.join(self.output_dir, "SA_Diagrams.md"), sa_docs["diagrams"], self.overwrite)
        write_md(os.path.join(self.output_dir, "SA_Security_and_Quality.md"), sa_docs["security_quality"], self.overwrite)
        write_md(os.path.join(self.output_dir, "SA_Appendices.md"), sa_docs["appendices"], self.overwrite)

        # Optional refinement
        if self.generation.get("refine_with_llm", False):
            passes = int(self.generation.get("refinement_passes", 1))
            try:
                ea_refined = self._refine_text(EA_SYSTEM_PROMPT, EA_TASK_PROMPT, ea_assembled, passes=passes)
                write_md(os.path.join(self.output_dir, "EA_Refined.md"), ea_refined, self.overwrite)
            except Exception as ex:
                print(f"EA refinement skipped due to error: {ex}")
            try:
                sa_refined = self._refine_text(SA_SYSTEM_PROMPT, SA_TASK_PROMPT, sa_assembled, passes=passes)
                write_md(os.path.join(self.output_dir, "SA_Refined.md"), sa_refined, self.overwrite)
            except Exception as ex:
                print(f"SA refinement skipped due to error: {ex}")
