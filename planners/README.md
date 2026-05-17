# Planner Configuration

This project uses the Fast Downward planner.

Fast Downward repository:
https://github.com/aibasel/downward

The planner executable is located in:

../downward/

Main planner command:

python fast-downward.py DOMAIN PROBLEM --search "astar(lmcut())"

Example:

python fast-downward.py domains/gripper/domain.pddl domains/gripper/problem.pddl --search "astar(lmcut())"