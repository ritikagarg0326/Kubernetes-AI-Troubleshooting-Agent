
import json
import urllib.request


OLLAMA_URL = "http://localhost:11434/api/generate"

MODEL = "hf.co/QuantFactory/SmolLM2-360M-Instruct-GGUF:Q4_K_M"


def analyze_logs(logs):

    prompt = f"""
You are a Kubernetes troubleshooting assistant.

Analyze these Kubernetes pod logs.

Identify:
1. The error or warning.
2. The possible root cause.
3. Recommended troubleshooting commands.
4. Possible solution.

Pod logs:
{logs}
"""

    payload = {
        "model": MODEL,
        "prompt": prompt,
        "stream": False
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


if __name__ == "__main__":

    sample_logs = """
    Error: database connection refused
    Container failed to connect to MySQL.
    CrashLoopBackOff
    """

    print(analyze_logs(sample_logs))
