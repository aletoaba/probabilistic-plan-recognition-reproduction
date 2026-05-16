import subprocess
import re
import time


def run_planner(domain_file, problem_file):
    """
    Run Fast Downward and extract:
    - solved / unsolved
    - plan cost
    - runtime
    """

    command = [
        "python",
        "downward/fast-downward.py",
        domain_file,
        problem_file,
        "--search",
        "astar(lmcut())"
    ]

    start_time = time.time()

    result = subprocess.run(
        command,
        capture_output=True,
        text=True
    )

    end_time = time.time()

    output = result.stdout + result.stderr

    solved = "Solution found." in output

    plan_cost = None

    match = re.search(r"Plan cost: (\d+)", output)
    if match:
        plan_cost = int(match.group(1))

    runtime = end_time - start_time

    return {
        "solved": solved,
        "plan_cost": plan_cost,
        "runtime": runtime
    }


if __name__ == "__main__":

    domain = "domains/blocksworld/domain.pddl"
    problem = "domains/blocksworld/problem.pddl"

    result = run_planner(domain, problem)

    print("\n=== Planner Result ===")
    print(f"Solved: {result['solved']}")
    print(f"Plan Cost: {result['plan_cost']}")
    print(f"Runtime: {result['runtime']:.4f} seconds")