import requests

def check_service_status(url):
    """
    Checks the HTTP status code of a given URL.
    A status code of 200 usually means the service is healthy.
    """
    try:
        response = requests.get(url, timeout=5) # Set a timeout for reliability
        status_code = response.status_code

        print(f"URL: {url}")
        print(f"Status Code: {status_code}")

        if 200 <= status_code < 300:
            print("**Status: Service is UP and HEALTHY** ✅")
        else:
            print(f"**Status: Service is DOWN or Unhealthy** ⚠️ (Received {status_code})")

    except requests.exceptions.Timeout:
        print(f"**Status: TIMEOUT** ❌ - The service took too long to respond.")
    except requests.exceptions.ConnectionError:
        print(f"**Status: CONNECTION ERROR** ❌ - The service is unreachable.")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")

# Example Usage:
print("--- Checking Google ---")
check_service_status("https://www.sabre.com")

print("\n--- Checking an Invalid Site (to see the error handling) ---")
check_service_status("http://136.115.191.53/")