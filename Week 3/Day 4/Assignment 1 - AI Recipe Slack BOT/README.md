# 🍽️ AI Recipe Bot – Slack Automation using n8n

## 📌 Project Overview

AI Recipe Bot is an event-driven AI automation workflow that generates recipe ingredient lists based on user requests in Slack.

Users can enter a recipe name in a dedicated Slack channel, and the bot automatically processes the request using OpenAI GPT-4.1 mini and returns a formatted ingredient list with quantities, measurement units and serving sizes.

The workflow is built using n8n and deployed on a self-hosted Hostinger VPS.

## 🎯 Project Objectives

- Build an AI-powered Slack bot using n8n.
- Implement event-driven workflow automation.
- Integrate Slack APIs with a Large Language Model.
- Generate recipe ingredients dynamically.
- Prevent recursive bot responses.
- Deploy an automated workflow using production webhooks.

## ✨ Features

- Automatic Slack message detection.
- AI-powered ingredient generation.
- Dynamic recipe name extraction.
- Default serving size of two people.
- Support for user-specified serving sizes through prompting.
- Ingredient quantities and measurement units.
- Slack-compatible message formatting.
- Human-message filtering for bot-loop prevention.
- Dynamic response channel mapping.
- Production webhook integration.
- Clean responses without n8n attribution.
- Self-hosted workflow execution.

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| n8n | Workflow orchestration and automation |
| Slack API | Messaging and event integration |
| OpenAI GPT-4.1 mini | AI-powered ingredient generation |
| Hostinger VPS | Self-hosted deployment |
| OAuth | Slack API authentication |
| Webhooks | Event-driven communication |
| JavaScript Expressions | Data extraction, mapping and validation |

## 🏗️ System Architecture

```mermaid
flowchart TD
    A[User sends recipe name in Slack] --> B[Slack Trigger]
    B --> C{Filter Human Messages}
    C -->|Valid human message| D[Extract Recipe Details]
    C -->|Bot or invalid message| X[Discard Event]
    D --> E[Basic LLM Chain]
    F[OpenAI GPT-4.1 mini] -.-> E
    E --> G[Send Recipe to Slack]
    G --> H[Display Ingredient List]
```

## ⚙️ Workflow Components

### 1. Slack Trigger

Listens for new messages posted in the configured Slack channel.

The trigger receives information such as:

- Message text
- Channel ID
- User ID
- Message timestamp
- Event type

### 2. Filter Human Messages

Validates incoming Slack events before passing them to the LLM.

The filter is designed to prevent bot-generated messages, empty messages and unsupported message events from triggering additional AI requests.

```javascript
{{ $json.type === 'message' && !!$json.user && !$json.bot_id && !$json.subtype && typeof $json.text === 'string' && $json.text.trim().length > 0 }}
```

This safeguard helps prevent recursive bot responses and unnecessary API consumption.

### 3. Extract Recipe Details

Uses the Edit Fields node to extract and map the required information.

| Output Field | Source Expression |
|---|---|
| recipe_name | `{{ $json.text }}` |
| channel_id | `{{ $json.channel }}` |
| user_id | `{{ $json.user }}` |
| message_ts | `{{ $json.ts }}` |

Example output:

```json
{
  "recipe_name": "Chicken Biryani",
  "channel_id": "CHANNEL_ID",
  "user_id": "USER_ID",
  "message_ts": "MESSAGE_TIMESTAMP"
}
```

### 4. Generate Recipe Ingredients

Uses the Basic LLM Chain connected to the OpenAI Chat Model.

Model configuration:

| Parameter | Value |
|---|---|
| Model | GPT-4.1 mini |
| Temperature | 0.3 |
| Responses API | Enabled |
| Default Servings | 2 |

The LLM generates ingredient lists based on the user's recipe request.

### 5. Send Recipe to Slack

Sends the AI-generated response to the originating Slack channel.

Dynamic channel mapping:

```javascript
{{ $('Extract Recipe Details').first().json.channel_id }}
```

Generated message mapping:

```javascript
{{ $json.text }}
```

The default n8n workflow attribution is disabled to provide a cleaner user experience.

## 🧠 Prompt Engineering

The following prompt is used to guide the LLM:

```text
You are a professional cooking assistant.

Your task is to provide the ingredients required to prepare
the recipe requested by the user.

Recipe request: {{ $json.recipe_name }}

Instructions:
- Identify the requested recipe.
- Provide a clear list of ingredients with appropriate quantities.
- Default to 2 servings unless the user specifies otherwise.
- Include measurement units for each ingredient.
- Do not provide cooking instructions.
- If the recipe is unclear, ask for clarification.
- If the request is unrelated to recipes, politely ask the
  user to enter a recipe name.
- Keep the response concise and suitable for Slack.
- Use Slack-compatible formatting with single asterisks
  for bold headings and bullet points for ingredients.

Response format:

🍽️ *Recipe Name*

*Servings:* Number of people

*Ingredients Required:*
• Ingredient - Quantity
• Ingredient - Quantity
```

## 💬 Sample Input and Output

### User Input

```text
Chicken Biryani
```

### AI Recipe Bot Response

🍽️ **Chicken Biryani**

**Servings:** 2

**Ingredients Required:**

