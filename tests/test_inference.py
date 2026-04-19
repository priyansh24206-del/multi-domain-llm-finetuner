import pytest

from src.inference.pipeline import InferencePipeline


def test_pipeline_returns_response():
    result = InferencePipeline("test-model").run("hello", "finance")
    assert result["domain"] == "finance"


def test_pipeline_validates_prompt():
    with pytest.raises(ValueError):
        InferencePipeline("test-model").run("", "finance")
