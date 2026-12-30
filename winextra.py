import re

def parseScore(raw_str):
    """Extracts a numeric score from freeform judge text."""
    cleaned = raw_str.replace(",", ".")
    cleaned = re.sub(r"/\s*10", "", cleaned)

    match = re.search(r"\d*\.?\d+", cleaned)
    if not match:
        return None
    return float(match.group())

def in_range(val):
    return 0 <= val <= 10

def calc_avg(score_map):
    total = sum(score_map.values())
    return total / len(score_map)

def format_results(score_map):
    avg = calc_avg(score_map)
    lines = [f"<@{jid}>: {sc:.2f}" for jid, sc in score_map.items()]
    return f"**Average: {avg:.2f}** (from {len(score_map)} judges)\n" + "\n".join(lines)
