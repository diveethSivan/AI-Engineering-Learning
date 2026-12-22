import streamlit as st


def apply_styles():
    st.markdown("""
    <style>
    :root {
        --slate: #2C3540;
        --ice: #DCE7F0;
        --yellow: #FFD21F;
    }

    .stApp {
        background: var(--ice);
        color: var(--slate);
    }

    .block-container {
        max-width: 1150px;
        padding-top: 2rem;
    }

    [data-testid="stHeader"] {
        background: transparent;
    }

    [data-testid="stSidebar"] {
        background: var(--slate);
    }

    [data-testid="stSidebar"] p,
    [data-testid="stSidebar"] h1,
    [data-testid="stSidebar"] h2,
    [data-testid="stSidebar"] h3,
    [data-testid="stSidebar"] label {
        color: var(--ice);
    }

    [data-testid="stSidebar"] [data-baseweb="select"] {
        color: var(--slate);
    }

    .brand {
        font-size: 30px;
        font-weight: 800;
        color: var(--yellow);
        letter-spacing: -1px;
    }

    .brand-subtitle {
        color: var(--ice);
        font-size: 11px;
        letter-spacing: 2px;
        opacity: .75;
    }

    .hero {
        background: var(--slate);
        padding: 34px;
        border-radius: 20px;
        position: relative;
        overflow: hidden;
        margin-bottom: 20px;
        animation: fadeUp .7s ease both;
    }

    .hero::after {
        content: "";
        position: absolute;
        width: 220px;
        height: 220px;
        border: 35px solid #FFD21F18;
        border-radius: 50%;
        top: -80px;
        right: -60px;
        pointer-events: none;
        animation: rotate 20s linear infinite;
    }

    .eyebrow {
        color: var(--yellow);
        font-size: 11px;
        letter-spacing: 3px;
        font-weight: 700;
    }

    .hero h1 {
        color: var(--ice);
        font-size: clamp(28px, 4vw, 42px);
        font-weight: 800;
        letter-spacing: -1.5px;
    }

    .hero p {
        color: var(--ice);
        opacity: .85;
        max-width: 680px;
        line-height: 1.7;
    }

    .status {
        display: flex;
        align-items: center;
        gap: 10px;
        color: var(--ice);
        font-size: 12px;
        margin-top: 20px;
    }

    .status-dot {
        width: 8px;
        height: 8px;
        border-radius: 50%;
        background: var(--yellow);
        animation: pulse 2s infinite;
    }

    .metric-card {
        background: #ffffff80;
        border: 1px solid #2C354018;
        border-radius: 14px;
        padding: 20px;
        margin-bottom: 10px;
        animation: fadeUp .6s ease both;
        transition: transform .2s, box-shadow .2s;
    }

    .metric-card:hover {
        transform: translateY(-4px);
        box-shadow: 0 8px 24px #2C354020;
    }

    .metric-value {
        color: var(--slate);
        font-size: 30px;
        font-weight: 800;
    }

    .metric-label {
        color: var(--slate);
        font-size: 12px;
        opacity: .8;
    }

    .side-metric {
        background: #ffffff08;
        border: 1px solid #ffffff15;
        border-radius: 12px;
        padding: 15px;
        margin-bottom: 10px;
    }

    .side-value {
        color: var(--yellow);
        font-size: 26px;
        font-weight: 800;
    }

    .side-label {
        color: var(--ice);
        font-size: 12px;
    }

    .stButton > button,
    .stDownloadButton > button {
        background: var(--yellow);
        color: var(--slate);
        border: none;
        border-radius: 10px;
        font-weight: 650;
        min-height: 44px;
        transition: transform .2s, box-shadow .2s;
    }

    .stButton > button p,
    .stDownloadButton > button p {
        color: var(--slate) !important;
    }

    .stButton > button:hover {
        background: var(--yellow);
        color: var(--slate);
        transform: translateY(-2px);
        box-shadow: 0 5px 18px #2C354025;
    }

    [data-testid="stChatMessage"] {
        background: #ffffff80;
        border: 1px solid #2C354012;
        border-radius: 16px;
        padding: 18px;
        margin-bottom: 12px;
        animation: fadeUp .35s ease both;
    }

    [data-testid="stChatMessage"] p {
        color: var(--slate);
        line-height: 1.7;
    }

    [data-testid="stChatInput"] {
        background: white;
        border-radius: 14px;
    }

    [data-testid="stChatInput"] textarea {
        color: var(--slate);
        background: white;
    }

    [data-testid="stChatInput"] button {
        background: var(--yellow);
        color: var(--slate);
        border-radius: 8px;
    }

    [data-testid="stExpander"] {
        background: #ffffff55;
        border-radius: 12px;
    }

    .processing {
        display: flex;
        align-items: center;
        gap: 8px;
        padding: 20px;
        background: var(--slate);
        color: var(--ice);
        border-radius: 12px;
    }

    .loading-dot {
        width: 8px;
        height: 8px;
        border-radius: 50%;
        background: var(--yellow);
        animation: bounce .8s infinite alternate;
    }

    .loading-dot:nth-child(2) {
        animation-delay: .15s;
    }

    .loading-dot:nth-child(3) {
        animation-delay: .3s;
    }

    .processing-text {
        margin-left: 8px;
        font-size: 13px;
    }

    .footer-note {
        text-align: center;
        color: var(--slate);
        opacity: .7;
        font-size: 11px;
        margin: 20px 0;
    }

    @keyframes fadeUp {
        from {
            opacity: 0;
            transform: translateY(12px);
        }
        to {
            opacity: 1;
            transform: translateY(0);
        }
    }

    @keyframes pulse {
        0%, 100% {
            box-shadow: 0 0 0 0 #FFD21F60;
        }
        50% {
            box-shadow: 0 0 0 7px #FFD21F00;
        }
    }

    @keyframes bounce {
        from {
            transform: translateY(0);
            opacity: .5;
        }
        to {
            transform: translateY(-6px);
            opacity: 1;
        }
    }

    @keyframes rotate {
        from { transform: rotate(0deg); }
        to { transform: rotate(360deg); }
    }

    @media (prefers-reduced-motion: reduce) {
        *, *::before, *::after {
            animation: none !important;
            transition: none !important;
        }
    }
    </style>
    """, unsafe_allow_html=True)
