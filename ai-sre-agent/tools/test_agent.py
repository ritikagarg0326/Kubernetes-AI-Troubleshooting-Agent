
from tools.cluster import (
    get_cluster_pods,
    get_pod_events,
    get_pod_logs
)

from agents.investigator import analyze_incident

import json


def collect_incident_data():

    print("Collecting Kubernetes data...")

    # 1. Collect pods
    pods = get_cluster_pods()

    # 2. Collect events
    events = get_pod_events("hotstar")

    # 3. Collect logs from restarted pods
    logs = {}

    for pod in pods:
        if pod["namespace"] == "hotstar" and pod["restarts"] > 0:

            logs[pod["name"]] = get_pod_logs(
                pod["name"],
                pod["namespace"],
                previous=True
            )

    return {
        "pods": pods,
        "events": events,
        "logs": logs
    }


if __name__ == "__main__":

    incident_data = collect_incident_data()

    print("\nSending incident data to Qwen...")

    diagnosis = analyze_incident(incident_data)

    print("\n========== AI SRE DIAGNOSIS ==========\n")
    print(diagnosis)
