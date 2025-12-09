# Bedtime Story Generator

A multi-agent system that generates high-quality bedtime stories for children ages 5-10, featuring an LLM judge for quality evaluation and DALL-E illustration generation.

<p align="center">
  <img src="assets/demo.png" alt="UI Demo" width="600">
  <br>
  <em>UI Demo</em>
</p>

## Quick Start

```bash
# 1. Install
pip install -r requirements.txt

# 2. Set API key (create .env file or export)
echo "OPENAI_API_KEY=your_key_here" > .env

# 3. Run
streamlit run app.py    # Web UI (recommended)
python main.py          # CLI
```

---

## Features

### Story Categories
Auto-classifies requests into 8 categories:
| Category | Description |
|----------|-------------|
| Adventure | Quests, exploration |
| Fantasy | Magic, mythical creatures |
| Friendship | Making friends, teamwork |
| Educational | Learning concepts |
| Animal | Animal main characters |
| Family | Family relationships |
| Nature | Environment, seasons |
| Mystery | Simple puzzles, clues |

### LLM Judge
Evaluates stories on 6 dimensions (stories <6.5/10 auto-regenerate):
- Age Appropriateness, Story Structure, Engagement
- Educational Value, Language Complexity, Positive Messaging

### DALL-E Illustrations
Generates picture book style illustrations for each story.

### User Feedback
Refine stories: Shorter, Longer, More exciting, Calmer, or custom feedback.

---

## Example Prompts

```
"A brave rabbit exploring a mysterious forest"          → Adventure
"A princess who can talk to dragons"                    → Fantasy
"A shy penguin's first day at school"                   → Friendship
"A raindrop's journey through the water cycle"          → Educational
"A fox helping animals prepare for winter"              → Animal
"A boy becoming a big brother"                          → Family
"A seed growing through the seasons"                    → Nature
"Finding grandma's lost recipe in the attic"            → Mystery
```

---

## Techniques for Story Quality

### 1. Multi-Agent Architecture
```
User Request → Classifier → Generator → Judge → [Improve] → Final Story
```
Each agent has optimized temperature: Classifier (0.1), Generator (0.8), Judge (0.2).

### 2. Structured Prompting
- **Story Arc**: Opening → Rising Action → Climax → Falling Action → Resolution
- **Category Guidelines**: Tailored instructions per genre
- **Age Constraints**: 400-600 words, simple vocabulary, no scary content, calming endings

### 3. Few-Shot Style Exemplars
Style snippets (not full stories) guide tone without limiting creativity:
```
Opening:  "In a cozy burrow beneath the old oak tree..."
Dialogue: "But I'm scared," whispered Pip. "Then I'll catch you," said Mama.
Sensory:  "The leaves crunched like crispy cereal under her tiny paws."
```

### 4. LLM Judge with Rubric
| Criterion | Target | Rationale |
|-----------|--------|-----------|
| Age Appropriateness | ≥7 | Safe content |
| Story Structure | ≥6 | Coherent narrative |
| Engagement | ≥6 | Holds attention |
| Language Complexity | 6-8 | Age-appropriate |

**Threshold**: Overall ≥6.5, no score <5

### 5. Iterative Improvement
Failed stories get specific feedback injected into regeneration (max 3 iterations).

### 6. Human-in-the-Loop
Users can refine with preset or custom feedback after generation.

---

## Project Structure

```
├── main.py / app.py      # CLI / Web UI
├── src/
│   ├── models.py         # Data classes
│   ├── llm_client.py     # OpenAI wrapper
│   ├── classifier.py     # Category classification
│   ├── generator.py      # Story generation
│   ├── judge.py          # Quality evaluation
│   ├── pipeline.py       # Orchestration
│   ├── illustrator.py    # DALL-E illustration
│   └── prompts/          # Prompt templates
└── diagrams/             # Architecture diagram
```

---

## System Architecture

See [diagrams/system_diagram.md](diagrams/system_diagram.md) for the full block diagram.

```
User Request → Classifier → Generator → Judge → [Improve Loop] → Final Story
                                                       ↓
                                               Illustrator (DALL-E)
                                                       ↓
                                                 Story Image
```

---

## Troubleshooting

| Issue | Solution |
|-------|----------|
| API key not found | Create `.env` with `OPENAI_API_KEY=...` |
| Module not found | Run from project root directory |
| Slow generation | Normal: 3-4 API calls per story |
