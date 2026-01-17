Title

StoryGuard: Constraint-Based Long-Context Narrative Consistency Verification

1. Introduction

Large language models often struggle with verifying logical consistency across long narratives. While they excel at surface-level plausibility, they frequently fail at detecting causal contradictions that appear far apart in a story.
This work presents StoryGuard, a deterministic, constraint-based system designed to verify whether a hypothetical backstory is logically consistent with a full-length narrative.

2. Problem Definition

Given:

A complete narrative (novel-length)

A hypothetical backstory

The task is to predict whether the backstory could logically coexist with the events of the story.

This is a binary classification problem focused on causal validity, not stylistic coherence.

3. Challenges

Extremely long context (cannot be truncated)

Contradictions may appear late in the narrative

Emotional beliefs vs irreversible actions

Multiple characters causing false positives

LLM hallucinations and overconfidence

4. System Overview

StoryGuard decomposes the problem into five stages:

Narrative chunking

Backstory claim extraction

Semantic evidence retrieval

Deterministic contradiction reasoning

Constraint-based scoring

This avoids relying on a single generative model judgment.

5. Long-Context Handling

Instead of fixed token windows, the story is segmented using semantic paragraph boundaries.
Each chunk preserves narrative meaning and temporal order.

This ensures that late contradictions are not lost.

6. Claim Decomposition

Backstories are split into atomic claims, allowing fine-grained verification.
This avoids conflating independent facts into a single judgment.

7. Reasoning Engine

StoryGuard distinguishes:

Emotions (fear, hatred)

Beliefs (trust, distrust)

Actions (fight, lead, command)

Rules:

Actions override emotions and beliefs

Negated claims contradicted by actions cause failure

Character identity must match

This produces explainable, deterministic decisions.

8. Constraint-Based Scoring

Each claim is scored using:

Semantic similarity

Temporal position

Verdict polarity

Late strong contradictions trigger immediate rejection.
Early weak signals are tolerated.

9. Experiments & Evaluation

We evaluate using synthetic narratives with controlled contradictions.

Reported metrics:

Accuracy

Precision

Recall

F1-score

The system shows high precision, minimizing false contradiction flags — critical for narrative reasoning tasks.

10. Limitations & Future Work

Rule-based reasoning may miss subtle implications

Character resolution is heuristic

Future work includes graph-based state tracking and hybrid neuro-symbolic models

Conclusion

StoryGuard demonstrates that deterministic constraint reasoning can outperform naïve generative approaches for long-context narrative verification. The system is robust, explainable, and aligned with real-world reasoning requirements.