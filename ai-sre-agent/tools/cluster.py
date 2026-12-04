
from kubernetes import client, config
from kubernetes.config.config_exception import ConfigException


def get_k8s_client():
    """Load Docker Desktop kubeconfig and return a Kubernetes API client."""
    config.load_kube_config(context="docker-desktop")
    return client.CoreV1Api()


def connect_cluster():
    try:
        v1 = get_k8s_client()
        nodes = v1.list_node()

        return {
            "connected": True,
            "node_count": len(nodes.items),
            "nodes": [node.metadata.name for node in nodes.items]
        }

    except Exception as exc:
        return {"connected": False, "error": str(exc)}


def get_cluster_pods(namespace=None):
    try:
        v1 = get_k8s_client()

        if namespace:
            pods = v1.list_namespaced_pod(namespace)
        else:
            pods = v1.list_pod_for_all_namespaces()

        results = []

        for pod in pods.items:
            results.append({
                "name": pod.metadata.name,
                "namespace": pod.metadata.namespace,
                "status": pod.status.phase,
                "node": pod.spec.node_name,
                "restarts": sum(
                    container.restart_count
                    for container in (pod.status.container_statuses or [])
                ),
                "ip": pod.status.pod_ip
            })

        return results

    except Exception as exc:
        return {"error": str(exc)}


def get_pod_events(namespace):
    v1 = get_k8s_client()
    events = v1.list_namespaced_event(namespace)

    return [
        {
            "pod": event.involved_object.name,
            "reason": event.reason,
            "message": event.message,
            "type": event.type,
            "count": event.count
        }
        for event in events.items
    ]


def get_pod_logs(pod_name, namespace, previous=False):
    try:
        v1 = get_k8s_client()

        return v1.read_namespaced_pod_log(
            name=pod_name,
            namespace=namespace,
            previous=previous,
            tail_lines=100
        )

    except Exception as exc:
        return f"Unable to fetch logs: {exc}"
