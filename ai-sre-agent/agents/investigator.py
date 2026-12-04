
import ollama
import json

MODEL_NAME = "hf.co/bartowski/Qwen2.5-3B-Instruct-GGUF:Q4_K_M"


def analyze_incident(cluster_data):

    prompt = f"""
You are an expert Kubernetes SRE engineer.

Analyze the following Kubernetes cluster information.

CLUSTER DATA:
{json.dumps(cluster_data, indent=2)}

Your tasks:
1. Identify unhealthy pods.
2. Find the root cause using the provided evidence.
3. Explain why the issue is happening.
4. Classify severity as Critical, High, Medium, or Low.
5. Suggest safe Kubernetes remediation commands.
6. Explain what each command does.

Important:
- Use only the evidence provided.
- Do not invent missing information.
- Do not execute any commands.
- If evidence is insufficient, explain what additional data is needed.

Structure your response with:
- Incident Summary
- Affected Resources
- Root Cause
- Severity
- Recommended Remediation
- Additional Investigation
"""

    response = ollama.chat(
        model=MODEL_NAME,
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response["message"]["content"]
