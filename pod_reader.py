
from k8s_client import connect_cluster


def get_pods(namespace):
    v1 = connect_cluster()

    if v1 is None:
        return []

    pods = v1.list_namespaced_pod(namespace=namespace)

    print(f"\nPods in namespace: {namespace}\n")

    for pod in pods.items:
        print(
            f"Name: {pod.metadata.name} | "
            f"Status: {pod.status.phase}"
        )

    return pods.items


if __name__ == "__main__":
    namespace = input("Enter Kubernetes namespace: ")
    get_pods(namespace)
