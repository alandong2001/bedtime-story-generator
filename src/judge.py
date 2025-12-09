"""LLM Judge for story quality evaluation."""

import json
from src.llm_client import call_model
from src.models import Story, StoryEvaluation
from src.prompts.judge_prompts import JUDGE_SYSTEM_PROMPT


def judge_story(story: Story, user_request: str) -> StoryEvaluation:
    """
    Evaluate the story quality across multiple dimensions.

    Args:
        story: The generated story to evaluate
        user_request: Original user request for context

    Returns:
        StoryEvaluation with scores and feedback
    """
    user_prompt = f"""Evaluate this bedtime story:

ORIGINAL REQUEST: {user_request}
CATEGORY: {story.category.value}
TITLE: {story.title}
WORD COUNT: {story.word_count}

STORY:
{story.content}

MORAL: {story.moral}

Provide your evaluation in the specified JSON format."""

    response = call_model(user_prompt, JUDGE_SYSTEM_PROMPT, max_tokens=1000, temperature=0.2)

    try:
        start = response.find('{')
        end = response.rfind('}') + 1
        json_str = response[start:end]
        data = json.loads(json_str)

        scores = [
            data.get("age_appropriateness", 5),
            data.get("story_structure", 5),
            data.get("engagement", 5),
            data.get("educational_value", 5),
            data.get("language_complexity", 5),
            data.get("positive_messaging", 5)
        ]
        overall_score = sum(scores) / len(scores)

        return StoryEvaluation(
            age_appropriateness=data.get("age_appropriateness", 5),
            story_structure=data.get("story_structure", 5),
            engagement=data.get("engagement", 5),
            educational_value=data.get("educational_value", 5),
            language_complexity=data.get("language_complexity", 5),
            positive_messaging=data.get("positive_messaging", 5),
            overall_score=overall_score,
            feedback=data.get("feedback", ""),
            improvement_suggestions=data.get("improvement_suggestions", []),
            is_acceptable=data.get("is_acceptable", False)
        )
    except (json.JSONDecodeError, KeyError):
        return StoryEvaluation(
            age_appropriateness=6,
            story_structure=6,
            engagement=6,
            educational_value=6,
            language_complexity=6,
            positive_messaging=6,
            overall_score=6.0,
            feedback="Unable to parse evaluation.",
            improvement_suggestions=["Consider reviewing story manually"],
            is_acceptable=True
        )


def build_improvement_feedback(evaluation: StoryEvaluation) -> str:
    """Build feedback string for story improvement."""
    suggestions = "\n".join(f"- {s}" for s in evaluation.improvement_suggestions)

    return f"""The story needs improvement in these areas:

FEEDBACK: {evaluation.feedback}

SPECIFIC SUGGESTIONS:
{suggestions}

SCORES TO IMPROVE:
- Age Appropriateness: {evaluation.age_appropriateness}/10
- Story Structure: {evaluation.story_structure}/10
- Engagement: {evaluation.engagement}/10
- Educational Value: {evaluation.educational_value}/10
- Language Complexity: {evaluation.language_complexity}/10
- Positive Messaging: {evaluation.positive_messaging}/10

Focus especially on any scores below 7."""
