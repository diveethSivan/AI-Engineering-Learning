import streamlit as st


def apply_styles():

    st.markdown(
        """
        <style>

        :root {
            --slate: #2C3540;
            --ice: #DCE7F0;
            --yellow: #FFD21F;
        }

        /* Main application */

        .stApp {
            background-color: var(--ice);
            color: var(--slate);
        }

        .block-container {
            max-width: 1150px;
            padding-top: 2rem;
            padding-bottom: 3rem;
        }

        [data-testid="stHeader"] {
            background: transparent;
        }

        /* Sidebar */

        [data-testid="stSidebar"] {
            background-color: var(--slate);
            border-right: 1px solid #ffffff15;
        }

        [data-testid="stSidebar"] p,
        [data-testid="stSidebar"] h1,
        [data-testid="stSidebar"] h2,
        [data-testid="stSidebar"] h3,
        [data-testid="stSidebar"] label {
            color: var(--ice);
        }

        .sidebar-brand {
            color: var(--yellow);
            font-size: 28px;
            font-weight: 800;
            letter-spacing: -1px;
        }

        .sidebar-subtitle {
            color: var(--ice);
            opacity: 0.65;
            font-size: 12px;
            letter-spacing: 1px;
        }

        /* Welcome screen */

        .hero {
            padding: 32px;
            background: var(--slate);
            border-radius: 20px;
            margin-bottom: 24px;
            position: relative;
            overflow: hidden;
            animation: fadeUp 0.7s ease both;
        }

        .hero::after {
            content: "";
            position: absolute;
            width: 220px;
            height: 220px;
            border: 35px solid #FFD21F15;
            border-radius: 50%;
            right: -65px;
            top: -65px;
            pointer-events: none;
        }

        .hero-eyebrow {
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
            margin: 14px 0;
        }

        .hero p {
            color: var(--ice);
            opacity: 0.8;
            max-width: 650px;
            line-height: 1.7;
        }

        /* Status indicator */

        .status-line {
            display: flex;
            align-items: center;
            gap: 10px;
            font-size: 12px;
            color: var(--ice);
            margin-top: 20px;
        }

        .status-dot {
            width: 8px;
            height: 8px;
            background: var(--yellow);
            border-radius: 50%;
            animation: pulse 2s infinite;
        }

        /* Metric cards */

        .metric-card {
            background: #ffffff70;
            border: 1px solid #2C354018;
            border-radius: 14px;
            padding: 20px;
            margin-bottom: 12px;
            animation: fadeUp 0.6s ease both;
            transition: transform 0.2s ease,
                        box-shadow 0.2s ease;
        }

        .metric-card:hover {
            transform: translateY(-4px);
            box-shadow: 0 8px 24px #2C354015;
        }

        .metric-value {
            font-size: 30px;
            font-weight: 800;
            color: var(--slate);
        }

        .metric-label {
            font-size: 12px;
            color: var(--slate);
            opacity: 0.75;
        }

        .sidebar-metric {
            background: #ffffff08;
            border: 1px solid #ffffff12;
            border-radius: 12px;
            padding: 15px;
            margin-bottom: 10px;
        }

        .sidebar-metric-value {
            color: var(--yellow);
            font-size: 26px;
            font-weight: 800;
        }

        .sidebar-metric-label {
            color: var(--ice);
            font-size: 12px;
            opacity: 0.8;
        }

        /* Buttons */

        .stButton > button {
            background: var(--yellow);
            color: var(--slate);
            border: none;
            border-radius: 10px;
            font-weight: 650;
            min-height: 46px;
            transition: transform 0.2s ease,
                        box-shadow 0.2s ease;
        }

        .stButton > button p {
            color: var(--slate) !important;
        }

        .stButton > button:hover {
            background: var(--yellow);
            color: var(--slate);
            transform: translateY(-2px);
            box-shadow: 0 5px 18px #2C354025;
        }

        /* Chat messages */

        [data-testid="stChatMessage"] {
            background: #ffffff75;
            border: 1px solid #2C354012;
            border-radius: 16px;
            padding: 18px;
            margin-bottom: 12px;
            animation: fadeUp 0.35s ease both;
        }

        [data-testid="stChatMessage"] p {
            color: var(--slate);
            line-height: 1.7;
        }

        [data-testid="stChatInput"] {
            border-radius: 14px;
            background: white;
            border: 1px solid #2C354030;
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

        /* Expandable source panels */

        [data-testid="stExpander"] {
            background: #ffffff60;
            border-radius: 12px;
            border: 1px solid #2C354020;
        }

        /* Animated processing indicator */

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
            animation: bounce 0.9s infinite alternate;
        }

        .loading-dot:nth-child(2) {
            animation-delay: 0.15s;
        }

        .loading-dot:nth-child(3) {
            animation-delay: 0.3s;
        }

        .processing-text {
            margin-left: 8px;
            font-size: 13px;
        }

        .footer-note {
            text-align: center;
            color: var(--slate);
            opacity: 0.65;
            font-size: 11px;
            margin-top: 24px;
        }

        /* Animation definitions */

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
                opacity: 0.5;
            }
            to {
                transform: translateY(-6px);
                opacity: 1;
            }
        }

        @media (prefers-reduced-motion: reduce) {
            *, *::before, *::after {
                animation: none !important;
                transition: none !important;
            }
        }

        </style>
        """,
        unsafe_allow_html=True
    )