# OCPP Log Analysis Dashboard

This is a simple web application to analyze and visualize OCPP (Open Charge Point Protocol) logs from an Excel file.

## Prerequisites

- Python 3.6+

## Installation

1. Clone this repository.
2. It is recommended to create a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows use `venv\Scripts\activate`
   ```
3. Install the required packages:
   ```bash
   pip install -r requirements.txt
   ```

## How to Run

1. Run the Flask application:
   ```bash
   python app.py
   ```
2. Open your web browser and go to `http://127.0.0.1:5000`.

## How to Use

1. Click on "Choose File" to select an Excel file containing OCPP logs.
2. Click on "Upload".
3. The dashboard will display the analysis of the log file.

## Expected Excel Format

The application assumes the Excel file has the following columns for full analysis:
- `Action`: The OCPP message type (e.g., `Heartbeat`, `StartTransaction`).
- `Timestamp`: The timestamp of the message.

The application will still try to render what it can if these columns are not present.
