from cluster import connect_cluster, get_cluster_pods
from cluster import get_pod_events
print("Testing Kubernetes connection...")

result = connect_cluster()
print(result)

print("\nFetching pods...")
pods = get_cluster_pods()

for pod in pods:
    print(pod)
print("\nKubernetes Events:")
events = get_pod_events("hotstar")

for event in events:
    print(event)