
import json
import urllib.request

OLLAMA_URL = "http://localhost:11434/api/generate"

MODEL = "hf.co/bartowski/Qwen2.5-3B-Instruct-GGUF:Q4_K_M"


def analyze_logs(diagnostics):

    prompt = f"""
You are a Kubernetes troubleshooting assistant.

Analyze the Kubernetes diagnostic information below.

IMPORTANT RULES:
- Use only the supplied evidence.
- Do not invent errors, packages, or memory problems.
- If information is missing, say it is unknown.
- Distinguish observed facts from possible causes.
- Give specific kubectl commands to investigate or fix the issue.
- Never claim that an issue is fixed unless evidence confirms it.

Provide this report:

1. POD STATUS
Explain the current pod state.

2. IDENTIFIED PROBLEM
Identify the actual error using the supplied evidence.

3. ROOT CAUSE
Explain the most likely cause and cite the evidence.
If the cause is uncertain, explain what needs checking.

4. RECOMMENDED COMMANDS
Provide relevant kubectl commands.

5. POSSIBLE FIX
Explain the appropriate fix.
Do not recommend destructive commands without explicit approval.

KUBERNETES DIAGNOSTICS:

{diagnostics}
"""

    payload = {
        "model": MODEL,
        "prompt": prompt,
        "stream": False,
        "options": {
            "temperature": 0.1,
            "num_predict": 500
        }
    }

    request = urllib.request.Request(
        OLLAMA_URL,
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json"}
    )

    try:
        with urllib.request.urlopen(request, timeout=180) as response:
            result = json.loads(response.read().decode("utf-8"))
            return result["response"]

    except Exception as error:
        return f"AI analysis failed: {error}"
