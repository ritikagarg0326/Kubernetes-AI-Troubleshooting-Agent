
from tools.cluster import (
    get_cluster_pods,
    get_pod_events,
    get_pod_logs
)

from agents.investigator import analyze_incident


def investigate_namespace(namespace):

    print(f"\nInvestigating namespace: {namespace}")

    # 1. Collect pods
    pods = get_cluster_pods(namespace)

    if isinstance(pods, dict) and "error" in pods:
        return f"Pod collection failed: {pods['error']}"

    # 2. Collect Kubernetes events
    events = get_pod_events(namespace)

    # 3. Collect logs from pods with restarts
    logs = {}

    for pod in pods:
        if pod["restarts"] > 0:
            logs[pod["name"]] = get_pod_logs(
                pod["name"],
                namespace,
                previous=True
            )

    # 4. Prepare incident data
    incident_data = {
        "namespace": namespace,
        "pods": pods,
        "events": events,
        "logs": logs
    }

    # 5. Send evidence to Qwen
    print("\nSending data to Qwen...")

    return analyze_incident(incident_data)


if __name__ == "__main__":

    namespace = input("Enter Kubernetes namespace: ").strip()

    diagnosis = investigate_namespace(namespace)

    print("\n========== AI SRE DIAGNOSIS ==========\n")
    print(diagnosis)
