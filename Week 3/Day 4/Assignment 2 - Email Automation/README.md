# Student Enrollment Report – Email Automation

## Project Overview

An automated student enrollment reporting system built using n8n, Google Sheets, JavaScript, and Gmail.

The workflow automatically retrieves student enrollment data from Google Sheets, cleans and processes the records, calculates enrollment statistics, generates a professionally formatted HTML report, and delivers it through email every day at 9 AM IST.

The entire workflow is deployed on a self-hosted n8n instance running on a Hostinger VPS, enabling scheduled execution without manual intervention.

## Problem Statement

Manually reviewing student enrollment records, calculating enrollment statistics, preparing reports, and distributing them through email is repetitive, time-consuming, and prone to human errors.

This project automates the entire reporting process, ensuring consistent and timely delivery of enrollment information.

## Objectives

- Automatically retrieve student enrollment data from Google Sheets.
- Clean and normalize incoming data.
- Calculate enrollment statistics based on student status.
- Generate a professionally formatted HTML email report.
- Automatically deliver the report through Gmail.
- Schedule daily execution without manual intervention.

## Tech Stack

| Technology | Purpose |
|---|---|
| n8n | Workflow orchestration and automation |
| Google Sheets | Student enrollment data source |
| JavaScript | Data cleaning, aggregation and report generation |
| HTML & CSS | Email report design and formatting |
| Gmail API | Automated email delivery |
| Google Cloud Console | API configuration |
| OAuth 2.0 | Secure authentication |
| Hostinger VPS | Self-hosted workflow deployment |
| GitHub | Version control and project documentation |

## Workflow Architecture

```mermaid
flowchart TD
    A[Schedule Trigger - Daily 9 AM IST]
    B[Google Sheets - Get Rows]
    C[JavaScript - Generate Email Report]
    D[Gmail - Send Enrollment Report]
    E[Recipient Inbox]

    A --> B
    B --> C
    C --> D
    D --> E
```

## Workflow Components

### 1. Schedule Trigger

Automatically initiates the workflow every day at 9 AM IST.

Configuration:

- Trigger Interval: Days
- Days Between Triggers: 1
- Trigger Hour: 9 AM
- Trigger Minute: 0
- Timezone: Asia/Kolkata

### 2. Google Sheets – Get Rows

Retrieves the latest student enrollment records from Google Sheets.

The source dataset contains the following fields:

| Field | Description |
|---|---|
| Student_ID | Unique student identifier |
| Name | Student name |
| Course | Enrolled course |
| Status | Current enrollment status |

Supported enrollment statuses:

- Confirmed
- Pending
- Cancelled

### 3. JavaScript – Generate Email Report

Processes all incoming student records in a single execution.

Responsibilities:

- Normalize column names.
- Remove unwanted leading and trailing spaces.
- Process student enrollment records.
- Calculate total student enrollments.
- Calculate confirmed, pending and cancelled enrollments.
- Track other enrollment statuses.
- Generate a dynamic report date.
- Generate a dynamic email subject.
- Build a formatted HTML email body.
- Consolidate multiple input records into a single report.

### 4. Gmail – Send Enrollment Report

Delivers the generated HTML report to the configured recipient using the Gmail API.

Configuration:

- Resource: Message
- Operation: Send
- Email Type: HTML
- Subject: Dynamic expression
- Message Body: Dynamic expression

Subject expression:

```javascript
{{ $json.subject }}
```

Message expression:

```javascript
{{ $json.body }}
```

## Key Features

- Fully automated daily email reporting.
- Real-time retrieval of the latest available Google Sheets data at execution time.
- Dynamic enrollment statistics.
- Data cleaning and column normalization.
- Professionally formatted HTML email reports.
- Colour-coded enrollment statuses.
- Dynamic report date and email subject.
- Secure OAuth 2.0 authentication.
- Timezone-aware scheduling.
- Self-hosted cloud deployment.
- No dependency on Large Language Models.

## Sample Input

| Student ID | Name | Course | Status |
|---|---|---|---|
| STU1001 | Arun | Python | Confirmed |
| STU1002 | Priya | AI Engineering | Confirmed |
| STU1003 | Manoj | Data Science | Pending |
| STU1004 | Divya | Python | Confirmed |
| STU1005 | Karthik | AI Engineering | Pending |
| STU1006 | Rahul | Python | Cancelled |
| STU1007 | Sneha | AI Engineering | Confirmed |
| STU1008 | Vijay | Data Science | Pending |
| STU1009 | Anitha | Python | Confirmed |
| STU1010 | Surya | AI Engineering | Confirmed |

## Sample Output

### Enrollment Summary

| Metric | Count | Percentage |
|---|---:|---:|
| Total Enrollments | 10 | 100% |
| Confirmed | 6 | 60% |
| Pending | 3 | 30% |
| Cancelled | 1 | 10% |
| Other | 0 | 0% |

### Generated JSON Summary

```json
{
  "summary": {
    "total": 10,
    "confirmed": 6,
    "pending": 3,
    "cancelled": 1,
    "other": 0
  }
}
```

### Generated Email Subject

```text
Student Enrollment Report - 26 Dec 2026
```

The report date is dynamically generated during each workflow execution.

### Email Report Features

- Professional header with report date.
- Enrollment summary dashboard.
- Detailed student enrollment table.
- Green colour for confirmed enrollments.
- Orange colour for pending enrollments.
- Red colour for cancelled enrollments.
- Automated report footer.

## Project Screenshots

### n8n Workflow

![n8n Workflow](screenshots/workflow.png)

### Google Sheets Data Source

