import streamlit as st


NEURAL_GRAPH = """
<div class="neural-network" aria-hidden="true">
<svg viewBox="0 0 300 300">
    <defs>
        <radialGradient id="coreGlow">
            <stop offset="0%" stop-color="#FFD21F"
                  stop-opacity=".8"/>
            <stop offset="100%" stop-color="#FFD21F"
                  stop-opacity="0"/>
        </radialGradient>
    </defs>

    <circle cx="150" cy="150" r="125"
            fill="none" stroke="#FFD21F"
            stroke-opacity=".12"/>

    <circle cx="150" cy="150" r="100"
            fill="none" stroke="#FFD21F"
            stroke-opacity=".2"
            stroke-dasharray="3 8"/>

    <g class="orbit-one">
        <ellipse cx="150" cy="150"
                 rx="125" ry="55"
                 fill="none" stroke="#FFD21F"
                 stroke-opacity=".5"/>
        <circle cx="275" cy="150" r="5"
                fill="#FFD21F"/>
        <circle cx="25" cy="150" r="3"
                fill="#DCE7F0"/>
    </g>

    <g class="orbit-two">
        <ellipse cx="150" cy="150"
                 rx="55" ry="120"
                 fill="none" stroke="#FFD21F"
                 stroke-opacity=".4"/>
        <circle cx="150" cy="30" r="5"
                fill="#FFD21F"/>
        <circle cx="150" cy="270" r="3"
                fill="#DCE7F0"/>
    </g>

    <g class="data-connections"
       fill="none" stroke="#FFD21F"
       stroke-opacity=".6">

        <path d="M150 150 L65 65 L235 65
                 L150 150 L235 235 L65 235
                 L150 150"/>

        <path d="M65 65 L65 235
                 M235 65 L235 235
                 M65 65 L235 235
                 M235 65 L65 235"/>
    </g>

    <g fill="#FFD21F">
        <circle cx="65" cy="65" r="5"/>
        <circle cx="235" cy="65" r="5"/>
        <circle cx="65" cy="235" r="5"/>
        <circle cx="235" cy="235" r="5"/>
    </g>

    <g class="neural-core">
        <circle cx="150" cy="150" r="55"
                fill="url(#coreGlow)"/>
        <circle cx="150" cy="150" r="24"
                fill="#FFD21F" opacity=".3"/>
        <circle cx="150" cy="150" r="15"
                fill="#FFD21F"/>
        <circle cx="150" cy="150" r="6"
                fill="#2C3540"/>
    </g>
</svg>
</div>
"""


FUTURISTIC_LOADER = """
<div class="future-processing" role="status">
    <div class="radar" aria-hidden="true">
        <div class="radar-ring ring-one"></div>
        <div class="radar-ring ring-two"></div>
        <div class="radar-ring ring-three"></div>
        <div class="radar-sweep"></div>
        <div class="radar-core"></div>
    </div>
    <div class="processing-content">
        <div class="processing-title">
            AI INTELLIGENCE ENGINE
        </div>
        <div class="processing-description">
            Understanding your question and
            preparing a grounded response...
        </div>
        <div class="processing-track">
            <div class="processing-beam"></div>
        </div>
    </div>
</div>
"""


