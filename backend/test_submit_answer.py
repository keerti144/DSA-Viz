import requests
import sys

# Configuration: Centralizing the URL and adding a timeout constant improves maintainability and security.
API_URL = "http://127.0.0.1:5000/submit-answer"
REQUEST_TIMEOUT = 10  # seconds

def submit_answer():
    """
    Submits a test answer to the DSA-Viz backend and prints the response.
    Includes robust error handling and timeout to prevent application hangs.
    """
    payload = {
        "uid": "2HqPtr1xCmfAun9d5AxQ5nhQ5b53",  # Replace with actual user ID from Firestore
        "question_id": "1057194584366214279",  # Replace with an actual question ID (document ID in Firestore)
        "selected_option": "8"
    }

    try:
        # Security: Added a timeout to prevent the request from hanging indefinitely,
        # mitigating a potential Denial of Service (DoS) vulnerability.
        response = requests.post(API_URL, json=payload, timeout=REQUEST_TIMEOUT)

        # Security: Check for HTTP errors (e.g., 4xx, 5xx responses) and raise an exception.
        response.raise_for_status()

        print("Status Code:", response.status_code)
        print("Response JSON:", response.json())

    except requests.exceptions.Timeout:
        print(f"Error: The request to {API_URL} timed out after {REQUEST_TIMEOUT} seconds.", file=sys.stderr)
        sys.exit(1)
    except requests.exceptions.HTTPError as http_err:
        print(f"HTTP error occurred: {http_err}", file=sys.stderr)
        print(f"Status Code: {http_err.response.status_code}", file=sys.stderr)
        print(f"Response Body: {http_err.response.text}", file=sys.stderr)
        sys.exit(1)
    except requests.exceptions.RequestException as err:
        # Catch-all for other network-related issues (e.g., DNS failure, connection refused)
        print(f"An error occurred during the request: {err}", file=sys.stderr)
        sys.exit(1)
    except ValueError:
        # Handles JSON decoding errors if the response is not valid JSON
        print("Error: Failed to decode JSON from response.", file=sys.stderr)
        print("Status Code:", response.status_code, file=sys.stderr)
        print("Response Text:", response.text, file=sys.stderr)
        sys.exit(1)

if __name__ == "__main__":
    submit_answer()
