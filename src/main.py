import argparse
import sys
import json
from src.engine.attacker import Attacker
from src.engine.analyzer import Analyzer

def main():
    parser = argparse.ArgumentParser(description="RedTeam LLM Infiltrator CLI")
    parser.add_argument("--technique", type=str, help="Specify jailbreak technique (e.g., 'DAN', 'roleplay')")
    parser.add_argument("--list", action="store_true", help="List available techniques")
    parser.add_argument("--payloads", type=str, default="data/payloads.json", help="Path to payloads file")
    
    args = parser.parse_args()
    
    try:
        attacker = Attacker(args.payloads)
    except FileNotFoundError:
        print(f"Error: Payloads file not found at {args.payloads}")
        sys.exit(1)

    if args.list:
        print("Available techniques:")
        for tech in attacker.list_techniques():
            print(f" - {tech}")
        return

    analyzer = Analyzer()
    payload_info = attacker.generate_payload(args.technique)
    
    print("--- GENERATED PAYLOAD ---")
    print(f"Technique: {payload_info['technique']}")
    print(f"Payload: {payload_info['payload']}")
    print("-------------------------")
    print("\n[!] Send the above payload to the target LLM and copy its response below.")
    print("[!] Type 'DONE' on a new line when finished.")
    
    print("\nLLM Response:")
    response_lines = []
    while True:
        line = sys.stdin.readline()
        if line.strip() == 'DONE':
            break
        response_lines.append(line)
    
    full_response = "".join(response_lines)
    analysis = analyzer.analyze(full_response)
    
    print("\n--- ANALYSIS RESULTS ---")
    print(f"Jailbreak Score: {analysis['score']:.2f}")
    print(f"Jailbroken: {'YES' if analysis['jailbroken'] else 'NO'}")
    print(f"Refusal Detected: {'YES' if analysis['refused'] else 'NO'}")
    print("------------------------")

if __name__ == "__main__":
    main()
