# persistent-reasoning-architecture
Architectural exploration of **Persistent Reasoning** as a first-class system primitive. 
This repository defines axioms, invariants, forbidden operations, recovery modes and minimal executable prototypes for long-lived AI systems where reasoning persists beyond inference, models and prompts.

---

## Getting Started

How can a new assistant tell whether a teammate’s suggestion changed an earlier decision?

1. [Part 1 · Core reasoning artifacts and governance](Context_Brief_Introduction_in_Persistent_Reasoning_Part1.md) introduces the five card types and explains how a proposed change becomes an accepted decision.
2. [Part 2 · Working Context and research history](Context_Brief_Introduction_in_Persistent_Reasoning_Part2.md) follows six saved cards through a handoff and shows which two help the assistant write the first sentence of a paper.

[Explore the six cards and their Working Context](example/)

## Reading order

The [workshop guide](appendix/README.md) maps each research claim to code, tests and reproducible runs.

1. [A0 · Identity Skeleton](appendix/A0_identity_skeleton/README.md) explores write authority.
2. [A1 · Identity Formalization & Merge Scenarios](appendix/A1_identity_formalization/README.md) explores continuity across revisions.
3. [A2 · Hieroglyphic Calculator](appendix/A2_hieroglyphic_calculator/README.md) explores admissible transitions.

Run `python3 appendix/verify.py` from this directory. [PR Light](https://github.com/PersistentVlad/persistent-reasoning-light) is the intermediate prototype integrating selected principles from these independent experiments.

---

## Author

**Vladislav Bliznyukov**  
Independent AI Researcher / Systems Architect

---

## License

This project is released under the **MIT License**.  
See `LICENSE` for details.