def apply_futuristic_styles():

    st.markdown("""
    <style>

    :root {
        --future-slate: #2C3540;
        --future-ice: #DCE7F0;
        --future-gold: #FFD21F;
    }

    /* Application background */

    .stApp {
        background:
            radial-gradient(
                ellipse at 90% 10%,
                #ffffff70,
                transparent 45%
            ),
            #DCE7F0;
    }

    .block-container {
        max-width: 1280px;
    }

    /* Futuristic sidebar */

    [data-testid="stSidebar"] {
        background:
            radial-gradient(
                ellipse at top right,
                #FFD21F12,
                transparent 45%
            ),
            #2C3540;
    }

    .brand {
        letter-spacing: -1.5px;
        text-shadow: 0 0 24px #FFD21F30;
    }

    .brand-subtitle {
        letter-spacing: 2.5px;
    }

    .side-metric {
        position: relative;
        overflow: hidden;
        background: linear-gradient(
            135deg,
            #ffffff09,
            #ffffff03
        );
        border: 1px solid #ffffff12;
        transition: transform .25s ease,
                    border-color .25s ease;
    }

    .side-metric:hover {
        transform: translateX(3px);
        border-color: #FFD21F65;
    }

    .side-metric::before {
        content: "";
        position: absolute;
        left: 0;
        top: 15%;
        bottom: 15%;
        width: 2px;
        background: #FFD21F;
        opacity: .65;
    }

    .side-value {
        text-shadow: 0 0 16px #FFD21F25;
    }

    /* Animated futuristic hero */

    .hero {
        min-height: 285px;
        padding: 36px;
        isolation: isolate;
        background:
            radial-gradient(
                ellipse at 85% 50%,
                #FFD21F13,
                transparent 48%
            ),
            #2C3540;
        border: 1px solid #FFD21F30;
        box-shadow: 0 15px 45px #2C354025;
    }

    .hero::before {
        content: "";
        position: absolute;
        inset: 0;
        width: auto;
        height: auto;
        border-radius: 0;
        box-shadow: none;
        background-image:
            linear-gradient(
                #DCE7F009 1px,
                transparent 1px
            ),
            linear-gradient(
                90deg,
                #DCE7F009 1px,
                transparent 1px
            );
        background-size: 32px 32px;
        animation: gridDrift 18s linear infinite;
        z-index: -1;
        pointer-events: none;
    }

    .hero::after {
        content: "";
        position: absolute;
        inset: 0;
        width: auto;
        height: auto;
        border: none;
        border-radius: 0;
        background: linear-gradient(
            180deg,
            transparent,
            #FFD21F08,
            transparent
        );
        background-size: 100% 220%;
        animation: scanLight 7s linear infinite;
        pointer-events: none;
        z-index: -1;
    }

    .hero h1 {
        max-width: 65%;
        font-size: clamp(30px, 4vw, 48px);
        line-height: 1.12;
        position: relative;
        z-index: 2;
    }

    .hero p {
        max-width: 60%;
        position: relative;
        z-index: 2;
    }

    .hero .eyebrow,
    .hero .status {
        position: relative;
        z-index: 2;
    }

    .hero .eyebrow {
        text-shadow: 0 0 15px #FFD21F45;
    }

    /* Neural knowledge graph */

    .neural-network {
        position: absolute;
        right: 0;
        top: 50%;
        transform: translateY(-50%);
        width: 39%;
        max-width: 330px;
        pointer-events: none;
        opacity: .95;
    }

    .neural-network svg {
        display: block;
        width: 100%;
        height: auto;
        overflow: visible;
    }

    .orbit-one,
    .orbit-two,
    .neural-core {
        transform-origin: 150px 150px;
    }

    .orbit-one {
        animation: orbitRotate 18s linear infinite;
    }

    .orbit-two {
        animation: orbitRotate 25s linear infinite reverse;
    }

    .neural-core {
        animation: corePulse 3s ease-in-out infinite;
    }

    .data-connections {
        stroke-dasharray: 5 10;
        animation: dataFlow 3s linear infinite;
    }

    /* Compact conversation header */

    .compact-header {
        position: relative;
        overflow: hidden;
        border: 1px solid #FFD21F25;
        box-shadow: 0 6px 22px #2C354020;
    }

    .compact-header::after {
        content: "";
        position: absolute;
        bottom: 0;
        left: 0;
        width: 35%;
        height: 2px;
        background: linear-gradient(
            90deg,
            transparent,
            #FFD21F,
            transparent
        );
        animation: headerBeam 5s linear infinite;
    }

    /* Glass-like metric cards */

    .metric-card {
        position: relative;
        overflow: hidden;
        background: linear-gradient(
            135deg,
            #ffffffb0,
            #ffffff45
        );
        backdrop-filter: blur(10px);
        border: 1px solid #ffffffa0;
        box-shadow: 0 5px 20px #2C35400a;
        animation: futureRise .65s ease both;
    }

    .metric-card::after {
        content: "";
        position: absolute;
        bottom: 0;
        left: 0;
        height: 3px;
        width: 100%;
        background: linear-gradient(
            90deg,
            transparent,
            #FFD21F,
            transparent
        );
        opacity: 0;
        transition: opacity .25s ease;
    }

    .metric-card:hover::after {
        opacity: 1;
    }

    .metric-card:hover {
        transform: translateY(-5px);
        box-shadow: 0 12px 28px #2C354018;
    }

    /* Animated buttons */

    .stButton > button,
    .stDownloadButton > button {
        position: relative;
        overflow: hidden;
        border: 1px solid #FFD21F;
        background: linear-gradient(
            135deg,
            #FFD21F,
            #FFE477
        );
        transition: transform .25s ease,
                    box-shadow .25s ease;
    }

    .stButton > button::after {
        content: "";
        position: absolute;
        top: 0;
        bottom: 0;
        left: -80%;
        width: 45%;
        transform: skewX(-20deg);
        background: #ffffff65;
        pointer-events: none;
    }

    .stButton > button:hover::after {
        animation: buttonSweep .65s ease;
    }

    .stButton > button:hover {
        box-shadow: 0 5px 22px #FFD21F50;
        transform: translateY(-2px);
    }

    /* Chat message animations */

    [data-testid="stChatMessage"] {
        animation: futureRise .4s ease both;
        box-shadow: 0 4px 15px #2C354008;
    }

    [data-testid="stChatMessage"]:has(
        [data-testid="stChatMessageAvatarUser"]
    ) {
        background: #2C3540;
        border: 1px solid #FFD21F30;
    }

    [data-testid="stChatMessage"]:has(
        [data-testid="stChatMessageAvatarAssistant"]
    ) {
        background: linear-gradient(
            135deg,
            #ffffffa0,
            #F1F6FA
        );
        border-left: 4px solid #FFD21F;
    }

    /* Composer glow */

    [data-testid="stChatInput"] {
        transition: box-shadow .25s ease;
    }

    [data-testid="stChatInput"]:focus-within {
        box-shadow:
            0 0 0 2px #FFD21F,
            0 0 24px #FFD21F25;
    }

    /* Neural radar loading animation */

    .future-processing {
        display: flex;
        align-items: center;
        gap: 22px;
        padding: 22px;
        background: #2C3540;
        border: 1px solid #FFD21F35;
        border-radius: 16px;
        overflow: hidden;
        color: #DCE7F0;
    }

    .radar {
        width: 65px;
        height: 65px;
        min-width: 65px;
        position: relative;
        border-radius: 50%;
        overflow: hidden;
    }

    .radar-ring {
        position: absolute;
        border: 1px solid #FFD21F45;
        border-radius: 50%;
    }

    .ring-one { inset: 0; }
    .ring-two { inset: 10px; }
    .ring-three { inset: 20px; }

    .radar-sweep {
        position: absolute;
        inset: 0;
        border-radius: 50%;
        background: conic-gradient(
            transparent 0deg,
            transparent 260deg,
            #FFD21F55 350deg,
            #FFD21F 360deg
        );
        animation: orbitRotate 2s linear infinite;
    }

    .radar-core {
        position: absolute;
        width: 9px;
        height: 9px;
        top: calc(50% - 4.5px);
        left: calc(50% - 4.5px);
        border-radius: 50%;
        background: #FFD21F;
        box-shadow: 0 0 16px #FFD21F;
        animation: corePulse 1.5s ease infinite;
    }

    .processing-content {
        flex: 1;
        min-width: 0;
    }

    .processing-title {
        color: #FFD21F;
        font-size: 11px;
        font-weight: 750;
        letter-spacing: 2px;
        margin-bottom: 8px;
    }

    .processing-description {
        color: #DCE7F0;
        font-size: 13px;
        line-height: 1.5;
    }

    .processing-track {
        height: 3px;
        border-radius: 4px;
        margin-top: 14px;
        background: #ffffff15;
        overflow: hidden;
    }

    .processing-beam {
        width: 35%;
        height: 100%;
        background: linear-gradient(
            90deg,
            transparent,
            #FFD21F,
            transparent
        );
        animation: processingFlow 1.6s ease infinite;
    }

    /* Animation definitions */

    @keyframes orbitRotate {
        to { transform: rotate(360deg); }
    }

    @keyframes corePulse {
        0%, 100% {
            transform: scale(1);
            opacity: 1;
        }
        50% {
            transform: scale(1.12);
            opacity: .65;
        }
    }

    @keyframes dataFlow {
        to { stroke-dashoffset: -60; }
    }

    @keyframes gridDrift {
        to { background-position: 32px 32px; }
    }

    @keyframes scanLight {
        to { background-position: 0 220%; }
    }

    @keyframes headerBeam {
        from { left: -35%; }
        to { left: 100%; }
    }

    @keyframes buttonSweep {
        from { left: -80%; }
        to { left: 140%; }
    }

    @keyframes processingFlow {
        from { transform: translateX(-100%); }
        to { transform: translateX(300%); }
    }

    @keyframes futureRise {
        from {
            opacity: 0;
            transform: translateY(10px);
        }
        to {
            opacity: 1;
            transform: translateY(0);
        }
    }

    /* Responsive layout */

    @media (max-width: 700px) {
        .hero {
            padding: 24px;
            min-height: 230px;
        }

        .hero h1 {
            max-width: 100%;
            font-size: 30px;
        }

        .hero p {
            max-width: 100%;
        }

        .neural-network {
            opacity: .12;
            width: 65%;
        }

        .future-processing {
            padding: 15px;
            gap: 12px;
        }

        .radar {
            width: 45px;
            height: 45px;
            min-width: 45px;
        }
    }

    /* Accessibility */

    @media (prefers-reduced-motion: reduce) {
        *, *::before, *::after {
            animation: none !important;
            transition: none !important;
        }
    }

    </style>
    """, unsafe_allow_html=True)
