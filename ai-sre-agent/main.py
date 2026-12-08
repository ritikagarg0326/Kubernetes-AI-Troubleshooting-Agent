
import streamlit as st

from tools.test_agent import investigate_namespace


st.set_page_config(
    page_title="AI SRE Agent",
    page_icon="",
    layout="wide"
)

st.title(" AI SRE Agent")
st.caption("AI-powered Kubernetes incident investigation")

st.divider()

# Namespace input
namespace = st.text_input(
    "Kubernetes Namespace",
    value="ai-sre-lab",
    placeholder="Enter namespace"
)

# Investigation button
if st.button("🔍 Investigate Cluster", type="primary"):

    if not namespace.strip():
        st.warning("Please enter a namespace.")

    else:
        with st.spinner(
            f"Collecting Kubernetes data and analyzing {namespace}..."
        ):
            try:
                diagnosis = investigate_namespace(namespace.strip())

                st.success("Investigation completed!")

                st.subheader("AI Root Cause Analysis")
                st.markdown(diagnosis)

            except Exception as exc:
                st.error(f"Investigation failed: {exc}")


st.divider()

st.caption(
    "Powered by Python, Kubernetes API, Ollama and Qwen 2.5"
)
