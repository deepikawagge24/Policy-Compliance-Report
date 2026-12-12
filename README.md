Azure Policy Compliance Report

Project Overview
The Azure Policy Compliance Report is a Python-based project that monitors Azure Policy compliance. It collects compliance data, identifies compliant and non-compliant policy states, and generates an HTML dashboard for easy visualization.

Features
- Retrieves Azure Policy compliance data using Azure CLI.
- Counts compliant and non-compliant policy states.
- Generates an HTML compliance report.
- Displays compliance details in a simple dashboard.
- Hosted using Azure Blob Storage Static Website.

Technologies Used
- Python
- Microsoft Azure
- Azure CLI
- HTML
- CSS
- Azure Blob Storage

Project Files
- "report.py" – Python script used to collect and process compliance data.
- "index.html" – Generated HTML dashboard displaying the compliance report.

How to Run
1. Install Python and Azure CLI.
2. Log in to your Azure account using:  
   "az login"
3. Run the Python script: 
   "python report.py"
4. Open the generated "compliance_report.html" file in a web browser.
   
Azure Hosting
The generated HTML dashboard is hosted using Azure Blob Storage Static Website hosting.

Project Outcome
This project provides a simple way to monitor Azure Policy compliance and view compliance results through an HTML dashboard.
