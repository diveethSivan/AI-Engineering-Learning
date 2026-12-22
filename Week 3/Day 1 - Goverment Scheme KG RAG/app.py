from futuristic_hero import render_futuristic_hero
import json
import logging
from html import escape

import streamlit as st

from conversation_manager import process_message, clean_answer_text
from neo4j_connection import Neo4jConnection
from embedding_manager import DATASET_ID
from styles import apply_styles
from enhanced_styles import apply_enhanced_styles
from futuristic_styles import (
    apply_futuristic_styles,
    NEURAL_GRAPH,
    FUTURISTIC_LOADER
)


st.set_page_config(
    page_title="TN Scheme AI",
    page_icon="🏛️",
    layout="wide",
    initial_sidebar_state="expanded"
)

apply_styles()
apply_enhanced_styles()
apply_futuristic_styles()

if "messages" not in st.session_state:
    st.session_state.messages = []

if "pending_question" not in st.session_state:
    st.session_state.pending_question = None


@st.cache_data(ttl=300, show_spinner=False)
def get_knowledge_stats():
    connection = Neo4jConnection()

    try:
        return connection.execute_query(
            """
            MATCH (s:Scheme {dataset_id: $dataset_id})
            OPTIONAL MATCH (s)-[r]->(n)
            WHERE r.dataset_id = $dataset_id
            RETURN count(DISTINCT s) AS schemes,
                   count(r) AS relationships,
                   count(DISTINCT n) AS entities,
                   count(DISTINCT CASE
                       WHEN s.embedding IS NOT NULL
                       THEN s END) AS embeddings
            """,
            {"dataset_id": DATASET_ID}
        )[0]
    finally:
        connection.close()


try:
    stats = get_knowledge_stats()
    database_available = stats["schemes"] > 0
except Exception:
    logging.exception("Knowledge database unavailable")
    stats = dict(
        schemes=0, relationships=0,
        entities=0, embeddings=0
    )
    database_available = False


def metric_card(value, label, sidebar=False):
    prefix = "side" if sidebar else "metric"
    card = "side-metric" if sidebar else "metric-card"

    st.markdown(f"""
        <div class="{card}">
            <div class="{prefix}-value">{escape(str(value))}</div>
            <div class="{prefix}-label">{escape(label)}</div>
        </div>
    """, unsafe_allow_html=True)


def clear_chat():
    st.session_state.messages = []
    st.session_state.pending_question = None


def select_question(question):
    st.session_state.pending_question = question


with st.sidebar:
    st.markdown("""
        <div class="brand">TN Scheme AI</div>
        <div class="brand-subtitle">
            KNOWLEDGE INTELLIGENCE
        </div>
    """, unsafe_allow_html=True)

    st.divider()

    st.button(
        "＋ New Conversation",
        on_click=clear_chat,
        use_container_width=True
    )

    st.subheader("Preferences")

    language = st.selectbox(
        "Response language",
        ["Auto Detect", "English", "Tamil"]
    )

    show_evidence = st.toggle(
        "Show supporting evidence",
        value=True
    )

    show_retrieval = st.toggle(
        "Show retrieval analytics",
        value=False
    )

    st.divider()
    st.subheader("Knowledge Base")

    metric_card(
        stats["schemes"],
        "Government Schemes", True
    )

    metric_card(
        stats["schemes"] + stats["entities"],
        "Knowledge Graph Nodes", True
    )

    metric_card(
        stats["relationships"],
        "Graph Relationships", True
    )

    metric_card(
        stats["embeddings"],
        "Vector Embeddings", True
    )

    st.divider()

    st.caption("Adaptive Hybrid Knowledge Graph RAG")
    st.caption("Powered by Neo4j and OpenAI")

    if st.session_state.messages:
        st.download_button(
            "Export Conversation",
            data=json.dumps(
                st.session_state.messages,
                indent=4,
                ensure_ascii=False,
                default=str
            ),
            file_name="tn_scheme_conversation.json",
            mime="application/json",
            use_container_width=True
        )


status = (
    "Knowledge database connected"
    if database_available
    else "Knowledge database unavailable"
)

dot = (
    '<span class="status-dot"></span>'
    if database_available else ""
)

# COMPACT_HERO_V6
if not st.session_state.messages:
    render_futuristic_hero(database_available)

    col1, col2, col3 = st.columns(3)

    with col1:
        metric_card(
            stats["schemes"],
            "Indexed Government Schemes"
        )

    with col2:
        metric_card(
            stats["relationships"],
            "Knowledge Relationships"
        )

    with col3:
        metric_card(
            "Hybrid",
            "Adaptive Retrieval Engine"
        )



else:
    st.html('\n        <div class="compact-header">\n            <div>\n                <div class="compact-title">TN Scheme AI</div>\n                <div class="compact-subtitle">\n                    Adaptive Hybrid Knowledge Graph RAG\n                </div>\n            </div>\n            <div class="compact-tag">SCHEME ASSISTANT</div>\n        </div>\n    ')

