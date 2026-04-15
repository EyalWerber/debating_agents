#!/usr/bin/env python
import os
import sys
import warnings

from datetime import datetime
from dotenv import load_dotenv

from debate.crew import Debate

load_dotenv()

warnings.filterwarnings("ignore", category=SyntaxWarning, module="pysbd")


def run():
    """
    Run the crew.
    """
    MAX_ROUNDS = int(os.getenv('MAX_ROUNDS', 3))
    motion = os.getenv('MOTION')
    base_inputs = {'motion': motion, 'max_rounds': MAX_ROUNDS}

    history_parts = []
    round_num = 0
    verdict = "CONTINUE"

    while verdict != "STOP" and round_num < MAX_ROUNDS:
        round_num += 1
        print(f"\n{'='*60}\nROUND {round_num}\n{'='*60}")

        round_inputs = {**base_inputs, 'history': "\n\n".join(history_parts) or "(No prior rounds)", 'round': round_num}
        debate = Debate()
        result = debate.debate_round_crew().kickoff(inputs=round_inputs)

        task_outputs = result.tasks_output
        propose_out = task_outputs[0].raw if len(task_outputs) > 0 else ""
        oppose_out  = task_outputs[1].raw if len(task_outputs) > 1 else ""
        monitor_out = task_outputs[2].raw if len(task_outputs) > 2 else ""

        history_parts.append(
            f"--- Round {round_num} ---\n"
            f"PROPOSITION:\n{propose_out}\n\nOPPOSITION:\n{oppose_out}"
        )

        first_line = monitor_out.strip().split('\n')[0].strip().upper()
        verdict = "STOP" if first_line.startswith("STOP") else "CONTINUE"
        print(f"Judge: {verdict}")

    print(f"\n{'='*60}\nFINAL VERDICT after {round_num} round(s)\n{'='*60}")
    final_inputs = {**base_inputs, 'history': "\n\n".join(history_parts)}
    final = Debate().decide_crew().kickoff(inputs=final_inputs)
    print(final.raw)


def train():
    """
    Train the crew for a given number of iterations.
    """
    inputs = {
        "topic": "AI LLMs",
        'current_year': str(datetime.now().year)
    }
    try:
        Debate().crew().train(n_iterations=int(sys.argv[1]), filename=sys.argv[2], inputs=inputs)

    except Exception as e:
        raise Exception(f"An error occurred while training the crew: {e}")

def replay():
    """
    Replay the crew execution from a specific task.
    """
    try:
        Debate().crew().replay(task_id=sys.argv[1])

    except Exception as e:
        raise Exception(f"An error occurred while replaying the crew: {e}")

def test():
    """
    Test the crew execution and returns the results.
    """
    inputs = {
        "topic": "AI LLMs",
        "current_year": str(datetime.now().year)
    }

    try:
        Debate().crew().test(n_iterations=int(sys.argv[1]), eval_llm=sys.argv[2], inputs=inputs)

    except Exception as e:
        raise Exception(f"An error occurred while testing the crew: {e}")

def run_with_trigger():
    """
    Run the crew with trigger payload.
    """
    import json

    if len(sys.argv) < 2:
        raise Exception("No trigger payload provided. Please provide JSON payload as argument.")

    try:
        trigger_payload = json.loads(sys.argv[1])
    except json.JSONDecodeError:
        raise Exception("Invalid JSON payload provided as argument")

    inputs = {
        "crewai_trigger_payload": trigger_payload,
        "topic": "",
        "current_year": ""
    }

    try:
        result = Debate().crew().kickoff(inputs=inputs)
        return result
    except Exception as e:
        raise Exception(f"An error occurred while running the crew with trigger: {e}")
