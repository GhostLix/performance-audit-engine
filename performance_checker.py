import requests
import time

def check_performance(url):
      try:
                start_time = time.time()
                response = requests.get(url, timeout=10)
                end_time = time.time()
                latency = round((end_time - start_time) * 1000, 2)
                status_code = response.status_code
                content_length = len(response.content)

          print(f"Performance Report for: {url}")
        print(f"-----------------------------------")
        print(f"Latency: {latency} ms")
        print(f"Status Code: {status_code}")
        print(f"Content Length: {content_length} bytes")
        if status_code != 200:
                      print(f"Warning: Non-200 status code. Check server health.")
                  if latency > 1000:
                                print(f"Warning: High latency detected. Consider optimization.")
                            return {"latency": latency, "status_code": status_code, "content_length": content_length}
except requests.exceptions.RequestException as e:
        print(f"Error checking performance for {url}: {e}")
        return None

if __name__ == "__main__":
      test_url = "https://www.google.com"
    check_performance(test_url)
