
# AI-Powered LinkedIn Post Approval Workflow

## Week 4 – Day 2 | Social Eagle AI Engineering

An AI-powered content automation workflow built using n8n that generates, reviews, validates, and corrects LinkedIn posts before submitting them for human approval and storing approved content in Google Sheets.

The workflow combines multi-agent AI orchestration, deterministic validation, feedback-driven self-correction, bounded retry mechanisms, and Human-in-the-Loop (HITL) approval.

---

## 1. Problem Statement

Creating professional LinkedIn content manually involves multiple repetitive activities:

- Content generation
- Content review and refinement
- Formatting and quality validation
- Human approval
- Content storage and tracking

AI-generated content may also fail to follow specific requirements consistently, making direct reliance on LLM outputs unreliable.

This project addresses these challenges through an automated content generation and approval pipeline with deterministic safeguards and human oversight.

---

## 2. Project Objectives

- Accept a LinkedIn post topic through a web form.
- Generate professional content using a Writer AI Agent.
- Improve content quality using a Reviewer AI Agent.
- Validate measurable content requirements programmatically.
- Automatically correct invalid AI-generated content.
- Prevent infinite correction loops.
- Obtain human approval through Gmail.
- Store only approved LinkedIn posts in Google Sheets.

---

## 3. Technology Stack

| Technology | Purpose |
|---|---|
| n8n | Workflow automation and orchestration |
| OpenAI GPT-4.1 Mini | AI content generation, review and correction |
| JavaScript | Deterministic validation and state management |
| n8n Form Trigger | User input collection |
| Gmail | Human-in-the-Loop approval |
| Google Sheets | Approved content storage |
| Hostinger VPS | Self-hosted n8n environment |
| GitHub | Version control and documentation |

---

## 4. Workflow Architecture

```mermaid
flowchart TD
    A[Form Trigger] --> B[Writer AI Agent]
    B --> C[Reviewer AI Agent]
    C --> D[Validate LinkedIn Post]
    D --> E{Is Post Valid?}

    E -->|No| F{Can Retry?}
    F -->|Yes| G[Correction AI Agent]
    G --> H[Preserve Retry State]
    H --> D

    F -->|No| I[Correction Attempts Exhausted]

    E -->|Yes| J[Gmail Human Approval]
    J --> K{Is Post Approved?}

    K -->|Yes| L[Save to Google Sheets]
    K -->|No| M[End Workflow]

    style D fill:#1e40af,color:#fff
    style G fill:#7c3aed,color:#fff
    style J fill:#d97706,color:#fff
    style L fill:#15803d,color:#fff
    style I fill:#dc2626,color:#fff
```

---

## 5. Workflow Components

### 5.1 Form Trigger

Collects the LinkedIn post topic from the user through an n8n web form.

Example input:

```json
{
  "Topic": "How AI is transforming SAP consulting"
}
```

### 5.2 Writer AI Agent

Generates the initial LinkedIn post based on the submitted topic.

Content requirements:

- Compelling opening hook
- 120–150 words
- Professional and authentic tone
- Short and readable paragraphs
- Exactly one relevant call to action
- Maximum three hashtags
- No fabricated statistics or personal achievements

### 5.3 Reviewer AI Agent

Acts as a professional content quality reviewer.

Evaluates the generated draft against six criteria:

1. Hook strength
2. Clarity and readability
3. Call-to-action effectiveness
4. Topic relevance
5. Originality
6. Practical value

The agent improves weak sections while preserving relevant content and returns only the revised LinkedIn post.

### 5.4 Deterministic Validation

A JavaScript validation layer verifies measurable content requirements independently of the LLM.

Validation rules:

| Validation Rule | Requirement |
|---|---|
| Empty content | Not allowed |
| Minimum word count | 120 |
| Maximum word count | 150 |
| Maximum hashtags | 3 |

The validation node returns structured feedback instead of immediately terminating the workflow.

Example validation output:

```json
{
  "word_count": 107,
  "hashtag_count": 3,
  "is_valid": false,
  "validation_status": "Failed",
  "validation_errors": [
    "Word count must be between 120 and 150. Actual: 107"
  ],
  "retry_count": 0,
  "max_retries": 2,
  "can_retry": true
}
```

This structured output enables conditional routing and automated correction.

### 5.5 Correction AI Agent

Receives the invalid LinkedIn post along with deterministic validation feedback.

The correction agent receives:

- Original topic
- Current LinkedIn post
- Actual word count
- Actual hashtag count
- Validation errors
- Required word-count adjustment
- Current correction attempt

