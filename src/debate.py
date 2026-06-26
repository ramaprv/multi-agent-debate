from src.agents.debater import make_opening, make_rebuttal
from src.agents.judge import judge


def run_debate(topic: str, rounds: int = 3) -> dict:
    pro_turns = []
    con_turns = []

    # Opening arguments
    pro_turns.append(make_opening(topic, "PRO"))
    con_turns.append(make_opening(topic, "CON"))

    # Rebuttal rounds
    for _ in range(rounds - 1):
        pro_turns.append(make_rebuttal(topic, "PRO", con_turns[-1]))
        con_turns.append(make_rebuttal(topic, "CON", pro_turns[-2]))

    pro_transcript = "\n\n".join(f"Round {i+1}: {t}" for i, t in enumerate(pro_turns))
    con_transcript = "\n\n".join(f"Round {i+1}: {t}" for i, t in enumerate(con_turns))

    verdict = judge(topic, pro_transcript, con_transcript)

    return {
        "topic": topic,
        "rounds": rounds,
        "pro_transcript": pro_transcript,
        "con_transcript": con_transcript,
        "verdict": verdict,
    }
