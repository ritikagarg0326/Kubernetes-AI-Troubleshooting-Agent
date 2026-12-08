
from kubernetes import client, config


def restart_deployment(namespace, deployment_name):
    config.load_kube_config(context="docker-desktop")

    apps = client.AppsV1Api()

    deployment = apps.read_namespaced_deployment(
        name=deployment_name,
        namespace=namespace
    )

    # Trigger a rolling restart
    if deployment.spec.template.metadata.annotations is None:
        deployment.spec.template.metadata.annotations = {}

    from datetime import datetime, timezone

    deployment.spec.template.metadata.annotations[
        "ai-sre-agent/restarted-at"
    ] = datetime.now(timezone.utc).isoformat()

    apps.patch_namespaced_deployment(
        name=deployment_name,
        namespace=namespace,
        body=deployment
    )

    return f"Restart initiated for deployment {deployment_name}"


def execute_remediation(action, namespace, resource):

    if action == "restart_deployment":
        return restart_deployment(namespace, resource)

    return "Action not allowed. No changes were made."
