
from kubernetes import client, config


def connect_cluster():
    try:
        config.load_kube_config()
        v1 = client.CoreV1Api()

        print("Successfully connected to Kubernetes!")

        namespaces = v1.list_namespace()

        print("\nAvailable namespaces:")
        for namespace in namespaces.items:
            print(namespace.metadata.name)

        return v1

    except Exception as error:
        print(f"Kubernetes connection failed: {error}")
        return None


if __name__ == "__main__":
    connect_cluster()
