# System Architecture - Bedtime Story Generator

## Block Diagram

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                              USER INTERFACE                                  │
│                                                                             │
│   "A story about a brave rabbit exploring the forest"                       │
│                                                                             │
└─────────────────────────────────┬───────────────────────────────────────────┘
                                  │
                                  ▼
┌─────────────────────────────────────────────────────────────────────────────┐
│                                                                             │
│   ┌─────────────────┐                                                       │
│   │   CLASSIFIER    │  Categorizes request into: Adventure, Fantasy,       │
│   │   (GPT-3.5)     │  Friendship, Educational, Animal, Family, Nature,    │
│   └────────┬────────┘  or Mystery                                          │
│            │                                                                │
│            ▼                                                                │
│   ┌─────────────────┐                                                       │
│   │   GENERATOR     │  Creates story using:                                │
│   │   (GPT-3.5)     │  • Story arc (5 parts)                               │
│   │                 │  • Category-specific guidelines                       │
│   └────────┬────────┘  • Age-appropriate language                          │
│            │                                                                │
│            ▼                                                                │
│   ┌─────────────────┐     ┌──────────────────────────────────┐             │
│   │   LLM JUDGE     │────▶│  EVALUATION CRITERIA             │             │
│   │   (GPT-3.5)     │     │  • Age Appropriateness (1-10)    │             │
│   │                 │     │  • Story Structure (1-10)        │             │
│   └────────┬────────┘     │  • Engagement (1-10)             │             │
│            │              │  • Educational Value (1-10)      │             │
│            │              │  • Language Complexity (1-10)    │             │
│            │              │  • Positive Messaging (1-10)     │             │
│            │              └──────────────────────────────────┘             │
│            │                                                                │
│            ▼                                                                │
│   ┌─────────────────┐                                                       │
│   │  Score >= 6.5?  │                                                       │
│   └────────┬────────┘                                                       │
│            │                                                                │
│     ┌──────┴──────┐                                                         │
│     │             │                                                         │
│    YES           NO                                                         │
│     │             │                                                         │
│     │      ┌──────▼──────┐                                                  │
│     │      │  IMPROVER   │  Feeds judge's suggestions                      │
│     │      │             │  back to generator                              │
│     │      └──────┬──────┘  (max 3 iterations)                             │
│     │             │                                                         │
│     │             └────────────────────┐                                    │
│     │                                  │                                    │
│     ▼                                  │                                    │
│   ┌─────────────────┐                  │                                    │
│   │  FINAL STORY    │◀─────────────────┘                                    │
│   └────────┬────────┘                                                       │
│            │                                                                │
│                            STORY GENERATION PIPELINE                        │
└────────────┬────────────────────────────────────────────────────────────────┘
             │
             ▼
┌─────────────────────────────────────────────────────────────────────────────┐
│                              OUTPUT                                         │
│                                                                             │
│   ┌─────────────────────────────────────────────────────────────────┐      │
│   │  Title: THE BRAVE LITTLE RABBIT                                 │      │
│   │  Category: Adventure | Words: 450                               │      │
│   │                                                                 │      │
│   │  [Story Content...]                                             │      │
│   │                                                                 │      │
│   │  Moral: Courage comes from believing in yourself.               │      │
│   └─────────────────────────────────────────────────────────────────┘      │
│                                                                             │
│   Quality Scores: ⭐⭐⭐⭐⭐⭐⭐⭐ (8.2/10)                                   │
│                                                                             │
└──────────────────────┬──────────────────────────┬───────────────────────────┘
                       │                          │
                       ▼                          ▼
┌──────────────────────────────────┐  ┌───────────────────────────────────────┐
│      USER FEEDBACK LOOP          │  │         ILLUSTRATION (Optional)       │
│                                  │  │                                       │
│  [Shorter] [Longer]              │  │  ┌─────────────────┐                  │
│  [More exciting] [Calmer]        │  │  │ SCENE EXTRACTOR │ Extract key     │
│  [Custom feedback]               │  │  │   (GPT-3.5)     │ visual moment   │
│                                  │  │  └────────┬────────┘                  │
│  (loops back to Generator)       │  │           │                           │
│                                  │  │           ▼                           │
└──────────────────────────────────┘  │  ┌─────────────────┐                  │
                                      │  │  ILLUSTRATOR    │ Generate image  │
                                      │  │   (DALL-E 3)    │ watercolor style│
                                      │  └────────┬────────┘                  │
                                      │           │                           │
                                      │           ▼                           │
                                      │  ┌─────────────────┐                  │
                                      │  │  Story Image    │                  │
                                      │  │  (1024x1024)    │                  │
                                      │  └─────────────────┘                  │
                                      └───────────────────────────────────────┘
```

## Component Summary

| Component       | Purpose                                | Model     | Calls |
|-----------------|----------------------------------------|-----------|-------|
| Classifier      | Categorize story request into 8 types  | GPT-3.5   | 1     |
| Generator       | Create story with arc structure        | GPT-3.5   | 1+    |
| Judge           | Evaluate story on 6 quality dimensions | GPT-3.5   | 1+    |
| Improver        | Feed judge feedback to regenerate      | -         | 0     |
| Scene Extractor | Extract key visual moment for image    | GPT-3.5   | 1     |
| Illustrator     | Generate picture book illustration     | DALL-E 3  | 1     |

## Story Arc Structure

```
1. OPENING          →  Introduce character and world
2. RISING ACTION    →  Present the challenge
3. CLIMAX           →  Peak of the story
4. FALLING ACTION   →  Begin resolution
5. RESOLUTION       →  Happy ending + moral
```

## Quality Acceptance Criteria

- Overall average score >= 6.5
- Age appropriateness >= 7
- No individual score below 5

## Illustration Style

- Soft watercolor, warm colors
- Whimsical, child-friendly characters
- No text in image
- Suitable for bedtime storybook
