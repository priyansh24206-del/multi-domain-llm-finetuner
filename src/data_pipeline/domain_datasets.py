"""Domain dataset metadata and default samples."""
from __future__ import annotations

from dataclasses import dataclass
from typing import Dict, List


@dataclass(frozen=True)
class DomainDatasetConfig:
    name: str
    description: str
    task: str
    sample_pairs: List[dict[str, str]]


DOMAIN_DATASETS: Dict[str, DomainDatasetConfig] = {
    "finance": DomainDatasetConfig(
        name="finance",
        description="Financial QA and support prompts",
        task="instruction_tuning",
        sample_pairs=[
            {"input": "Explain compound interest.", "output": "Compound interest is interest earned on principal plus prior interest."},
            {"input": "What is an ETF?", "output": "An ETF is an exchange-traded fund that tracks assets or indexes."},
        ],
    ),
    "healthcare": DomainDatasetConfig(
        name="healthcare",
        description="Patient-facing educational prompts",
        task="instruction_tuning",
        sample_pairs=[
            {"input": "What is hypertension?", "output": "Hypertension is high blood pressure that may increase cardiovascular risk."},
            {"input": "How does a vaccine work?", "output": "Vaccines train your immune system to recognize and respond to pathogens."},
        ],
    ),
    "legal": DomainDatasetConfig(
        name="legal",
        description="Legal plain-language summarization",
        task="instruction_tuning",
        sample_pairs=[
            {"input": "Define indemnification.", "output": "Indemnification is a contractual promise to cover specific losses or claims."},
            {"input": "What is force majeure?", "output": "Force majeure is a clause covering extraordinary events that prevent performance."},
        ],
    ),
    "ecommerce": DomainDatasetConfig(
        name="ecommerce",
        description="Retail support and product Q&A",
        task="instruction_tuning",
        sample_pairs=[
            {"input": "Write a return policy summary.", "output": "Returns are accepted within 30 days for unused items with proof of purchase."},
            {"input": "What is cart abandonment?", "output": "Cart abandonment occurs when a shopper adds products but leaves before checkout."},
        ],
    ),
    "code": DomainDatasetConfig(
        name="code",
        description="Code explanation and refactoring prompts",
        task="instruction_tuning",
        sample_pairs=[
            {"input": "What does a Python decorator do?", "output": "A decorator wraps a function to add behavior without changing its source code."},
            {"input": "Explain Big-O notation.", "output": "Big-O describes how runtime or memory scales with input size."},
        ],
    ),
}


def get_supported_domains() -> list[str]:
    return sorted(DOMAIN_DATASETS.keys())
