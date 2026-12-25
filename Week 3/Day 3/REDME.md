
# Student Enrollment ETL Automation with n8n

## Week 3 - Day 3 | Social Eagle AI Engineering Assignment

## Project Overview

This project implements an automated Extract, Transform, and Load (ETL) pipeline using n8n, self-hosted on a Hostinger VPS.

The workflow extracts raw student enrollment data from Google Drive, performs data cleaning, standardization, validation, duplicate detection, and eligibility filtering, and generates a cleaned CSV file.

The workflow also implements an idempotent file upsert mechanism to prevent duplicate output files during repeated sequential executions.

## Problem Statement

Raw student enrollment data may contain:

- Inconsistent data formats
- Invalid email addresses
- Invalid or missing phone numbers
- Duplicate student enrollment records
- Inconsistent capitalization
- Students with pending fee payments
- Missing field values

Manually processing these records is time-consuming and prone to human errors.

This project automates the data processing pipeline using n8n and JavaScript.

## Project Objectives

- Automate student enrollment data processing.
- Extract CSV data directly from Google Drive.
- Clean and standardize student information.
- Validate email addresses and phone numbers.
- Detect and remove duplicate enrollment records.
- Filter eligible students based on business rules.
- Generate a cleaned CSV file.
- Automatically update existing output files.
- Prevent duplicate file creation during repeated executions.

## Technology Stack

| Technology | Purpose |
|---|---|
| n8n | Workflow orchestration and automation |
| JavaScript | Data transformation and business logic |
| Hostinger VPS | Self-hosted automation environment |
| Google Drive API | Cloud file storage and retrieval |
| OAuth 2.0 | Secure Google Drive authentication |
| JSON | Structured data processing |
| CSV | Input and output file format |
| GitHub | Version control and project documentation |

## Workflow Architecture

```mermaid
flowchart TD
    A[Manual Trigger] --> B[Download File from Google Drive]
    B --> C[Extract CSV Data]
    C --> D[Clean Student Data]
    D --> E[Remove Duplicates]
    E --> F[Filter Eligible Students]
    F --> G[Convert to CSV]
    G --> H[Search Existing Output File]
    H --> I[Prepare File Upsert]
    I --> J{File Exists?}
    J -->|True| K[Update Existing CSV]
    J -->|False| L[Upload New CSV]
```

## ETL Pipeline

### 1. Extract

- Connect to Google Drive using OAuth 2.0.
- Download the raw student enrollment CSV file.
- Extract CSV records into structured JSON objects.
- Pass the extracted records to the transformation stage.

Input file:

`student_enrollment_raw.csv`

### 2. Transform

The transformation stage uses JavaScript and native n8n nodes to perform:

- Whitespace removal
- Student ID standardization
- Student name formatting
- Email normalization
- Email format validation
- Phone number normalization
- Phone number validation
- Course name standardization
- Fee payment status normalization
- City name formatting
- Enrollment date normalization
- Duplicate key generation

Missing or invalid information is not replaced with fabricated values.

### 3. Duplicate Detection

Duplicate enrollment records are identified using a composite key consisting of:

- Normalized email address
- Normalized course name

This allows a student to enroll in multiple courses while preventing duplicate enrollments for the same email and course combination.

Records without valid email addresses are assigned row-specific duplicate keys to avoid incorrectly merging unrelated students.

### 4. Eligibility Filtering

Students are considered eligible when:

- Fee payment status is Yes.
- Email validation is successful.

Phone number validity is recorded separately and is not used as a mandatory eligibility condition.

### 5. Load

- Convert eligible student records into a CSV file.
- Search Google Drive for an existing output file.
- Update the existing file if available.
- Upload a new file if no matching file exists.

Output file:

`student_enrollment_cleaned.csv`

## Workflow Node Breakdown

| No. | Node | Responsibility |
|---|---|---|
| 1 | Manual Trigger | Initiates workflow execution |
| 2 | Download File | Downloads raw CSV from Google Drive |
| 3 | Extract from File | Converts CSV records into JSON |
| 4 | Clean Student Data | Performs JavaScript-based transformations |
| 5 | Remove Duplicates | Removes duplicate enrollment records |
| 6 | Filter Eligible Students | Applies eligibility business rules |
| 7 | Convert to File | Generates the cleaned CSV |
| 8 | Search Files and Folders | Searches for an existing output file |
| 9 | Prepare File Upsert | Combines file metadata and binary content |
| 10 | IF | Determines whether the file exists |
| 11 | Update File | Updates the existing CSV |
| 12 | Upload File | Creates a new CSV when required |

## Idempotency and File Upsert

### Initial Challenge

The original workflow created a new CSV file every time it was executed.

Google Drive allows multiple files with the same name, resulting in duplicate output files and unnecessary storage usage.

### Implemented Solution

A conditional file upsert mechanism was introduced.

Upsert combines two operations:

- Update an existing file.
- Insert or upload a new file when no existing file is found.

