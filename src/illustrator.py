"""DALL-E illustration generator for stories."""

import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()


def generate_illustration(story_title: str, story_content: str, style: str = "children's book") -> str:
    """
    Generate an illustration for the story using DALL-E.

    Args:
        story_title: The title of the story
        story_content: The story content (used to extract key scene)
        style: Art style for the illustration

    Returns:
        URL of the generated image
    """
    client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

    # Create a prompt that captures the story's essence
    prompt = f"""Create a {style} illustration for a bedtime story titled "{story_title}".

Style requirements:
- Warm, soft colors suitable for bedtime
- Friendly, non-scary characters
- Whimsical and magical atmosphere
- Safe for children ages 5-10
- Picture book illustration style with soft edges

Scene to illustrate: Capture the main character and setting from this story in a single heartwarming scene."""

    response = client.images.generate(
        model="dall-e-3",
        prompt=prompt,
        size="1024x1024",
        quality="standard",
        n=1,
    )

    return response.data[0].url


def generate_scene_prompt(story_content: str) -> str:
    """
    Extract a key scene description from the story for illustration.
    Uses LLM to identify the most visually interesting moment.
    """
    client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

    response = client.chat.completions.create(
        model="gpt-3.5-turbo",
        messages=[
            {
                "role": "system",
                "content": "You extract the most visually interesting scene from a children's story for illustration. Describe it in 2-3 sentences focusing on characters, setting, and action. Keep it child-friendly and warm."
            },
            {
                "role": "user",
                "content": f"Extract a key scene to illustrate from this story:\n\n{story_content}"
            }
        ],
        max_tokens=150,
        temperature=0.3
    )

    return response.choices[0].message.content


def generate_story_illustration(story_title: str, story_content: str) -> str:
    """
    Generate a complete illustration for a story.
    First extracts key scene, then generates image.

    Args:
        story_title: The title of the story
        story_content: The full story content

    Returns:
        URL of the generated image
    """
    client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

    # Extract key scene
    scene_description = generate_scene_prompt(story_content)

    # Generate illustration
    prompt = f"""Children's book illustration for "{story_title}":

{scene_description}

Style: Soft watercolor, warm colors, whimsical, friendly characters, suitable for bedtime story book. No text in image."""

    response = client.images.generate(
        model="dall-e-3",
        prompt=prompt,
        size="1024x1024",
        quality="standard",
        n=1,
    )

    return response.data[0].url
