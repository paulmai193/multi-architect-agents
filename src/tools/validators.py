def must_have_sections(md_text: str, required: list) -> bool:
    headers = [line.strip() for line in md_text.splitlines() if line.startswith("#")]
    return all(any(h.lower().startswith("# "+r.lower()) for h in headers) for r in required)

def must_have_codeblock(md_text: str, label: str) -> bool:
    return f"```{label}" in md_text

EA_REQUIRED = [
    "Architecture Vision",
    "Business Architecture",
    "Information Systems Architecture",
    "Technology Architecture",
    "Opportunities & Solutions",
    "Migration Plan",
    "Implementation Governance",
    "Requirements Management"
]

SA_REQUIRED = [
    "Solution Architecture Overview",
    "Security, Compliance & Quality",
    "Solution Architecture Diagrams"
]
