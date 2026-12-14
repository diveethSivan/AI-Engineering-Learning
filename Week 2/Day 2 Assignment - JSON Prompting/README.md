# Week 2 – Day 2 | JSON Prompting for Tamil Visuals

## Jallikattu – Before the Roar

### Objective

Explore structured JSON prompting to generate culturally authentic Tamil-themed images and a cinematic video using generative AI.

### Project Overview

This project captures the cultural significance and festive atmosphere of Jallikattu in Alanganallur, Madurai, featuring a majestic Kangayam bull and its handler at the traditional Vaadivasal during the Pongal festival season.

### Tools Used

- ChatGPT – Image generation
- Hailuo AI – Video generation
- Visual Studio Code – JSON prompt development
- Git and GitHub – Version control

### Prompt Architecture

The reusable JSON template consists of:

- Subject
- Setting
- Time of day
- Lighting
- Camera shot, lens and angle
- Colour palette
- Visual style
- Aspect ratio
- Avoid instructions

### Experiment 1 – Before the Roar

Generated a cinematic wide establishing shot using the base JSON template.

![Base Image](outputs/image_1_base.webp)

### Experiment 2 – The Golden Hour

**Field modified:** `setting.time_of_day`

- Original: Early morning shortly after sunrise
- Modified: Late afternoon golden hour before sunset

**Observation:** The generated image exhibited warmer lighting, golden highlights and a more dramatic cinematic atmosphere while largely preserving the subject and environment.

![Golden Hour](outputs/image_2_golden_hour.webp)

### Experiment 3 – The Majestic Bull

**Field modified:** `camera.shot` relative to the base template.

- Original: Wide establishing shot
- Modified: Intense close-up

**Observation:** The generated image emphasized the bull's facial features, expressive eyes, horns and traditional decorations.

![Close-up](outputs/image_3_closeup.webp)

### Experiment 4 – The Roar Begins

Extended the original JSON template by introducing a `motion` object containing:

- Subject motion
- Camera movement
- Environmental motion
- Temporal consistency instructions
- Video duration
- Reference image instructions

The resulting cinematic video depicts the bull and its handler moving forward from the Vaadivasal.

[Watch the generated video](outputs/jallikattu_video.mp4)

### Technical Observations

- Structured JSON prompting improves prompt organization, modularity and reusability.
- Individual prompt fields can be modified to explore specific visual variations.
- Generative AI outputs are probabilistic rather than strictly deterministic.
- Negative prompting helps discourage unwanted visual elements but does not guarantee their exclusion.
- Temporal consistency is important for maintaining subject identity across video frames.
- Prompt instructions cannot always override application-level controls.
- The video output differed from the requested aspect ratio and retained the generation platform's watermark.

### Key Learnings

- JSON-based structured prompting
- Multimodal AI
- Diffusion model fundamentals
- Latent space and prompt conditioning
- Camera composition and cinematic lighting
- Controlled prompt experimentation
- Cultural specificity in generative AI
- Image-to-video generation
- Temporal consistency
- Reusable and extensible prompt design

### Conclusion

This assignment demonstrates how a single structured JSON template can be reused and extended to generate multiple visual outputs while maintaining a consistent creative direction.

The project also highlights the importance of validating AI-generated outputs rather than assuming that every prompt instruction will be followed precisely.

---

Part of my AI Engineering Learning Journey.