Instead of regenerating content blindly, the agent performs targeted corrections based on identified violations.

The corrected post is then sent back to the validation layer.

### 5.6 Retry State Management

AI Agent nodes typically return their generated output without preserving all incoming workflow metadata.

A dedicated JavaScript node preserves:

- Original topic
- Corrected content
- Current retry count
- Maximum retry limit

The retry counter is incremented after each correction attempt.

This prevents the counter from resetting during repeated AI executions.

### 5.7 Bounded Self-Correction Loop

The workflow permits a maximum of two automatic correction attempts.

| Attempt | Retry Count | Action |
|---|---:|---|
| Initial validation | 0 | Validate reviewed post |
| First correction | 1 | Revalidate corrected post |
| Second correction | 2 | Perform final validation |
| Retries exhausted | 2 | Stop execution if still invalid |

If validation succeeds at any stage, the workflow exits the correction loop immediately.

If both correction attempts fail, the Stop And Error node is designed to terminate execution with meaningful validation error details.

### 5.8 Human-in-the-Loop Approval

Only posts that pass deterministic validation are submitted for human approval.

The Gmail approval email contains:

- Original topic
- Complete proposed LinkedIn post
- Word count
- Hashtag count
- Number of correction attempts
- Validation status
- Approve and Decline buttons

The workflow pauses while waiting for a human response.

A maximum waiting period of one day is configured.

Example approval response:

```json
{
  "data": {
    "approved": true,
    "respondedAt": "2026-12-30T09:35:01.573Z"
  }
}
```

### 5.9 Approval Decision Routing

The workflow uses a strict Boolean approval check.

```javascript
{{ $json.data?.approved === true }}
```

Only an explicit Boolean `true` permits the workflow to continue to Google Sheets.

Rejected, missing, or unexpected approval values are designed to follow the non-persistence path.

This implements a fail-closed approval mechanism.

### 5.10 Google Sheets Integration

Approved posts are appended to a centralized Google Sheet.

Spreadsheet:

`LinkedIn Post Approval Tracker`

Worksheet:

`Approved Posts`

| Column | Description |
|---|---|
| Date | Human approval date in IST |
| Topic | Original user-submitted topic |
| Final Post | Validated LinkedIn post submitted for approval |
| Status | Approved |

The workflow uses n8n item linking to retrieve the validated post associated with the approval response.

---

## 6. Key Engineering Enhancements

Beyond the original assignment requirements, the following enhancements were implemented.

| Enhancement | Purpose |
|---|---|
| Multi-Agent Orchestration | Separates content generation, review and correction responsibilities |
| Deterministic Validation | Enforces measurable requirements independently of AI |
| Feedback-Driven Self-Correction | Provides actionable validation feedback to the correction agent |
| Bounded Retry Mechanism | Prevents infinite correction loops |
| Workflow State Management | Preserves metadata across AI executions |
| Conditional Routing | Controls workflow execution based on validation results |
| Fail-Closed Approval | Requires explicit human approval before persistence |
| Structured Error Handling | Provides meaningful failure information |
| Human-in-the-Loop | Maintains human control over final content |
| Item Linking | Retrieves content associated with the current approval execution |

---

## 7. Why Deterministic Validation?

During development, the Reviewer AI Agent repeatedly generated posts below the required minimum word count despite explicit prompt instructions.

Observed examples included:

- 115 words
- 107 words

This demonstrated that prompt engineering alone cannot guarantee compliance with measurable business rules.

Instead of repeatedly modifying the prompt, the workflow was enhanced with a deterministic JavaScript validation layer and an automated correction mechanism.

The resulting design separates responsibilities:

| Component | Responsibility |
|---|---|
| LLM | Content generation and intelligent correction |
| JavaScript | Deterministic rule enforcement |
| n8n | Workflow orchestration and execution control |
| Human | Final content approval |

This hybrid approach combines the flexibility of generative AI with predictable programmatic safeguards.

---

## 8. Testing and Results

### Observed Successful Validation

```json
{
  "word_count": 132,
  "hashtag_count": 3,
  "is_valid": true,
  "validation_status": "Passed",
  "validation_errors": [],
  "retry_count": 0,
  "max_retries": 2,
  "can_retry": false
}
```

A valid first-attempt output bypasses the correction agent, avoiding unnecessary LLM calls.

### Testing Summary

