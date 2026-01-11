# API Health Monitor
# A simple Python tool to monitor API endpoints and display their status

import requests
import time
from datetime import datetime
import json

class APIMonitor:
    """Monitor multiple API endpoints and track their health status"""
    
    def __init__(self):
        self.apis = {
            "GitHub Status": "https://api.github.com/status",
            "OpenAI Status": "https://status.openai.com/api/v2/status.json",
            "JSONPlaceholder": "https://jsonplaceholder.typicode.com/posts/1",
            "Random User API": "https://randomuser.me/api/"
        }
        self.results = []
    
    def check_endpoint(self, name, url):
        """Check if an API endpoint is responding"""
        try:
            start_time = time.time()
            response = requests.get(url, timeout=10)
            response_time = round((time.time() - start_time) * 1000, 2)
            
            status = {
                "name": name,
                "url": url,
                "status_code": response.status_code,
                "response_time_ms": response_time,
                "is_healthy": response.status_code == 200,
                "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                "error": None
            }
        except requests.exceptions.RequestException as e:
            status = {
                "name": name,
                "url": url,
                "status_code": None,
                "response_time_ms": None,
                "is_healthy": False,
                "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                "error": str(e)
            }
        
        return status
    
    def monitor_all(self):
        """Check all configured APIs"""
        print("=" * 60)
        print("API Health Monitor - Running Check")
        print("=" * 60)
        
        results = []
        for name, url in self.apis.items():
            print(f"\nChecking: {name}...")
            result = self.check_endpoint(name, url)
            results.append(result)
            
            # Display result
            if result["is_healthy"]:
                print(f"✓ Status: HEALTHY")
                print(f"  Response time: {result['response_time_ms']}ms")
            else:
                print(f"✗ Status: UNHEALTHY")
                if result["error"]:
                    print(f"  Error: {result['error']}")
        
        self.results = results
        return results
    
    def save_results(self, filename="api_health_report.json"):
        """Save monitoring results to JSON file"""
        with open(filename, 'w') as f:
            json.dump(self.results, f, indent=2)
        print(f"\n\nResults saved to: {filename}")
    
    def display_summary(self):
        """Display a summary of all checks"""
        print("\n" + "=" * 60)
        print("SUMMARY")
        print("=" * 60)
        
        healthy = sum(1 for r in self.results if r["is_healthy"])
        total = len(self.results)
        
        print(f"\nTotal APIs Checked: {total}")
        print(f"Healthy: {healthy}")
        print(f"Unhealthy: {total - healthy}")
        print(f"Success Rate: {(healthy/total)*100:.1f}%")

def main():
    """Main function to run the API monitor"""
    monitor = APIMonitor()
    
    # Run monitoring check
    monitor.monitor_all()
    
    # Display summary
    monitor.display_summary()
    
    # Save results
    monitor.save_results()
    
    print("\n" + "=" * 60)
    print("Monitoring complete!")
    print("=" * 60)

if __name__ == "__main__":
    main()
