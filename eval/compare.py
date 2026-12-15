"""Compare naive RAG with ClueGrid metrics."""

def compare(baseline: float, cluegrid: float) -> dict[str, float]:
    return {"baseline": baseline, "cluegrid": cluegrid, "improvement": cluegrid - baseline}
