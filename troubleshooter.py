
from kubernetes import client, config
from ai_analyzer import analyze_logs


def collect_diagnostics(namespace, pod_name):
    config.load_kube_config()
    v1 = client.CoreV1Api()

    report = []

    # 1. Fetch pod details
    pod = v1.read_namespaced_pod(
        name=pod_name,
        namespace=namespace
    )

    report.append("=== POD INFORMATION ===")
    report.append(f"Name: {pod.metadata.name}")
    report.append(f"Namespace: {namespace}")
    report.append(f"Phase: {pod.status.phase}")
    report.append(f"Node: {pod.spec.node_name}")
    report.append(f"Pod IP: {pod.status.pod_ip}")

    # 2. Fetch pod conditions
    report.append("\n=== POD CONDITIONS ===")

    for condition in pod.status.conditions or []:
        report.append(
            f"Type: {condition.type}, "
            f"Status: {condition.status}, "
            f"Reason: {condition.reason}, "
            f"Message: {condition.message}"
        )

    # 3. Fetch container states
    report.append("\n=== CONTAINER STATES ===")

    statuses = pod.status.container_statuses or []

    for status in statuses:
        report.append(f"\nContainer: {status.name}")
        report.append(f"Ready: {status.ready}")
        report.append(f"Restart count: {status.restart_count}")

        if status.state.waiting:
            report.append(
                f"Waiting reason: {status.state.waiting.reason}"
            )
            report.append(
                f"Waiting message: {status.state.waiting.message}"
            )

        if status.state.terminated:
            report.append(
                f"Termination reason: {status.state.terminated.reason}"
            )
            report.append(
                f"Exit code: {status.state.terminated.exit_code}"
            )
            report.append(
                f"Termination message: {status.state.terminated.message}"
            )

    # 4. Fetch Kubernetes events
    report.append("\n=== KUBERNETES EVENTS ===")

    events = v1.list_namespaced_event(
        namespace=namespace,
        field_selector=f"involvedObject.name={pod_name}"
    )

    if not events.items:
        report.append("No events found.")

    for event in events.items:
        report.append(
            f"Type: {event.type}, "
            f"Reason: {event.reason}, "
            f"Message: {event.message}, "
            f"Count: {event.count}"
        )

    # 5. Fetch PVC information
    report.append("\n=== STORAGE INFORMATION ===")

    for volume in pod.spec.volumes or []:
        if volume.persistent_volume_claim:
            claim_name = volume.persistent_volume_claim.claim_name

            try:
                pvc = v1.read_namespaced_persistent_volume_claim(
                    name=claim_name,
                    namespace=namespace
                )

                report.append(
                    f"PVC: {claim_name}, "
                    f"Status: {pvc.status.phase}"
                )

            except Exception as error:
                report.append(f"PVC {claim_name}: {error}")

    # 6. Fetch logs if available
    report.append("\n=== CONTAINER LOGS ===")

    for container in pod.spec.containers:
        report.append(f"\nContainer: {container.name}")

        try:
            logs = v1.read_namespaced_pod_log(
                name=pod_name,
                namespace=namespace,
                container=container.name,
                tail_lines=60
            )

            report.append(logs if logs else "No current logs available.")

        except Exception as error:
            report.append(f"Current logs unavailable: {error}")

        # Fetch previous logs after a container restart
        container_status = next(
            (s for s in statuses if s.name == container.name),
            None
        )

        if container_status and container_status.restart_count > 0:
            try:
                previous_logs = v1.read_namespaced_pod_log(
                    name=pod_name,
                    namespace=namespace,
                    container=container.name,
                    previous=True,
                    tail_lines=60
                )

                report.append("\nPrevious container logs:")
                report.append(previous_logs or "No previous logs available.")

            except Exception as error:
                report.append(f"Previous logs unavailable: {error}")

    return "\n".join(report)


def troubleshoot(namespace, pod_name):
    try:
        print("\nCollecting Kubernetes diagnostics...")

        diagnostics = collect_diagnostics(namespace, pod_name)

        print("\nDiagnostics collected successfully.")
        print("\nSending diagnostic information to Ollama...\n")

        analysis = analyze_logs(diagnostics)

        return analysis

    except Exception as error:
        return f"Troubleshooting failed: {error}"


if __name__ == "__main__":
    namespace = input("Enter namespace: ").strip()
    pod_name = input("Enter pod name: ").strip()

    result = troubleshoot(namespace, pod_name)

    print("\n========== AI TROUBLESHOOTING REPORT ==========\n")
    print(result)
