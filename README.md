# physio-gate

**PhysioGate** is a high-integrity "Scientific Firewall" for multimodal neurophysiology. It wraps MNE, NeuroKit2, and SpikeInterface to automate BIDS-compliant loading, lazy-load sanity audits, and cross-modal artifact rejection. 

Ensure your data is **"Known Good"** before analysis begins.

---

## The Goal
To provide a "Scientific Firewall" for multimodal data, preventing downstream "garbage-in, garbage-out" scenarios by enforcing rigorous integrity checks at the ingestion stage.

## The Workflow

1. **Wrap**: Standardize diverse inputs (MNE, NeuroKit, SpikeInterface).
2. **Audit**: Automated "Is this human data?" checks (sanity audits).
3. **Gate**: If the data is sane, apply artifact removal and baseline correction.
4. **Freeze**: Save as **NWB** for permanent, analysis-ready storage.

---

## Features
* **BIDS-Compliant**: Seamlessly handles standardized neurophysiology datasets.
* **Lazy-Loading**: Audits data integrity without exhausting system memory.
* **Cross-Modal Rejection**: Correlation-based artifact rejection across different physiological signals.
* **Immutable Output**: Standardizes the final product into Neurodata Without Borders (NWB) format.

---

## Installation

```bash
pip install physio-gate