- Basmati rice – 1 cup
- Chicken – 300 grams
- Onion – 1 medium
- Tomato – 1 medium
- Yogurt – ¼ cup
- Ginger-garlic paste – 1 tablespoon
- Green chilies – 2
- Coriander leaves – 2 tablespoons
- Mint leaves – 2 tablespoons
- Biryani masala – 1 tablespoon
- Turmeric powder – ¼ teaspoon
- Red chili powder – ½ teaspoon
- Whole spices – 1 teaspoon mixed
- Ghee or oil – 2 tablespoons
- Water – 1¼ cups
- Salt – to taste

Ingredient quantities may vary between LLM responses.

## 📂 Project Structure

```text
AI Recipe Bot - Slack Automation/
│
├── workflow.json
├── README.md
│
└── screenshots/
    ├── workflow.png
    ├── chicken_biryani_response.png
    └── curd_rice_response.png
```

## 🚀 Setup and Installation

### Prerequisites

- Running n8n instance
- Slack workspace
- Slack App
- OpenAI API key
- Publicly accessible HTTPS webhook endpoint

### Step 1 – Import the Workflow

1. Open your n8n instance.
2. Create a new workflow.
3. Import the `workflow.json` file.
4. Review the workflow nodes.

### Step 2 – Configure Slack App

1. Create an application at https://api.slack.com/apps.
2. Navigate to OAuth & Permissions.
3. Configure the required Bot Token Scopes.

| OAuth Scope | Purpose |
|---|---|
| channels:history | Receive public channel messages |
| channels:read | Access public channel information |
| chat:write | Send bot responses |

4. Install the application into your workspace.
5. Create a dedicated Slack channel.
6. Add the bot to the channel.
7. Retrieve the Bot User OAuth Token and Signing Secret.

### Step 3 – Configure n8n Credentials

Create or configure the following credentials in n8n:

- Slack API credentials
- OpenAI API credentials

Associate the credentials with their respective workflow nodes.

Update the Slack Trigger with your own channel ID.

### Step 4 – Configure Slack Event Subscriptions

1. Disable Socket Mode for HTTP webhook integration.
2. Enable Event Subscriptions in the Slack App.
3. Subscribe to the `message.channels` bot event.
4. Publish the n8n workflow after verifying its safeguards.
5. Copy the Production Webhook URL from the Slack Trigger.
6. Configure it as the Slack Request URL.
7. Verify the URL and save the changes.

### Step 5 – Test the Workflow

Open the configured Slack channel and enter a recipe name.

The workflow should automatically generate and deliver the ingredient list.

## 🔄 Test vs Production Webhooks

| Feature | Test Webhook | Production Webhook |
|---|---|---|
| URL path | `/webhook-test/` | `/webhook/` |
| Execution | Temporary test listener | Automatic when published |
| Purpose | Development and debugging | Continuous automation |
| Manual intervention | Required to start listening | Not required for each message |

## 🧪 Testing and Results

| Test Scenario | Expected Result | Status |
|---|---|---|
| Chicken Biryani | Ingredient list generated | Passed |
| Curd Rice | Ingredient list generated | Passed |
| Slack message delivery | Bot posts formatted response | Passed |
| Dynamic channel mapping | Channel ID resolved | Passed |
| Human-message filter | Valid message accepted | Passed |
| n8n attribution removal | Clean Slack response | Passed |
| Custom serving sizes | Adjusted ingredient quantities | Pending verification |
| Unrelated requests | Polite redirection | Pending verification |
| Bot-generated messages | No additional LLM call | Pending verification |
| Empty or unsupported events | Event discarded | Pending verification |

## 🔐 Security Considerations

- Store API keys and OAuth tokens securely in n8n credentials.
- Never commit credentials or signing secrets to GitHub.
- Validate incoming Slack requests using the Signing Secret.
- Restrict the workflow to the intended Slack channel.
- Apply the principle of least privilege when configuring OAuth scopes.
- Revoke and replace any exposed credentials.
- Review exported workflow JSON and screenshots before publishing.

## 📚 Key Learnings

- Event-driven workflow architecture.
- Slack API integration and OAuth authentication.
- Webhook configuration and verification.
- Test and production webhook differences.
- Dynamic JSON extraction and expression-based mapping.
- Prompt engineering for domain-specific AI responses.
- LLM integration using n8n Basic LLM Chain.
- Bot-loop prevention.
- Self-hosted workflow deployment.

## ⚠️ Current Limitations

- Recipe information is generated using LLM knowledge rather than a verified recipe database.
- Ingredient quantities are not independently validated.
- Conversation history is not maintained.
- Repeated requests may generate additional LLM calls.
- Slack event retries are not yet explicitly deduplicated.
- Advanced error handling and rate limiting are not implemented.
- Dietary restrictions and allergy preferences are not independently validated.

## 🔮 Future Enhancements

- [ ] Thread-based Slack replies
- [ ] Structured LLM output
- [ ] Advanced input validation
- [ ] Recipe caching
- [ ] Slack event deduplication
- [ ] Error handling and retry mechanisms
- [ ] Token usage and cost monitoring
- [ ] Rate limiting
- [ ] Dietary and allergy preferences
- [ ] Conversation memory

These enhancements are planned for a future iteration.

## 📈 Project Outcome

Successfully implemented an AI-powered recipe ingredient generation workflow integrating Slack, n8n and OpenAI.

The project demonstrates how event-driven automation and Large Language Models can be combined to deliver an interactive application hosted on a self-managed server.

## 👨‍💻 Author

**Diveeth S**

Developed as part of the Social Eagle AI Engineering learning journey.

---

⭐ Learning AI Engineering through practical implementation and continuous improvement.
