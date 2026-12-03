
import streamlit as st
from troubleshooter import troubleshoot

st.set_page_config(
    page_title="KubePilot AI",
    page_icon=":)",
    layout="wide"
)

st.title(":) KubePilot AI")
st.caption("AI-powered Kubernetes Troubleshooting Assistant")

st.divider()

st.subheader("Connect to your Kubernetes workload")

namespace = st.text_input(
    "Kubernetes Namespace",
    value="hotstar",
    placeholder="Enter namespace"
)

pod_name = st.text_input(
    "Pod Name",
    placeholder="Enter pod name"
)

if st.button("🔍 Troubleshoot Pod", type="primary"):

    if not namespace.strip() or not pod_name.strip():
        st.warning("Please enter both namespace and pod name.")

    else:
        with st.spinner("Connecting to Kubernetes and collecting diagnostics..."):

            try:
                with st.spinner("Qwen is analyzing the Kubernetes diagnostics..."):
                    result = troubleshoot(
                        namespace.strip(),
                        pod_name.strip()
                    )

                st.success("Troubleshooting analysis completed!")

                st.subheader("AI Troubleshooting Report")
                st.markdown(result)

            except Exception as error:
                st.error(f"Troubleshooting failed: {error}")

st.divider()

st.caption("Powered by Python · Kubernetes · Ollama · Qwen")
