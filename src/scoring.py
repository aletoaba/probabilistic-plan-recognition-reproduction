import math
import sys
from planner import run_planner


# =========================================================
# DOMAIN CONFIGURATION
# =========================================================

DOMAIN_NAME = sys.argv[1]

# Change automatically:
# gripper
# blocksworld
# ferry
# logistics
# satellite
# depots


# =========================================================
# FILES
# =========================================================

MODIFIED_DOMAIN = (
    f"domains/{DOMAIN_NAME}/domain_modified.pddl"
)

COMPLIANT_PROBLEM = (
    f"domains/{DOMAIN_NAME}/problem_compliant.pddl"
)


# =========================================================
# LIKELIHOOD
# =========================================================

def compute_likelihood(cost, beta=1.0):

    if cost is None:
        return 0.0

    return math.exp(-beta * cost)


# =========================================================
# MAIN
# =========================================================

if __name__ == "__main__":

    print("\n===================================")
    print("PROBABILISTIC PLAN RECOGNITION")
    print("===================================\n")

    print(f"Running domain: {DOMAIN_NAME}\n")

    # -----------------------------------------------------
    # RUN PLANNER
    # -----------------------------------------------------

    result = run_planner(
        MODIFIED_DOMAIN,
        COMPLIANT_PROBLEM
    )

    print(result)

    # -----------------------------------------------------
    # EXTRACT COST
    # -----------------------------------------------------

    plan_cost = result["plan_cost"]

    print("\nPlan cost:", plan_cost)

    # -----------------------------------------------------
    # COMPUTE LIKELIHOOD
    # -----------------------------------------------------

    likelihood = compute_likelihood(plan_cost)

    print("\nLikelihood:", likelihood)

    # -----------------------------------------------------
    # FINAL OUTPUT
    # -----------------------------------------------------

    print("\n===================================")
    print("FINAL RESULT")
    print("===================================\n")

    print("Domain:", DOMAIN_NAME)

    print("Plan cost:", plan_cost)

    print("Probability:", likelihood)