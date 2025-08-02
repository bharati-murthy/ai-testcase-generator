import argparse
import os
from generator.ai_generator import generate_test_cases, generate_gherkin_scenarios


def write_to_file(path: str, content: str, header: str = ""):
    with open(path, "w", encoding="utf-8") as f:
        if header:
            f.write(header.rstrip() + "\n\n")
        f.write(content.strip() + "\n")


def main():
    parser = argparse.ArgumentParser(
        description="AI-powered pytest test case & BDD scenario generator."
    )
    parser.add_argument(
        "-d",
        "--description",
        type=str,
        help="Function definition or natural-language description to generate tests for.",
    )
    parser.add_argument(
        "-t",
        "--tests-output",
        type=str,
        default="generated_tests.py",
        help="Path to write generated pytest test code to.",
    )
    parser.add_argument(
        "-g",
        "--gherkin-output",
        type=str,
        default="generated_scenarios.feature",
        help="Path to write generated Gherkin scenarios to.",
    )
    parser.add_argument(
        "--no-gherkins",
        action="store_true",
        help="Skip generating Gherkin scenarios.",
    )
    parser.add_argument(
        "--no-tests",
        action="store_true",
        help="Skip generating pytest test cases.",
    )
    args = parser.parse_args()

    if not args.description:
        print("Enter your function definition or description (end with blank line):")
        lines = []
        while True:
            try:
                line = input()
            except EOFError:
                break
            if line.strip() == "":
                break
            lines.append(line)
        func_desc = "\n".join(lines)
    else:
        func_desc = args.description

    if not func_desc.strip():
        print("No function description provided. Exiting.")
        return

    if not args.no_tests:
        print("[*] Generating pytest test cases...")
        try:
            test_code = generate_test_cases(func_desc)
            header = "# Auto-generated pytest test cases"
            write_to_file(args.tests_output, test_code, header=header)
            print(f"[+] Test cases saved to {args.tests_output}")
        except Exception as e:
            print(f"[ERROR] Failed to generate test cases: {e}")

    if not args.no_gherkins:
        print("[*] Generating Gherkin BDD scenarios...")
        try:
            gherkin = generate_gherkin_scenarios(func_desc)
            # Ensure feature file has a Feature: header if not included
            if not gherkin.strip().lower().startswith("feature:"):
                gherkin = "Feature: Generated scenarios\n\n" + gherkin
            write_to_file(args.gherkin_output, gherkin)
            print(f"[+] Gherkin scenarios saved to {args.gherkin_output}")
        except Exception as e:
            print(f"[ERROR] Failed to generate Gherkin scenarios: {e}")

    print("Done.")


if __name__ == "__main__":
    main()
