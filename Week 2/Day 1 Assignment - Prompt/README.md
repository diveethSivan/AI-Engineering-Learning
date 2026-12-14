# Week 2 – Day 1: Prompt Engineering

## Project: Reusable 7-Day South Indian Vegetarian Meal Plan Prompt

### Objective

Design, execute and refine a reusable prompt that generates a structured seven-day South Indian vegetarian meal plan based on a configurable user profile.

### Prompt Engineering Techniques Used

- RTCFR Framework
- Role Prompting
- Contextual Prompting
- Few-shot Prompting
- Structured Prompting
- Negative Prompting
- Prompt Parameterization
- Constraints and Guardrails
- Iterative Prompt Refinement

### Tools Used

- ChatGPT
- Visual Studio Code
- Markdown
- Git and GitHub

### Execution Results

| Parameter | Run 1 | Run 2 |
|---|---|---|
| Age | 30 | 35 |
| Activity Level | Moderately Active | Sedentary |
| Allergies | None | Peanuts |
| Food Dislikes | Mushrooms | Brinjal |
| Weekday Cooking Time | 30 minutes | 20 minutes |
| Meal Entries | 28 | 28 |
| Explicit Peanut-Containing Meals | 5 | 0 |
| Dish and Portion Consistency | Minor Issues | Improved |

### Prompt Refinements

After evaluating the first execution, I refined the prompt to improve semantic consistency between the Dish and Portion columns, clarify advance preparation requirements and strengthen allergen-related guardrails.

The second execution successfully adapted the meal recommendations based on the modified user profile while maintaining the expected output structure.

### Key Learnings

- Prompt Engineering does not modify learned model parameters.
- Separating static instructions and dynamic inputs improves reusability.
- Few-shot examples guide model behaviour through in-context learning.
- Strong prompts improve instruction compliance but do not guarantee accuracy.
- Production AI applications require application-level validation in addition to prompt-level guardrails.
- Iterative testing and refinement are essential for reliable AI applications.

### Disclaimer

This project is an educational Prompt Engineering exercise. The generated meal plans are AI-generated drafts and are not professional dietary advice or certified allergen-free recommendations.