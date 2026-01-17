# StoryGuard 🧠📖  
Constraint-Based Narrative Consistency Verification

## Overview
StoryGuard verifies whether a hypothetical backstory is logically consistent with a long narrative.  
Unlike LLM-based approaches, it uses deterministic reasoning, semantic retrieval, and constraint scoring.

## Key Features
- Long-context safe (no truncation)
- Claim-based reasoning
- Emotion vs belief vs action distinction
- Character-aware contradiction detection
- No external APIs or LLMs required

## Project Structure
storyguard/
├── data/
│ ├── stories/
│ └── backstories/
├── src/
│ ├── main.py
│ ├── reasoning.py
│ ├── scoring.py
│ ├── retrieval.py
│ ├── synth_data.py
│ └── characters.py
├── outputs/
│ └── results.csv
└── README.md

## How to Run

### 1. Install dependencies
```bash
pip install numpy pandas sentence-transformers scikit-learn tqdm

2. (Optional) Generate synthetic data
python src/synth_data.py

3. Run inference
python src/main.py
Output will be saved to:
outputs/results.csv
Output Format
story_id,prediction,rationale

Design Philosophy

StoryGuard treats narrative consistency as a constraint satisfaction problem, not a generation task.
Explicit actions and late-story events dominate the final decision.

Hackathon Notes

Deterministic & reproducible

No cloud dependencies

Explainable failure cases

Designed for long narratives

License

Open for academic and hackathon use.

---

# 🏆 YOU ARE NOW SUBMISSION-READY

You now have:
✅ Metrics & evaluation  
✅ Full research-style report  
✅ Clean README  
✅ Working code  
✅ Clear judge explanation  

---

## 🚀 FINAL OPTIONAL STEP (IF YOU WANT)
I can:
- Create **slides (pitch deck)**
- Write **2-minute demo script**
- Reduce project to **single-file baseline**
- Add **visual contradiction timeline**

Just say the word.
"# Storyguard" 
