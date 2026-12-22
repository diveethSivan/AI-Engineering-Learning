import streamlit as st


def apply_enhanced_styles():

    st.markdown("""
    <style>

    .compact-header {
        display: flex;
        justify-content: space-between;
        align-items: center;
        background: #2C3540;
        padding: 18px 24px;
        border-radius: 14px;
        margin-bottom: 16px;
        animation: slideDown .4s ease both;
    }

    .compact-title {
        color: #FFD21F;
        font-size: 24px;
        font-weight: 800;
        letter-spacing: -.8px;
    }

    .compact-subtitle {
        color: #DCE7F0;
        font-size: 11px;
        opacity: .8;
    }

    .compact-tag {
        background: #FFD21F;
        color: #2C3540;
        padding: 7px 12px;
        border-radius: 6px;
        font-size: 10px;
        font-weight: 700;
        letter-spacing: 1px;
    }

    /* User chat bubble */

    [data-testid="stChatMessage"]:has(
        [data-testid="stChatMessageAvatarUser"]
    ) {
        background: #2C3540;
        margin-left: 12%;
        border-radius: 16px 16px 4px 16px;
    }

    [data-testid="stChatMessage"]:has(
        [data-testid="stChatMessageAvatarUser"]
    ) p,
    [data-testid="stChatMessage"]:has(
        [data-testid="stChatMessageAvatarUser"]
    ) pre,
    [data-testid="stChatMessage"]:has(
        [data-testid="stChatMessageAvatarUser"]
    ) code {
        color: #DCE7F0 !important;
        background: transparent;
    }

    /* Assistant chat bubble */

    [data-testid="stChatMessage"]:has(
        [data-testid="stChatMessageAvatarAssistant"]
    ) {
        background: #F1F6FA;
        border-left: 4px solid #FFD21F;
        border-radius: 4px 16px 16px 16px;
        margin-right: 5%;
    }

    /* Compact sidebar */

    [data-testid="stSidebar"] hr {
        margin: 10px 0;
    }

    .side-metric {
        padding: 12px;
        margin-bottom: 7px;
    }

    .side-value {
        font-size: 23px;
    }

    /* Animated hero accent */

    .hero::before {
        content: "";
        position: absolute;
        right: 35px;
        bottom: 30px;
        width: 12px;
        height: 12px;
        border-radius: 50%;
        background: #FFD21F;
        box-shadow:
            -35px -25px 0 -2px #FFD21F90,
            -65px 10px 0 -3px #FFD21F70,
            -20px -65px 0 -3px #FFD21F60,
            -95px -40px 0 -4px #FFD21F50;
        animation: floatNodes 4s ease-in-out infinite;
        pointer-events: none;
    }

    /* Source panel hover effect */

    [data-testid="stExpander"] {
        transition:
            border-color .2s ease,
            box-shadow .2s ease;
    }

    [data-testid="stExpander"]:hover {
        border-color: #FFD21F;
        box-shadow: 0 3px 12px #2C354010;
    }

    /* Chat composer focus */

    [data-testid="stChatInput"]:focus-within {
        box-shadow: 0 0 0 2px #FFD21F;
        transition: box-shadow .2s ease;
    }

    @keyframes slideDown {
        from {
            opacity: 0;
            transform: translateY(-8px);
        }
        to {
            opacity: 1;
            transform: translateY(0);
        }
    }

    @keyframes floatNodes {
        0%, 100% {
            transform: translateY(0);
            opacity: .65;
        }
        50% {
            transform: translateY(-12px);
            opacity: 1;
        }
    }

    @media (max-width: 600px) {

        .compact-header {
            padding: 12px;
        }

        .compact-tag {
            display: none;
        }

        .compact-title {
            font-size: 20px;
        }

        [data-testid="stChatMessage"] {
            margin-left: 0 !important;
            margin-right: 0 !important;
        }

        .hero::before {
            display: none;
        }
    }

    @media (prefers-reduced-motion: reduce) {
        *, *::before, *::after {
            animation: none !important;
            transition: none !important;
        }
    }

    </style>
    """, unsafe_allow_html=True)
