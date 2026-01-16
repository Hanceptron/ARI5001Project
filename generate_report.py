"""
Generate PDF report summarizing experiment outcomes for the HMM project.
"""

from typing import Dict, List

import numpy as np
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
from reportlab.lib.units import inch


def _format_stats(values: List[float]) -> str:
    """Return a compact mean/std/min/max summary string."""
    arr = np.array(values, dtype=float)
    if arr.size == 0:
        return "No data"
    return (
        f"mean={np.mean(arr):.3f}, std={np.std(arr):.3f}, "
        f"min={np.min(arr):.3f}, max={np.max(arr):.3f}"
    )


def _ensure_space(pdf: canvas.Canvas, state: Dict, lines: int = 1, spacing: float = 0.22):
    """Start a new page when needed so content never exceeds margins."""
    height = state["height"]
    margin = state["margin"]
    line_height = spacing * inch
    needed = lines * line_height
    if state["y"] - needed < margin:
        pdf.showPage()
        state["y"] = height - margin


def _write_line(pdf: canvas.Canvas, state: Dict, text: str, font: str = "Helvetica", size: int = 11):
    """Write a single line to the PDF."""
    _ensure_space(pdf, state)
    pdf.setFont(font, size)
    pdf.drawString(state["margin"], state["y"], text)
    state["y"] -= 0.22 * inch


def generate_report(results_data: Dict, report_path: str) -> None:
    """
    Build a PDF report that highlights each experiment's statistics.
    
    Args:
        results_data: Dictionary returned from running experiments.
        report_path: Output path for the generated PDF.
    """
    pdf = canvas.Canvas(report_path, pagesize=letter)
    width, height = letter
    state = {"y": height - inch, "margin": inch, "height": height, "width": width}
    
    _write_line(pdf, state, "ARI 5001 - Hidden Markov Models Project", font="Helvetica-Bold", size=16)
    _write_line(pdf, state, "Hidden Markov Model Experiment Summary", font="Helvetica-Bold", size=14)
    state["y"] -= 0.1 * inch
    
    # Experiment 1 summary
    exp1 = results_data.get("exp1", {})
    _write_line(pdf, state, "Experiment 1: Filtering vs Smoothing Accuracy", font="Helvetica-Bold", size=12)
    for method in ["filtering", "smoothing", "viterbi"]:
        if method in exp1:
            _write_line(pdf, state, f"  {method.capitalize():<10} {_format_stats(exp1[method])}")
    state["y"] -= 0.1 * inch
    
    # Experiment 2 summary
    exp2 = results_data.get("exp2", {})
    if exp2:
        _write_line(pdf, state, "Experiment 2: Emission Noise Sensitivity", font="Helvetica-Bold", size=12)
        for noise in sorted(exp2.keys()):
            stats = ", ".join(
                f"{method[0].upper()}={np.mean(exp2[noise][method]):.3f}"
                for method in ["filtering", "smoothing", "viterbi"]
                if method in exp2[noise]
            )
            _write_line(pdf, state, f"  Noise {noise:.2f}: {stats}")
        state["y"] -= 0.1 * inch
    
    # Experiment 3 summary
    exp3 = results_data.get("exp3", {})
    if exp3:
        _write_line(pdf, state, "Experiment 3: Transition Dynamics", font="Helvetica-Bold", size=12)
        for sticky in sorted(exp3.keys()):
            stats = ", ".join(
                f"{method[0].upper()}={np.mean(exp3[sticky][method]):.3f}"
                for method in ["filtering", "smoothing", "viterbi"]
                if method in exp3[sticky]
            )
            _write_line(pdf, state, f"  Stickiness {sticky:.2f}: {stats}")
        state["y"] -= 0.1 * inch
    
    # Experiment 4 summary
    exp4 = results_data.get("exp4", {})
    if exp4:
        _write_line(pdf, state, "Experiment 4: Sequence Length Effect", font="Helvetica-Bold", size=12)
        for length in sorted(exp4.keys()):
            stats = ", ".join(
                f"{method[0].upper()}={np.mean(exp4[length][method]):.3f}"
                for method in ["filtering", "smoothing", "viterbi"]
                if method in exp4[length]
            )
            _write_line(pdf, state, f"  Length {length:>4}: {stats}")
        state["y"] -= 0.1 * inch
    
    _write_line(pdf, state, "All figures and tables are saved alongside this PDF.", font="Helvetica-Oblique", size=10)
    
    pdf.save()
    print(f"Saved PDF report to {report_path}")

