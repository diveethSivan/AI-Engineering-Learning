import streamlit.components.v1 as components


def render_futuristic_hero(database_available):

    status = (
        "Knowledge database connected"
        if database_available
        else "Knowledge database unavailable"
    )

    html = """
<!DOCTYPE html>
<html>
<head>
<meta charset="UTF-8">

<style>

* {
    box-sizing: border-box;
}

body {
    margin: 0;
    padding: 0;
    font-family: Inter, Arial, sans-serif;
    background: transparent;
}

.hero {
    position: relative;
    overflow: hidden;
    min-height: 310px;
    padding: 36px;
    background: #2C3540;
    color: #DCE7F0;
    border: 1px solid #FFD21F40;
    border-radius: 20px;
    isolation: isolate;
}

.grid {
    position: absolute;
    inset: 0;
    background-image:
        linear-gradient(
            #DCE7F00C 1px,
            transparent 1px
        ),
        linear-gradient(
            90deg,
            #DCE7F00C 1px,
            transparent 1px
        );
    background-size: 30px 30px;
    animation: gridMove 15s linear infinite;
    pointer-events: none;
}

.ambient {
    position: absolute;
    inset: 0;
    background: radial-gradient(
        ellipse at 82% 50%,
        #FFD21F18,
        transparent 50%
    );
    pointer-events: none;
}

.content {
    position: relative;
    z-index: 3;
    width: 62%;
    animation: reveal .8s ease both;
}

.eyebrow {
    color: #FFD21F;
    font-size: 10px;
    font-weight: 800;
    letter-spacing: 2.5px;
    margin-bottom: 18px;
}

h1 {
    color: #DCE7F0;
    font-size: clamp(28px, 4vw, 46px);
    line-height: 1.1;
    letter-spacing: -1.8px;
    margin: 0 0 18px;
}

h1 span {
    color: #FFD21F;
    text-shadow: 0 0 30px #FFD21F25;
}

.description {
    color: #DCE7F0;
    font-size: 14px;
    line-height: 1.7;
    max-width: 500px;
    opacity: .85;
}

.status {
    display: flex;
    align-items: center;
    gap: 10px;
    margin-top: 24px;
    font-size: 11px;
    color: #DCE7F0;
}

.status-dot {
    width: 8px;
    height: 8px;
    border-radius: 50%;
    background: #FFD21F;
    box-shadow: 0 0 10px #FFD21F;
    animation: statusPulse 2s infinite;
}

.network {
    position: absolute;
    right: 8px;
    top: 50%;
    width: 38%;
    max-width: 350px;
    transform: translateY(-50%);
    pointer-events: none;
}

.network svg {
    width: 100%;
    display: block;
    overflow: visible;
}

.orbit-one,
.orbit-two,
.orbit-three,
.core {
    transform-origin: 150px 150px;
}

.orbit-one {
    animation: rotate 14s linear infinite;
}

.orbit-two {
    animation: rotate 22s linear infinite reverse;
}

.orbit-three {
    animation: rotate 32s linear infinite;
}

.core {
    animation: corePulse 2.8s ease-in-out infinite;
}

.connection {
    stroke-dasharray: 4 9;
    animation: dataFlow 2s linear infinite;
}

.outer-ring {
    stroke-dasharray: 2 8;
    animation: dataFlow 10s linear infinite;
}

.scan-line {
    position: absolute;
    top: -30%;
    left: 0;
    width: 100%;
    height: 80px;
    background: linear-gradient(
        transparent,
        #FFD21F0C,
        transparent
    );
    animation: scan 6s linear infinite;
    pointer-events: none;
}

.corner {
    position: absolute;
    width: 20px;
    height: 20px;
    border-color: #FFD21F70;
    border-style: solid;
}

.top-left {
    top: 12px;
    left: 12px;
    border-width: 1px 0 0 1px;
}

.bottom-right {
    bottom: 12px;
    right: 12px;
    border-width: 0 1px 1px 0;
}

@keyframes rotate {
    to {
        transform: rotate(360deg);
    }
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
    to {
        stroke-dashoffset: -65;
    }
}

@keyframes gridMove {
    to {
        background-position: 30px 30px;
    }
}

@keyframes scan {
    from {
        top: -30%;
    }
    to {
        top: 120%;
    }
}

@keyframes statusPulse {
    50% {
        box-shadow: 0 0 0 7px #FFD21F20;
    }
}

@keyframes reveal {
    from {
        opacity: 0;
        transform: translateY(12px);
    }
    to {
        opacity: 1;
        transform: translateY(0);
    }
}

@media (max-width: 600px) {

    .hero {
        padding: 24px;
    }

    .content {
        width: 100%;
    }

    .network {
        opacity: .12;
        width: 65%;
    }

    h1 {
        font-size: 32px;
    }

    .description {
        font-size: 13px;
    }
}

@media (prefers-reduced-motion: reduce) {

    *, *::before, *::after {
        animation: none !important;
    }
}

</style>
</head>

<body>

<div class="hero">

    <div class="grid"></div>
    <div class="ambient"></div>
    <div class="scan-line"></div>

    <div class="corner top-left"></div>
    <div class="corner bottom-right"></div>

    <div class="content">

        <div class="eyebrow">
            NEXT GENERATION KNOWLEDGE AI
        </div>

        <h1>
            Intelligence meets
            <span>opportunity.</span>
        </h1>

        <div class="description">
            Explore Tamil Nadu government schemes,
            financial benefits, eligibility conditions
            and application procedures with
            source-backed AI answers.
        </div>

        <div class="status">
            <span class="status-dot"></span>
            __DATABASE_STATUS__
        </div>

    </div>

    <div class="network" aria-hidden="true">

        <svg viewBox="0 0 300 300">

            <defs>

                <radialGradient id="goldGlow">

                    <stop offset="0%"
                          stop-color="#FFD21F"
                          stop-opacity=".7"/>

                    <stop offset="100%"
                          stop-color="#FFD21F"
                          stop-opacity="0"/>

                </radialGradient>

                <filter id="nodeGlow">

                    <feGaussianBlur stdDeviation="3"
                                    result="blur"/>

                    <feMerge>
                        <feMergeNode in="blur"/>
                        <feMergeNode in="SourceGraphic"/>
                    </feMerge>

                </filter>

            </defs>

            <g fill="none" stroke="#FFD21F">

                <circle cx="150" cy="150" r="130"
                        opacity=".12"/>

                <circle class="outer-ring"
                        cx="150" cy="150" r="112"
                        opacity=".4"/>

                <circle cx="150" cy="150" r="78"
                        opacity=".15"/>

                <g class="orbit-one">

                    <ellipse cx="150" cy="150"
                             rx="125" ry="52"
                             opacity=".6"/>

                    <circle cx="275" cy="150" r="5"
                            fill="#FFD21F"
                            filter="url(#nodeGlow)"/>

                    <circle cx="25" cy="150" r="3"
                            fill="#DCE7F0"/>

                </g>

                <g class="orbit-two">

                    <ellipse cx="150" cy="150"
                             rx="55" ry="120"
                             opacity=".5"/>

                    <circle cx="150" cy="30" r="5"
                            fill="#FFD21F"
                            filter="url(#nodeGlow)"/>

                    <circle cx="150" cy="270" r="3"
                            fill="#DCE7F0"/>

                </g>

                <g class="orbit-three">

                    <ellipse cx="150" cy="150"
                             rx="100" ry="70"
                             opacity=".25"/>

                    <circle cx="250" cy="150" r="4"
                            fill="#FFD21F"/>

                </g>

                <g class="connection" opacity=".75">

                    <path d="M150 150 L65 65
                             L235 65 L150 150
                             L235 235 L65 235
                             L150 150"/>

                    <path d="M65 65 L65 235
                             M235 65 L235 235
                             M65 65 L235 235
                             M235 65 L65 235"/>

                    <path d="M150 150 L150 38
                             M150 150 L262 150
                             M150 150 L150 262
                             M150 150 L38 150"/>

                </g>

            </g>

            <g fill="#FFD21F"
               filter="url(#nodeGlow)">

                <circle cx="65" cy="65" r="4"/>
                <circle cx="235" cy="65" r="4"/>
                <circle cx="65" cy="235" r="4"/>
                <circle cx="235" cy="235" r="4"/>

                <circle cx="150" cy="38" r="3"/>
                <circle cx="262" cy="150" r="3"/>
                <circle cx="150" cy="262" r="3"/>
                <circle cx="38" cy="150" r="3"/>

            </g>

            <g class="core">

                <circle cx="150" cy="150" r="65"
                        fill="url(#goldGlow)"/>

                <circle cx="150" cy="150" r="32"
                        fill="none"
                        stroke="#FFD21F"
                        opacity=".45"/>

                <circle cx="150" cy="150" r="23"
                        fill="#FFD21F"
                        opacity=".3"/>

                <circle cx="150" cy="150" r="15"
                        fill="#FFD21F"
                        filter="url(#nodeGlow)"/>

                <circle cx="150" cy="150" r="6"
                        fill="#2C3540"/>

            </g>

        </svg>

    </div>

</div>

</body>
</html>
"""

    html = html.replace(
        "__DATABASE_STATUS__",
        status
    )

    if not database_available:
        html = html.replace(
            '<span class="status-dot"></span>',
            '<span class="status-dot" '
            'style="background:#A0A0A0;'
            'animation:none;box-shadow:none"></span>'
        )

    components.html(
        html,
        height=340,
        scrolling=False
    )