```mermaid
flowchart TD
    A[Generate Cleaned CSV] --> B[Search Destination Folder]
    B --> C{Matching Files}
    C -->|Zero| D[Upload New File]
    C -->|One| E[Update Existing File]
    C -->|More Than One| F[Stop Execution with Error]
    E --> G[Preserve Existing File ID]
    D --> H[Create New File ID]
```

### Benefits

- Prevents duplicate output files during sequential executions.
- Preserves the existing Google Drive file ID.
- Maintains the existing file-sharing link.
- Reduces unnecessary storage usage.
- Supports repeatable workflow execution.
- Prevents ambiguous updates when multiple matching files exist.

## Defensive Programming

The workflow includes additional validation to handle unexpected conditions:

- Stops execution when multiple matching output files exist.
- Stops execution when the generated binary CSV is missing.
- Handles empty file search results.
- Restricts file searches to the configured destination folder.
- Separates file creation and update operations.

## Execution Results

| Metric | Result |
|---|---:|
| Total input records | 50 |
| Records processed | 50 |
| Duplicate records removed | 0 |
| Eligible student records | 19 |
| Filtered-out records | 31 |
| Eligibility rate | 38% |
| Total workflow nodes | 12 |

No duplicate enrollment records were identified using the configured composite key in the tested dataset.

Repeated sequential executions were successfully tested to verify the file upsert mechanism.

## Output Data Structure

| Field | Description |
|---|---|
| Student_ID | Standardized student identifier |
| Name | Formatted student name |
| Email | Normalized email address |
| Phone | Normalized phone number |
| Course | Standardized course name |
| Fee_Paid | Normalized payment status |
| City | Formatted city name |
| Enrolled_Date | Normalized enrollment date |
| Email_Valid | Email validation result |
| Phone_Valid | Phone validation result |
| Duplicate_Key | Composite enrollment identifier |

## Project Structure

```text
Day 3 - Student Enrollment ETL Automation/
|
|-- student_enrollment_workflow.json
|-- README.md
|
|-- screenshots/
    |-- workflow.png
    |-- execution_result.png
```

## Setup and Execution

### Prerequisites

- Running n8n instance
- Google account
- Google Cloud project
- Enabled Google Drive API
- Configured Google Drive OAuth 2.0 credentials
- Student enrollment CSV input file

### Installation

1. Download the workflow JSON from this repository.
2. Open your n8n instance.
3. Import the workflow JSON.
4. Configure your Google Drive OAuth credentials.
5. Update the source CSV file ID.
6. Configure the destination Google Drive folder.
7. Update the folder ID in the file search query.
8. Save the workflow.
9. Click Execute Workflow.
10. Verify the cleaned CSV in Google Drive.

The workflow uses a Manual Trigger and does not require publishing for manual execution.

## Workflow Screenshots

### Complete Workflow Architecture

![Workflow Architecture](screenshots/workflow.png)

### Successful Execution

![Execution Result](screenshots/execution_result.png)

## Why an LLM Was Not Used

Although this project is part of an AI Engineering learning journey, the data transformation requirements are deterministic and rule-based.

JavaScript and native n8n nodes were selected instead of an LLM because they provide:

- Predictable and consistent results
- Lower execution costs
- Reduced processing latency
- Easier debugging and maintenance
- No LLM hallucination risk
- Greater control over business rules

This demonstrates the importance of selecting the appropriate technology rather than introducing AI unnecessarily.

## Key Learnings

- ETL pipeline design
- Low-code workflow automation
- Self-hosted n8n deployment
- Google Drive API integration
- OAuth 2.0 authentication
- JavaScript-based data transformation
- JSON and binary data handling
- Data cleaning and validation
- Composite-key duplicate detection
- Conditional workflow branching
- Idempotent workflow design
- File upsert operations
- Defensive programming

## Current Limitations

- Workflow execution is manually triggered.
- Concurrent executions may introduce race conditions.
- Zero eligible record scenarios require additional handling.
- Email validation checks format rather than actual deliverability.
- Phone validation does not verify number ownership.
- Automated error notifications are not implemented.

## Future Enhancements

- Schedule-based automated execution.
- Google Drive event-based triggering.
- Concurrent execution protection.
- Automated email notifications.
- Separate rejected-record reporting.
- Data quality monitoring dashboard.
- Execution audit logging.
- Database integration.
- Incremental data processing.
- Automated workflow testing.

## Security Considerations

- OAuth credentials must be configured independently.
- API keys and access tokens must not be committed.
- Environment-specific file and folder IDs should be replaced.
- Personal student information should not be published.
- Screenshots and exported workflow data should be sanitized.

## Conclusion

This project demonstrates an end-to-end automated ETL pipeline using n8n, JavaScript, and Google Drive.

Beyond the original data cleaning requirements, the workflow introduces idempotency and defensive programming to improve reliability and prevent duplicate output files during repeated executions.

The project highlights practical automation engineering principles and the importance of choosing deterministic solutions when AI is not required.

## Author

**Diveeth S**

- Business Process Consultant | SAP
- AI Engineering Learner
- Social Eagle AI Engineering Program

---

**Project Status:** Completed

**Assignment:** Week 3 - Day 3

**Category:** Workflow Automation | ETL | Data Engineering | n8n