| Test Scenario | Result |
|---|---|
| Form submission | Passed |
| AI content generation | Passed |
| AI content review | Passed |
| Invalid word-count detection | Passed |
| Automatic correction workflow | Passed |
| Retry counter preservation | Passed |
| First-attempt validation success | Passed |
| Gmail approval email delivery | Passed |
| Human approval response | Passed |
| Google Sheets persistence | Passed |
| Decline scenario | Implemented, not tested |
| Retry exhaustion | Implemented, not tested end-to-end |
| Approval timeout | Configured, not tested |
| Exact email-to-sheet content comparison | Not independently verified |

The successful approval scenario was executed end-to-end.

No generalized accuracy, latency reduction, or cost reduction benchmarks were measured.

---

## 9. Screenshots

### Complete Workflow

Add the complete n8n workflow screenshot here.

<!-- ![Workflow Architecture](screenshots/workflow.png) -->

### Gmail Approval Request

Add the Gmail approval email screenshot here.

<!-- ![Gmail Approval](screenshots/gmail_approval.png) -->

### Google Sheets Output

Add the approved LinkedIn post stored in Google Sheets here.

<!-- ![Google Sheets Output](screenshots/google_sheets_output.png) -->

---

## 10. Project Structure

```text
Day 2 - LinkedIn Post Approval Workflow/
│
├── README.md
├── linkedin_post_approval_workflow.json
│
└── screenshots/
    ├── workflow.png
    ├── gmail_approval.png
    └── google_sheets_output.png
```

---

## 11. Setup and Execution

### Prerequisites

- Running n8n instance
- OpenAI API credentials
- Gmail OAuth credentials
- Google Sheets OAuth credentials
- Publicly reachable n8n webhook URL for email approval responses

### Setup Instructions

1. Import the workflow JSON into n8n.
2. Configure OpenAI credentials for all three AI agents.
3. Configure Gmail credentials.
4. Configure Google Sheets credentials.
5. Create a spreadsheet named `LinkedIn Post Approval Tracker`.
6. Create a worksheet named `Approved Posts`.
7. Add the columns: Date, Topic, Final Post, Status.
8. Select the spreadsheet and worksheet in the Google Sheets node.
9. Configure the approval recipient email address.
10. Verify the approval waiting period and retry limit.
11. Ensure no intermediate test data remains pinned.
12. Execute the workflow and submit a topic through the form.
13. Review the generated LinkedIn post received through Gmail.
14. Approve the post to save it to Google Sheets.

---

## 12. Security Considerations

- API credentials are managed through the n8n credential store.
- User input is treated as untrusted content in AI prompts.
- AI-generated content is HTML-escaped before email rendering.
- Explicit human approval is required before persistence.
- Correction attempts are bounded to prevent uncontrolled AI execution.
- API keys, OAuth tokens and approval links must not be committed to GitHub.

The workflow is a learning implementation and has not undergone a comprehensive production security assessment.

---

## 13. Current Limitations

- Deterministic validation checks content length, hashtag count and empty content, not factual accuracy.
- Hook quality, relevance and CTA effectiveness rely on AI review and human judgment.
- AI correction may still fail within the configured retry limit.
- Approval rejection and timeout paths require additional testing.
- Duplicate prevention across repeated executions is not implemented.
- Public form authentication and abuse prevention require further consideration.
- The workflow does not automatically publish posts to LinkedIn.

---

## 14. Future Enhancements

- Automated content quality evaluation
- Structured reviewer scoring
- Factual verification and source grounding
- Duplicate content detection
- Approval audit trail
- Token usage and cost monitoring
- Workflow execution analytics
- Form authentication and rate limiting
- Multiple approver support
- Approval reminder notifications
- LinkedIn publishing integration
- Scheduled content generation
- Content performance analytics

---

## 15. Key Learnings

Through this project, I gained practical experience in:

- Multi-agent AI workflow design
- Prompt engineering and its limitations
- Deterministic versus probabilistic execution
- Feedback-driven AI self-correction
- Bounded retry mechanisms
- Workflow state management
- Conditional branching
- n8n item linking
- Human-in-the-Loop architecture
- Gmail approval automation
- Google Sheets integration
- Fail-closed system design
- Structured error handling

The most important learning from this assignment is that reliable AI applications require more than effective prompts.

Combining AI reasoning with deterministic validation, controlled execution and human oversight creates a more predictable and trustworthy automation workflow.

---

## Author

**Diveeth S**

SAP Business Process Consultant | AI Engineering Learner

**Social Eagle AI Engineering – Week 4, Day 2**

---

*Built as part of my AI Engineering learning journey, exploring intelligent automation, multi-agent systems and reliable AI application design.*
