# api-health-monitorAPI Health Monitor
A lightweight Python tool for monitoring API endpoint health and performance. Perfect for DevOps teams, developers, and anyone managing API integrations.
Show Image
Show Image
🎯 Features
Real-time API monitoring - Check multiple endpoints simultaneously
Response time tracking - Measure API performance in milliseconds
Error handling - Gracefully handles timeouts and connection errors
JSON reporting - Export results for further analysis
Easy configuration - Add custom APIs with minimal code changes
🚀 Quick Start
Prerequisites
bash
Python 3.7 or higher
Installation
Clone the repository:
bash
git clone https://github.com/yourusername/api-health-monitor.git
cd api-health-monitor
Install dependencies:
bash
pip install requests
Run the monitor:
bash
python api_monitor.py
📋 Usage
Basic Usage
Simply run the script to check all configured APIs:
bash
python api_monitor.py
Adding Custom APIs
Edit the apis dictionary in api_monitor.py:
python
self.apis = {
    "Your API Name": "https://your-api-endpoint.com",
    "Another API": "https://another-endpoint.com/status"
}
Output Example
============================================================
API Health Monitor - Running Check
============================================================

Checking: GitHub Status...
✓ Status: HEALTHY
  Response time: 145.23ms

Checking: OpenAI Status...
✓ Status: HEALTHY
  Response time: 234.56ms

============================================================
SUMMARY
============================================================

Total APIs Checked: 4
Healthy: 4
Unhealthy: 0
Success Rate: 100.0%

Results saved to: api_health_report.json
📊 JSON Report Format
The tool generates a api_health_report.json file with detailed results:
json
{
  "name": "GitHub Status",
  "url": "https://api.github.com/status",
  "status_code": 200,
  "response_time_ms": 145.23,
  "is_healthy": true,
  "timestamp": "2026-01-11 14:30:45",
  "error": null
}
🛠️ Technical Details
Language: Python 3.7+
Dependencies: requests library
Architecture: Object-oriented design with error handling
Timeout: 10 seconds per endpoint (configurable)
💡 Use Cases
Monitor critical API dependencies in production
Track API performance over time
Automated health checks in CI/CD pipelines
Quick diagnostics during incident response
SLA monitoring and reporting
🔧 Configuration Options
You can customize the monitoring behavior:
python
# Change timeout (default: 10 seconds)
response = requests.get(url, timeout=5)

# Add custom headers for authenticated APIs
headers = {"Authorization": "Bearer YOUR_TOKEN"}
response = requests.get(url, headers=headers, timeout=10)
📈 Future Enhancements
 Web dashboard with Streamlit
 Alert notifications (email/Slack)
 Historical data tracking
 Scheduled monitoring with cron
 Docker containerization
 Prometheus/Grafana integration
🤝 Contributing
Contributions are welcome! Feel free to:
Report bugs
Suggest new features
Submit pull requests
📝 License
MIT License - feel free to use this in your own projects!
👤 Author
Kevin South
GitHub: southkevinit-svg
LinkedIn: Kevin South
Email: south.kevin.it@gmail.com
Built with precision and reliability in mind 🎖️
Note: This project demonstrates practical API integration, error handling, and documentation skills - perfect for technical support and DevOps roles.