![Google Sheets](screenshots/google_sheets.png)

### Generated HTML Email Report

![Email Report](screenshots/email_report.png)

### Successful Workflow Execution

![Successful Execution](screenshots/successful_execution.png)

## Project Structure

```text
Student Enrollment Report - Email Automation/
│
├── workflow.json
├── README.md
│
└── screenshots/
    ├── workflow.png
    ├── google_sheets.png
    ├── email_report.png
    └── successful_execution.png
```

## Setup and Installation

### Prerequisites

- Running n8n instance.
- Google account.
- Google Cloud project.
- Google Sheets API enabled.
- Google Drive API enabled for document discovery.
- Gmail API enabled.
- OAuth 2.0 credentials.
- Google Sheets document containing enrollment records.

### Step 1: Import the Workflow

1. Open your n8n instance.
2. Create a new workflow.
3. Select Import from File.
4. Import the provided `workflow.json` file.

### Step 2: Configure Google Cloud

1. Create or select an existing Google Cloud project.
2. Enable the Google Sheets API.
3. Enable the Google Drive API.
4. Enable the Gmail API.
5. Configure the OAuth consent screen.
6. Create OAuth 2.0 client credentials.
7. Configure the OAuth redirect URL provided by n8n.

### Step 3: Configure n8n Credentials

Create and authenticate the following credentials:

- Google Sheets OAuth 2.0 credential.
- Gmail OAuth 2.0 credential.

Assign the respective credentials to the workflow nodes.

### Step 4: Configure Google Sheets

- Select the student enrollment spreadsheet.
- Select the appropriate sheet.
- Ensure the required column headers are available.

### Step 5: Configure Gmail

- Enter the intended recipient email address.
- Configure the dynamic subject expression.
- Configure the dynamic HTML message expression.

### Step 6: Configure Scheduling

Set the Schedule Trigger to execute daily at 9 AM.

Configure the workflow timezone as:

```text
Asia/Kolkata
```

### Step 7: Test and Publish

- Execute the workflow manually.
- Verify the generated enrollment statistics.
- Verify email delivery and HTML formatting.
- Test automatic scheduled execution.
- Publish the workflow with the intended daily schedule.

## Execution Results

| Metric | Result |
|---|---|
| Input Records | 10 |
| Generated Reports | 1 per execution |
| Workflow Nodes | 4 |
| Confirmed Enrollments | 6 |
| Pending Enrollments | 3 |
| Cancelled Enrollments | 1 |
| Email Delivery | Successful |
| HTML Rendering | Verified |
| Scheduled Execution | Verified |
| Workflow Deployment | Hostinger VPS |
| LLM API Calls | 0 |
| LLM Token Consumption | 0 |

## Why No LLM Was Used

Although Large Language Models are powerful for understanding unstructured information and generating intelligent responses, this use case primarily involves deterministic operations.

The required operations include:

- Data retrieval.
- Data cleaning.
- Record counting.
- Status classification based on existing values.
- HTML report generation.
- Scheduled email delivery.

JavaScript and rule-based automation are sufficient to perform these operations.

This approach provides:

- Predictable and consistent results.
- No LLM hallucination risks.
- Zero LLM token consumption.
- Reduced external dependencies.
- Simpler debugging and maintenance.

The key architectural learning is that not every automation problem requires Artificial Intelligence. Technology should be selected based on the actual business requirements.

## Security Considerations

- Google APIs are authenticated using OAuth 2.0.
- Credentials are managed through n8n's credential management system.
- Access tokens and client secrets must not be committed to GitHub.
- Personal email addresses and sensitive student information should be removed from public workflow exports and screenshots.
- Reports should only be delivered to authorized recipients.
- Google OAuth credential validity should be monitored.

## Current Limitations

- The workflow depends on Google Sheets and Gmail API availability.
- The workflow requires the VPS and n8n service to remain operational.
- Repeated executions can generate duplicate emails.
- Advanced error handling and retry mechanisms are not yet implemented.
- Historical reporting and trend analysis are not currently supported.

## Future Enhancements

- Course-wise enrollment statistics.
- Enrollment confirmation rate analysis.
- Daily, weekly and monthly reporting.
- Historical enrollment trend analysis.
- Comparison with previous reports.
- Automatic detection of enrollment status changes.
- Duplicate email prevention using idempotency.
- Data validation and exception handling.
- Automated failure notifications through Slack.
- Configurable email recipients.
- PDF and CSV report attachments.
- Centralized execution monitoring and audit logging.
- Optional AI-generated business insights where meaningful.

## Key Learnings

- Building scheduled automation workflows using n8n.
- Integrating Google Sheets and Gmail APIs.
- Configuring OAuth 2.0 authentication.
- Processing multiple records using JavaScript.
- Implementing data cleaning and normalization.
- Performing deterministic data aggregation.
- Generating dynamic HTML email reports.
- Configuring timezone-aware scheduling.
- Publishing workflows on a self-hosted VPS.
- Selecting the appropriate technology based on business requirements.

## Conclusion

This project demonstrates how repetitive business reporting processes can be automated using workflow orchestration, API integration and deterministic data processing.

The solution eliminates manual report preparation for the demonstrated use case and enables consistent, scheduled delivery of student enrollment information.

It also demonstrates that effective automation does not always require an LLM. Traditional programming and rule-based workflows remain valuable components of modern AI and automation engineering.

## Author

**Diveeth S**

SAP Business Process Consultant | AI Engineering Learner

Developed as part of the Social Eagle AI Engineering learning journey.

## Acknowledgements

Social Eagle – AI Engineering Program