
from kubernetes import client, config
from ai_analyzer import analyze_logs


def troubleshoot(namespace, pod_name):

    try:
        config.load_kube_config()
        v1 = client.CoreV1Api()

        print(f"\nCollecting logs from {pod_name}...")

        logs = v1.read_namespaced_pod_log(
            name=pod_name,
            namespace=namespace,
            tail_lines=100
        )

        if not logs.strip():
            return "No logs found for this pod."

        print("\nSending logs to AI for analysis...\n")

        analysis = analyze_logs(logs)

        return analysis

    except Exception as error:
        return f"Troubleshooting failed: {error}"


if __name__ == "__main__":

    namespace = input("Enter namespace: ")
    pod_name = input("Enter pod name: ")

    result = troubleshoot(namespace, pod_name)

    print("\n========== AI TROUBLESHOOTING REPORT ==========\n")
    print(result)
