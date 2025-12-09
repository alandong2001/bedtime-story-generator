"""Prompts for story generation."""

from src.models import StoryCategory

STORY_STRUCTURE = """
STORY STRUCTURE (Follow this arc):
1. OPENING (Setting the Scene): Introduce the main character and their world. Make it cozy and inviting.
2. RISING ACTION (The Challenge): Present a problem or adventure that needs to be resolved.
3. CLIMAX (The Exciting Moment): The peak of the story where things come together.
4. FALLING ACTION (Working it Out): Show how the problem begins to resolve.
5. RESOLUTION (Happy Ending): Wrap up warmly with a positive ending and gentle moral lesson.
"""

AGE_GUIDELINES = """
GUIDELINES FOR AGES 5-10:
- Use vocabulary appropriate for early readers but include some challenging words with context
- Sentences should vary in length but not be too complex
- Include dialogue to make characters come alive
- Add sensory details (sounds, colors, textures)
- Keep scary elements very mild - no real danger or fear
- Story should be 400-600 words (appropriate for 5-7 minute read-aloud)
- Include a clear but not preachy moral lesson
- End on a calming, happy note perfect for bedtime
"""

CATEGORY_GUIDELINES = {
    StoryCategory.ADVENTURE: """
- Include a clear quest or goal for the main character
- Add mild obstacles that are overcome through cleverness and bravery
- Include moments of discovery and wonder
- The adventure should lead to personal growth""",

    StoryCategory.FANTASY: """
- Create a magical world with clear, consistent rules
- Include friendly magical creatures or beings
- Magic should be used to help others, not for selfish gain
- Include sensory details about the magical elements""",

    StoryCategory.FRIENDSHIP: """
- Show characters learning to share, compromise, and support each other
- Include a small conflict that is resolved through communication
- Demonstrate the value of accepting differences
- End with the friendship stronger than before""",

    StoryCategory.EDUCATIONAL: """
- Weave learning naturally into the story
- Use repetition to reinforce concepts
- Make the educational element central to solving a problem
- Include questions or interactive elements""",

    StoryCategory.ANIMAL: """
- Give animals relatable personalities and emotions
- Include accurate (but simple) animal behaviors
- Show animals helping each other
- Include gentle humor based on animal characteristics""",

    StoryCategory.FAMILY: """
- Portray family members as supportive and loving
- Address common family situations (new sibling, visiting grandparents)
- Show healthy ways to express emotions
- Emphasize unconditional love""",

    StoryCategory.NATURE: """
- Include vivid descriptions of natural settings
- Teach respect for the environment
- Show the interconnectedness of nature
- Include seasonal or weather elements""",

    StoryCategory.MYSTERY: """
- Create a simple puzzle or mystery appropriate for children
- Include clues that young readers can follow
- The mystery should be solved through thinking, not scary elements
- No frightening or dark elements"""
}


def get_generator_system_prompt(category: StoryCategory, feedback: str = None) -> str:
    """Build the system prompt for story generation."""
    category_guideline = CATEGORY_GUIDELINES.get(category, "")

    feedback_section = ""
    if feedback:
        feedback_section = f"""
IMPORTANT - Address this feedback from the previous version:
{feedback}
"""

    return f"""You are a master children's storyteller creating bedtime stories for ages 5-10.

{STORY_STRUCTURE}

CATEGORY: {category.value.upper()}
{category_guideline}

{AGE_GUIDELINES}

{feedback_section}

FORMAT YOUR RESPONSE AS:
TITLE: [Story Title]

[Story Content]

MORAL: [One sentence moral of the story]"""
