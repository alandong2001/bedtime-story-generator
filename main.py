"""
Bedtime Story Generator - Main Entry Point

A multi-agent system that generates high-quality bedtime stories for children ages 5-10.

Before submitting the assignment, describe here in a few sentences what you would have built next if you spent 2 more hours on this project:

1. Voice narration using text-to-speech API to read stories aloud
2. Interactive story elements where children make choices affecting the outcome
3. Illustration generation using DALL-E for picture book style images
4. Story save/continue feature for multi-session storytelling
5. Parent dashboard for content preferences and theme tracking
"""

from typing import Optional, Tuple
from src.models import Story, StoryEvaluation
from src.pipeline import run_story_pipeline
from src.generator import generate_story
from src.judge import judge_story


def display_story(story: Story, evaluation: StoryEvaluation = None) -> None:
    """Display the story in a formatted output."""
    print("\n" + "=" * 60)
    print(f"\n📖  {story.title.upper()}  📖")
    print(f"    Category: {story.category.value.title()} | Words: {story.word_count}")
    print("\n" + "-" * 60 + "\n")
    print(story.content)
    print("\n" + "-" * 60)
    print(f"\n💫 Moral: {story.moral}")
    print("\n" + "=" * 60)

    if evaluation:
        print("\n📊 Story Quality Scores:")
        print(f"   Age Appropriateness: {'⭐' * evaluation.age_appropriateness}")
        print(f"   Story Structure:     {'⭐' * evaluation.story_structure}")
        print(f"   Engagement:          {'⭐' * evaluation.engagement}")
        print(f"   Educational Value:   {'⭐' * evaluation.educational_value}")
        print(f"   Language Level:      {'⭐' * evaluation.language_complexity}")
        print(f"   Positive Messaging:  {'⭐' * evaluation.positive_messaging}")
        print(f"   Overall Score:       {evaluation.overall_score:.1f}/10")


def get_user_feedback() -> Tuple[bool, Optional[str]]:
    """
    Get feedback from the user about the story.

    Returns:
        Tuple of (is_satisfied, feedback_or_none)
    """
    print("\n" + "-" * 60)
    print("Would you like any changes to this story?")
    print("  [1] I love it! (Keep this story)")
    print("  [2] Make it shorter")
    print("  [3] Make it longer")
    print("  [4] Make it more exciting")
    print("  [5] Make it calmer/gentler")
    print("  [6] Add more dialogue")
    print("  [7] Change the ending")
    print("  [8] Other (type your feedback)")
    print("-" * 60)

    choice = input("\nYour choice (1-8): ").strip()

    feedback_map = {
        "2": "Make the story shorter, around 300 words, while keeping all key story elements.",
        "3": "Expand the story to around 800 words with more details and dialogue.",
        "4": "Add more exciting moments and action while keeping it age-appropriate.",
        "5": "Make the story calmer and more soothing, perfect for bedtime.",
        "6": "Add more dialogue between characters to make it more engaging.",
        "7": "Create a different, more satisfying ending while keeping the same story.",
    }

    if choice == "1":
        return (True, None)
    elif choice in feedback_map:
        return (False, feedback_map[choice])
    elif choice == "8":
        custom_feedback = input("What changes would you like? ")
        return (False, custom_feedback)
    else:
        print("Invalid choice, keeping the story as is.")
        return (True, None)


def main():
    """Main entry point for the bedtime story generator."""
    print("\n" + "=" * 60)
    print("🌙  MAGICAL BEDTIME STORY GENERATOR  🌙")
    print("=" * 60)
    print("\nWelcome! I'll create a wonderful bedtime story for you.")
    print("Just tell me what kind of story you'd like to hear.\n")
    print("Examples:")
    print("  • A story about a brave little rabbit who explores the forest")
    print("  • A magical tale about a princess who befriends a dragon")
    print("  • An adventure story about twins finding treasure")
    print("  • A story about a shy penguin making new friends")
    print("\n" + "-" * 60)

    user_input = input("\n🎤 What kind of story would you like?\n> ")

    if not user_input.strip():
        user_input = "A story about a curious kitten who goes on an adventure"
        print(f"\n(Using default: {user_input})")

    # Run the story generation pipeline with LLM judge
    story, evaluation = run_story_pipeline(user_input)
    display_story(story, evaluation)

    # User feedback loop
    max_revisions = 3
    revision_count = 0

    while revision_count < max_revisions:
        is_satisfied, feedback = get_user_feedback()

        if is_satisfied:
            print("\n🌟 Wonderful! Sweet dreams! 🌟\n")
            break
        else:
            revision_count += 1
            print(f"\n🔄 Creating a new version based on your feedback...")
            story = generate_story(user_input, story.category, feedback)
            evaluation = judge_story(story, user_input)
            display_story(story, evaluation)

    if revision_count >= max_revisions:
        print("\n🌟 I hope this version is just right! Sweet dreams! 🌟\n")


# Example story requests for testing
EXAMPLE_REQUESTS = [
    "A story about a girl named Alice and her best friend Bob, who happens to be a cat.",
    "A magical adventure about a young wizard learning their first spell",
    "A story about a shy dinosaur who wants to make friends",
    "An educational story about a drop of water traveling through the water cycle",
    "A mystery story about finding a lost treasure in grandma's attic"
]


if __name__ == "__main__":
    main()
