import subprocess
import re
import time
from pathlib import Path


FAST_DOWNWARD_PATH = Path(
    r"C:\Users\kabel\Desktop\probabilistic-plan-recognition-reproduction\downward"
)


def run_planner(domain_file, problem_file):
    """
    Runs Fast Downward and extracts:
    - solved status
    - plan cost
    - runtime
    """

    command = [
        "python",
        str(FAST_DOWNWARD_PATH / "fast-downward.py"),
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

    runtime = end_time - start_time

    output = result.stdout + result.stderr

    solved = "Solution found!" in output

    #cost_match = re.search(r"Plan cost: (\\d+)", output)
    cost_match = re.search(r"Plan cost: (\d+)", output)
    if cost_match:
        plan_cost = int(cost_match.group(1))
    else:
        plan_cost = None

    return {
        "solved": solved,
        "plan_cost": plan_cost,
        "runtime": runtime,
        "raw_output": output
    }


if __name__ == "__main__":

    domain = str(
        FAST_DOWNWARD_PATH /
        "misc/tests/benchmarks/gripper/domain.pddl"
    )

    problem = str(
        FAST_DOWNWARD_PATH /
        "misc/tests/benchmarks/gripper/prob01.pddl"
    )

    result = run_planner(domain, problem)

    print(result)