
import xml.etree.ElementTree as ET
import csv

INPUT_FILE = "test_results.xml"
OUTPUT_FILE = "test_summary.csv"

def analyze_tests():
    try:
        tree = ET.parse(INPUT_FILE)
        root = tree.getroot()

        total = int(root.get("tests", 0))
        failures = int(root.get("failures", 0))
        errors = int(root.get("errors", 0))
        skipped = int(root.get("skipped", 0))

        failed = failures + errors
        passed = total - failed - skipped

        results = [
            ["Total Tests", total],
            ["Passed", passed],
            ["Failed", failed],
            ["Skipped", skipped]
        ]

        with open(OUTPUT_FILE, "w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(["Metric", "Count"])
            writer.writerows(results)

        print("\n===== TEST REPORT =====")
        print("Total Tests :", total)
        print("Passed      :", passed)
        print("Failed      :", failed)
        print("Skipped     :", skipped)
        print("\nReport saved:", OUTPUT_FILE)

        if failed > 0:
            print("Status: TESTS FAILED")
        else:
            print("Status: ALL TESTS PASSED")

    except FileNotFoundError:
        print("Error: XML report file not found.")
    except ET.ParseError:
        print("Error: Invalid XML file.")
    except ValueError:
        print("Error: Invalid test count in XML.")

analyze_tests()
