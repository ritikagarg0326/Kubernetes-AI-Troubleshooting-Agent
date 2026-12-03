
from kubernetes import client, config


def get_pod_logs(namespace, pod_name, container_name=None):
    try:
        config.load_kube_config()
        v1 = client.CoreV1Api()

        logs = v1.read_namespaced_pod_log(
            name=pod_name,
            namespace=namespace,
            container=container_name,
            tail_lines=100
        )

        return logs

    except Exception as error:
        return f"Error retrieving logs: {error}"


if __name__ == "__main__":
    namespace = input("Enter namespace: ")
    pod_name = input("Enter pod name: ")

    logs = get_pod_logs(namespace, pod_name)

    print("\n--- POD LOGS ---\n")
    print(logs)
