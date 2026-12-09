
import json
import sys
from pathlib import Path
from urllib.request import Request, urlopen
from urllib.error import URLError, HTTPError


# ==========================================
# PROJECT CONFIGURATION
# ==========================================

BASE_DIR = Path(__file__).resolve().parent.parent

SAMPLE_DIR = BASE_DIR / "ml_model" / "outputs"

API_URL = "http://127.0.0.1:8000/api/predict"

TEST_CASES = {
    "test_dropout.json": "Dropout",
    "test_enrolled.json": "Enrolled",
    "test_graduate.json": "Graduate"
}


# ==========================================
# PREDICTION TEST FUNCTION
# ==========================================

def test_prediction(filename, expected_outcome):

    file_path = SAMPLE_DIR / filename

    print(f"\nTesting: {filename}")

    if not file_path.exists():
        print("FAILED: Sample file not found.")
        return False

    try:
        with open(file_path, "r", encoding="utf-8") as file:
            student_data = json.load(file)

        request_data = json.dumps(student_data).encode("utf-8")

        request = Request(
            API_URL,
            data=request_data,
            headers={"Content-Type": "application/json"},
            method="POST"
        )

        with urlopen(request, timeout=15) as response:
            result = json.loads(response.read().decode("utf-8"))

        predicted_outcome = result.get("prediction")
        confidence = result.get("confidence")

        print("Expected Outcome:", expected_outcome)
        print("Predicted Outcome:", predicted_outcome)
        print("Model Score:", confidence, "%")

        if predicted_outcome == expected_outcome:
            print("TEST RESULT: PASSED")
            return True

        print("TEST RESULT: FAILED")
        return False

    except HTTPError as error:
        print("API ERROR:", error.code)
        print(error.read().decode("utf-8"))
        return False

    except URLError as error:
        print("CONNECTION ERROR:", error.reason)
        print("Make sure the FastAPI backend is running.")
        return False

    except Exception as error:
        print("ERROR:", error)
        return False


# ==========================================
# RUN ALL TEST CASES
# ==========================================

def main():

    print("=" * 50)
    print("DROPOUTSHIELD AI - AUTOMATED PREDICTION TESTING")
    print("=" * 50)

    passed = 0
    failed = 0

    for filename, expected in TEST_CASES.items():

        success = test_prediction(filename, expected)

        if success:
            passed += 1
        else:
            failed += 1

    print("\n" + "=" * 50)
    print("TEST SUMMARY")
    print("=" * 50)

    print("Total Tests:", len(TEST_CASES))
    print("Passed:", passed)
    print("Failed:", failed)

    if failed == 0:
        print("\nALL TESTS PASSED SUCCESSFULLY!")
    else:
        print("\nSOME TESTS FAILED.")

    print("=" * 50)

    return 0 if failed == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
