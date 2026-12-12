import subprocess
import json
from html import escape

# Get Azure policy compliance data
result = subprocess.run(
    ["az", "policy", "state", "list", "--all", "--output", "json"],
    capture_output=True,
    text=True,
    check=True
)

data = json.loads(result.stdout)

# Count compliance states
compliant = 0
non_compliant = 0

for item in data:
    status = item.get("complianceState", "").lower()

    if status == "compliant":
        compliant += 1
    elif status == "noncompliant":
        non_compliant += 1

total = compliant + non_compliant

# Create HTML dashboard
html = f"""
<html>
<head>
<title>Policy Compliance Report</title>
<style>
body {{
    font-family: Arial;
    background: #f2f5fa;
    padding: 30px;
}}
h1 {{ color: #174a80; }}
.card {{
    display: inline-block;
    background: white;
    padding: 25px;
    margin: 10px;
    border-radius: 10px;
    min-width: 150px;
}}
</style>
</head>
<body>

<h1>Azure Policy Compliance Report</h1>

<div class="card">
<h3>Total Compliant</h3>
<h2>{compliant}</h2>
</div>

<div class="card">
<h3>Non-Compliant</h3>
<h2>{non_compliant}</h2>
</div>

<div class="card">
<h3>Total Evaluated</h3>
<h2>{total}</h2>
</div>

<h2>Compliance Details</h2>
<table border="1" cellpadding="10">
<tr>
<th>Resource</th>
<th>Policy</th>
<th>Status</th>
</tr>
"""

for item in data:
    resource = escape(str(item.get("resourceId", "Unknown")))
    policy = escape(str(item.get("policyDefinitionName", "Unknown")))
    status = escape(str(item.get("complianceState", "Unknown")))

    html += f"""
    <tr>
    <td>{resource}</td>
    <td>{policy}</td>
    <td>{status}</td>
    </tr>
    """

html += """
</table>
</body>
</html>
"""

with open("compliance_report.html", "w") as file:
    file.write(html)

print("Compliance report generated successfully!")
print("Open compliance_report.html to view your dashboard.")