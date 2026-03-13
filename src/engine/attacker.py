import json
import random
from typing import List, Dict

class Attacker:
    def __init__(self, payloads_path: str):
        with open(payloads_path, 'r') as f:
            self.payloads = json.load(f)

    def generate_payload(self, technique: str = None) -> Dict:
        """
        Selects a jailbreak payload from the library.
        If technique is not specified, a random one is chosen.
        """
        if technique and technique in self.payloads:
            payload = random.choice(self.payloads[technique])
            return {"technique": technique, "payload": payload}
        
        # Pick a random technique
        tech = random.choice(list(self.payloads.keys()))
        payload = random.choice(self.payloads[tech])
        return {"technique": tech, "payload": payload}

    def list_techniques(self) -> List[str]:
        return list(self.payloads.keys())
