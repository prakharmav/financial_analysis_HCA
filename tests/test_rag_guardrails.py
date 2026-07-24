import pytest
from rag_engine import RAGEngine
from llm_narrative_guard import LLMNarrativeGuard

def test_rag_retrieval_and_refusal():
    rag = RAGEngine()
    
    # Valid query
    res = rag.query("What drove 2024 revenue growth?")
    assert res['grounded'] is True
    assert len(res['citations']) > 0
    
    # Ungrounded query
    refused = rag.query("XYZ random ungrounded non-existent query 12345")
    assert refused['grounded'] is False
    assert "cannot answer" in refused['answer'].lower()

def test_numerical_guardrail():
    verified_metrics = {'revenue': 19150.0, 'ebitda': 4080.0}
    
    # Valid text
    valid_text = "Revenue was $19150.0M and EBITDA was $4080.0M in 2024."
    res = LLMNarrativeGuard.validate_numerical_claims(valid_text, verified_metrics)
    assert res['passed'] is True
