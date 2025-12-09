"""Story generator with story arc structure."""

from src.llm_client import call_model
from src.models import Story, StoryCategory
from src.prompts.generator_prompts import get_generator_system_prompt


def generate_story(
    user_request: str,
    category: StoryCategory,
    feedback: str = None
) -> Story:
    """
    Generate a bedtime story using structured story arc and category-specific guidelines.

    Args:
        user_request: The user's story request
        category: The classified story category
        feedback: Optional feedback from judge for improvement

    Returns:
        A Story object with title, content, moral, etc.
    """
    system_prompt = get_generator_system_prompt(category, feedback)
    user_prompt = f"Create a bedtime story based on this request: {user_request}"

    response = call_model(user_prompt, system_prompt, max_tokens=2000, temperature=0.8)

    # Parse the response
    title = "Untitled Story"
    moral = "Every adventure teaches us something new."
    content = response

    if "TITLE:" in response:
        parts = response.split("TITLE:", 1)
        if len(parts) > 1:
            remaining = parts[1]
            lines = remaining.strip().split("\n")
            title = lines[0].strip()
            content = "\n".join(lines[1:])

    if "MORAL:" in content:
        parts = content.rsplit("MORAL:", 1)
        content = parts[0].strip()
        if len(parts) > 1:
            moral = parts[1].strip()

    word_count = len(content.split())

    return Story(
        title=title,
        content=content,
        category=category,
        moral=moral,
        word_count=word_count
    )
