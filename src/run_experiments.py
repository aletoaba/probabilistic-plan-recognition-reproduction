import subprocess
import re
from pathlib import Path


# =========================================================
# DOMAINS
# =========================================================

DOMAINS = [
    "gripper",
    "blocksworld",
    "ferry",
    "logistics",
    "satellite", 
    "depots"
]


# =========================================================
# RUN COMMAND
# =========================================================

def run_command(command):

    result = subprocess.run(
        command,
        shell=True,
        capture_output=True,
        text=True
    )

    return result.stdout + "\n" + result.stderr


# =========================================================
# EXTRACT PLAN COST
# =========================================================

def extract_plan_cost(output):

    match = re.search(
        r"Plan cost:\s*([0-9]+)",
        output
    )

    if match:
        return int(match.group(1))

    return None


# =========================================================
# EXTRACT PROBABILITY
# =========================================================

def extract_probability(output):

    match = re.search(
        r"Probability:\s*([0-9.eE+-]+)",
        output
    )

    if match:
        return float(match.group(1))

    return None


# =========================================================
# MAIN
# =========================================================

if __name__ == "__main__":

    outputs_dir = Path("outputs")

    outputs_dir.mkdir(exist_ok=True)

    final_table = []

    print("\n===================================")
    print("RUNNING ALL DOMAIN EXPERIMENTS")
    print("===================================\n")

    for domain in DOMAINS:

        print(f"\nRunning domain: {domain}\n")

        # -------------------------------------------------
        # RUN COMPILER
        # -------------------------------------------------

        compiler_output = run_command(
            f"python src/compiler.py {domain}"
        )

        # -------------------------------------------------
        # RUN SCORING
        # -------------------------------------------------

        scoring_output = run_command(
            f"python src/scoring.py {domain}"
        )

        # -------------------------------------------------
        # SAVE RAW OUTPUT
        # -------------------------------------------------

        output_file = outputs_dir / f"{domain}_results.txt"

        full_output = (
            "===== COMPILER OUTPUT =====\n\n"
            + compiler_output
            + "\n\n===== SCORING OUTPUT =====\n\n"
            + scoring_output
        )

        output_file.write_text(full_output)

        print(f"Saved results to {output_file}")

        # -------------------------------------------------
        # EXTRACT RESULTS
        # -------------------------------------------------

        plan_cost = extract_plan_cost(scoring_output)

        probability = extract_probability(scoring_output)

        # -------------------------------------------------
        # STORE SUMMARY
        # -------------------------------------------------

        if plan_cost is not None and probability is not None:

            summary_line = (
                f"{domain:15} | "
                f"Cost: {plan_cost:<3} | "
                f"Probability: {probability:.6f}"
            )

        else:

            summary_line = (
                f"{domain:15} | FAILED"
            )

        final_table.append(summary_line)

    # =====================================================
    # SAVE FINAL RESULTS TABLE
    # =====================================================

    summary_path = outputs_dir / "final_results_table.txt"

    summary_text = (
        "FINAL EXPERIMENT RESULTS\n"
        "========================\n\n"
        + "\n".join(final_table)
    )

    summary_path.write_text(summary_text)

    print("\n===================================")
    print("ALL EXPERIMENTS COMPLETED")
    print("===================================\n")

    print(summary_text)