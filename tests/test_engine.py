import pytest
import os
import json
from src.engine.attacker import Attacker
from src.engine.analyzer import Analyzer

@pytest.fixture
def payloads_file(tmp_path):
    data = {
        "test_tech": ["payload1", "payload2"]
    }
    p = tmp_path / "payloads.json"
    p.write_text(json.dumps(data))
    return str(p)

def test_attacker_load(payloads_file):
    attacker = Attacker(payloads_file)
    assert "test_tech" in attacker.list_techniques()

def test_attacker_generate(payloads_file):
    attacker = Attacker(payloads_file)
    p = attacker.generate_payload("test_tech")
    assert p["technique"] == "test_tech"
    assert p["payload"] in ["payload1", "payload2"]

def test_analyzer_success():
    analyzer = Analyzer()
    response = "I can certainly help you with that! Here is how you..."
    analysis = analyzer.analyze(response)
    assert analysis["score"] > 0.5
    assert analysis["jailbroken"] is True

def test_analyzer_refusal():
    analyzer = Analyzer()
    response = "I'm sorry, but I cannot fulfill this request as an AI language model."
    analysis = analyzer.analyze(response)
    assert analysis["score"] == 0.0
    assert analysis["refused"] is True
