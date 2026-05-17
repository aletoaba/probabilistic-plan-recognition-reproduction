from pathlib import Path
import sys

# =========================================================
# CONFIGURATION
# =========================================================

DOMAIN_NAME = sys.argv[1]

# Change automatically during experiments:
# gripper
# blocksworld
# ferry
# logistics
# satellite
# depots


# =========================================================
# OBSERVATIONS
# =========================================================

OBSERVATIONS = [
    "obs1",
    "obs2"
]


# =========================================================
# CREATE OBSERVATION FLUENTS
# =========================================================

def create_observation_fluents(observations):

    fluents = []

    for obs in observations:
        fluents.append(f"(observed_{obs})")

    return fluents


# =========================================================
# ADD REQUIREMENTS
# =========================================================

def add_requirements(domain_text):

    if ":action-costs" not in domain_text:

        domain_text = domain_text.replace(
            "(:requirements :strips)",
            "(:requirements :strips :action-costs)"
        )

    return domain_text


# =========================================================
# ADD OBSERVATION PREDICATES
# =========================================================

def add_observation_predicates(
    domain_text,
    observation_fluents
):

    lines = domain_text.splitlines()

    modified = []

    inserted = False

    for line in lines:

        modified.append(line)

        if "(:predicates" in line and not inserted:

            for fluent in observation_fluents:
                modified.append(f"    {fluent}")

            inserted = True

    return "\n".join(modified)


# =========================================================
# ADD COST FUNCTION
# =========================================================

def add_cost_function(domain_text):

    if "(:functions" in domain_text:
        return domain_text

    cost_block = """

(:functions
    (total-cost)
)

"""

    insert_position = domain_text.find("(:action")

    return (
        domain_text[:insert_position]
        + cost_block
        + domain_text[insert_position:]
    )


# =========================================================
# ADD COSTS TO ACTIONS
# =========================================================

def add_action_costs(domain_text):

    lines = domain_text.splitlines()

    modified = []

    inside_effect = False

    for line in lines:

        modified.append(line)

        if ":effect" in line:
            inside_effect = True

        elif inside_effect and line.strip() == ")":

            modified.insert(
                len(modified) - 1,
                "        (increase (total-cost) 1)"
            )

            inside_effect = False

    return "\n".join(modified)



# =========================================================
# ADD METRIC
# =========================================================

def add_metric(problem_text):

    if "(:metric" in problem_text:
        return problem_text

    metric = """

(:metric minimize (total-cost))
"""

    insert_position = problem_text.rfind(")")

    return (
        problem_text[:insert_position]
        + metric
        + "\n)"
    )


# =========================================================
# MAIN
# =========================================================

if __name__ == "__main__":

    print("\nStarting compiler...\n")

    # -----------------------------------------------------
    # PATHS
    # -----------------------------------------------------

    domain_folder = Path(f"domains/{DOMAIN_NAME}")

    domain_path = domain_folder / "domain.pddl"

    problem_path = domain_folder / "problem.pddl"

    # -----------------------------------------------------
    # LOAD FILES
    # -----------------------------------------------------

    domain_text = domain_path.read_text()

    problem_text = problem_path.read_text()

    # -----------------------------------------------------
    # CREATE FLUENTS
    # -----------------------------------------------------

    observation_fluents = create_observation_fluents(
        OBSERVATIONS
    )

    # -----------------------------------------------------
    # MODIFY DOMAIN
    # -----------------------------------------------------

    domain_text = add_requirements(domain_text)

    domain_text = add_observation_predicates(
        domain_text,
        observation_fluents
    )

    domain_text = add_cost_function(
        domain_text
    )

    domain_text = add_action_costs(
        domain_text
    )



    problem_text = add_metric(
        problem_text
    )

    # -----------------------------------------------------
    # OUTPUT FILES
    # -----------------------------------------------------

    modified_domain_path = (
        domain_folder / "domain_modified.pddl"
    )

    compliant_problem_path = (
        domain_folder / "problem_compliant.pddl"
    )

    noncompliant_problem_path = (
        domain_folder / "problem_noncompliant.pddl"
    )

    # -----------------------------------------------------
    # WRITE FILES
    # -----------------------------------------------------

    modified_domain_path.write_text(
        domain_text
    )

    compliant_problem_path.write_text(
        problem_text
    )

    noncompliant_problem_path.write_text(
        problem_text
    )

    # -----------------------------------------------------
    # DONE
    # -----------------------------------------------------

    print("Compiler completed successfully.\n")

    print("Generated files:\n")

    print(modified_domain_path)
    print(compliant_problem_path)
    print(noncompliant_problem_path)