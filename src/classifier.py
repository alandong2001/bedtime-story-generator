"""Story request classifier."""

from src.llm_client import call_model
from src.models import StoryCategory
from src.prompts.judge_prompts import CLASSIFIER_SYSTEM_PROMPT


def classify_story_request(user_request: str) -> StoryCategory:
    """
    Classify the user's story request into a category.
    This helps tailor the story generation approach.
    """
    response = call_model(
        user_request,
        CLASSIFIER_SYSTEM_PROMPT,
        max_tokens=50,
        temperature=0.1
    )

    response = response.strip().lower()
    for category in StoryCategory:
        if category.value in response:
            return category

    return StoryCategory.ADVENTURE  # Default