if not st.session_state.messages:
    st.subheader("Explore government schemes")

    suggestions = [
        (
            "🌾 Agricultural Schemes",
            "What government schemes are available "
            "for maize farmers in Coimbatore?"
        ),
        (
            "⚡ Business Subsidies",
            "What is the government subsidy "
            "for buying a generator?"
        ),
        (
            "📋 Application Guidance",
            "How can a farmer apply for the "
            "Training to Farmers scheme?"
        ),
        (
            "🏭 MSME Benefits",
            "Are there any schemes to reduce electricity "
            "expenses for small manufacturers?"
        )
    ]

    columns = st.columns(2)

    for index, (label, question) in enumerate(suggestions):
        with columns[index % 2]:
            st.button(
                label,
                key=f"suggestion_{index}",
                on_click=select_question,
                args=(question,),
                use_container_width=True,
                disabled=not database_available
            )

    st.divider()


def render_response(result, message_id):
    st.markdown(result["answer"])

    sources = result.get("sources", [])
    claims = result.get("claims", [])
    timings = result.get("timings", {})
    fused = result.get("fused_results", [])

    if sources:
        with st.expander(
            f"📚 Official Sources ({len(sources)})"
        ):
            for source in sources:
                st.write(
                    f"[{source['number']}] "
                    f"{source['scheme_name']}"
                )
                st.link_button(
                    "View Official Scheme",
                    source["source_url"]
                )
                st.divider()

    if show_evidence and claims:
        with st.expander("🔍 Supporting Evidence"):
            for index, claim in enumerate(claims, 1):
                st.write(f"Claim {index}: {clean_answer_text(claim['text'])}")

                for citation in claim["citations"]:
                    st.caption(
                        citation["scheme_name"]
                        + " · "
                        + citation["source_field"]
                    )
                    st.text(citation["text"])

                st.divider()

    if timings and show_retrieval:
        a, b, c = st.columns(3)

        a.metric(
            "Response Time",
            f"{timings.get('total', 0):.2f}s"
        )
        b.metric("Retrieved Schemes", len(fused))
        c.metric("Cited Claims", len(claims))

    if show_retrieval:
        with st.expander("⚙️ Retrieval Analytics"):

            st.write("Conversation Routing")

            st.json({
                "route": result.get("route"),
                "response_language": result.get("response_language"),
                "routing_method": result.get("routing_method"),
                "original_question": result.get("original_question"),
                "standalone_question": result.get("standalone_question"),
                "decision": result.get("routing_decision")
            })

            st.write("Query Understanding")
            st.json(result.get("query_understanding", {}))

            if fused:
                vector = fused[0].get("vector_weight", .5)
                graph = fused[0].get("graph_weight", .5)

                a, b = st.columns(2)
                a.metric("Vector Weight", f"{vector:.0%}")
                b.metric("Graph Weight", f"{graph:.0%}")

                st.progress(
                    float(vector),
                    text="Vector contribution"
                )

                st.progress(
                    float(graph),
                    text="Graph contribution"
                )

                st.write("Fused Retrieval Ranking")

                ranking = [
                    {
                        "Rank": index,
                        "Scheme": item["scheme_name"],
                        "RRF Score": round(
                            item["rrf_score"], 6
                        ),
                        "Method": ", ".join(
                            item["retrieval_methods"]
                        )
                    }
                    for index, item in enumerate(fused, 1)
                ]

                st.dataframe(
                    ranking,
                    hide_index=True,
                    use_container_width=True
                )

            st.write("Execution Timings")
            st.json(timings)

            if result.get("query_warning"):
                st.warning(result["query_warning"])


for index, message in enumerate(st.session_state.messages):
    role = message["role"]

    with st.chat_message(
        role,
        avatar="👤" if role == "user" else "🏛️"
    ):
        if role == "user":
            st.text(message["content"])
        else:
            render_response(message["result"], index)


typed_question = st.chat_input(
    "Ask the intelligence engine...",
    max_chars=3000,
    disabled=not database_available
)

question = (
    typed_question
    or st.session_state.pending_question
)

st.session_state.pending_question = None

if question and question.strip():
    question = question.strip()

    st.session_state.messages.append({
        "role": "user",
        "content": question
    })

    with st.chat_message("user", avatar="👤"):
        st.text(question)

    with st.chat_message("assistant", avatar="🏛️"):
        loading = st.empty()

        loading.markdown("".join(line.strip() for line in FUTURISTIC_LOADER.splitlines()), unsafe_allow_html=True)

        try:
            result = process_message(
                question,
                history=st.session_state.messages[:-1],
                language=language
            )

            loading.empty()

            st.session_state.messages.append({
                "role": "assistant",
                "result": result
            })

            st.rerun()

        except Exception:
            logging.exception("RAG request failed")
            loading.empty()
            st.error(
                "Unable to process your question. "
                "Check the VS Code terminal for details."
            )


st.markdown("""
    <div class="footer-note">
        AI-generated information based on indexed
        government scheme documents. Verify current
        availability and eligibility with the
        concerned government authority.
    </div>
""", unsafe_allow_html=True)
