"""Pipeline orchestrator for story generation, judging, and improvement."""

from typing import Tuple
from src.models import Story, StoryEvaluation
from src.classifier import classify_story_request
from src.generator import generate_story
from src.judge import judge_story, build_improvement_feedback


def run_story_pipeline(
    user_request: str,
    max_iterations: int = 3,
    verbose: bool = True
) -> Tuple[Story, StoryEvaluation]:
    """
    Main pipeline that orchestrates story generation, judging, and improvement.

    Flow:
    1. Classify the story request into a category
    2. Generate initial story with story arc structure
    3. Judge evaluates the story on 6 dimensions
    4. If not acceptable, improve and re-judge (up to max_iterations)
    5. Return the final story and evaluation

    Args:
        user_request: The user's story request
        max_iterations: Maximum improvement iterations
        verbose: Whether to print progress

    Returns:
        Tuple of (Story, StoryEvaluation)
    """
    if verbose:
        print("\n🎭 Analyzing your story request...")

    category = classify_story_request(user_request)

    if verbose:
        print(f"   Detected category: {category.value.title()}")
        print(f"\n✍️  Generating your {category.value} story...")

    story = generate_story(user_request, category)

    for iteration in range(max_iterations):
        if verbose:
            print(f"\n🔍 Judge reviewing story (Round {iteration + 1})...")

        evaluation = judge_story(story, user_request)

        if evaluation.is_acceptable:
            if verbose:
                print(f"   ✅ Story approved! Score: {evaluation.overall_score:.1f}/10")
            return story, evaluation
        else:
            if verbose:
                print(f"   ⚠️  Needs improvement (Score: {evaluation.overall_score:.1f}/10)")
                print(f"   📝 {evaluation.feedback}")

            if iteration < max_iterations - 1:
                if verbose:
                    print(f"\n🔄 Improving story...")
                feedback = build_improvement_feedback(evaluation)
                story = generate_story(user_request, category, feedback)

    if verbose:
        print(f"\n   Final story ready after {max_iterations} iterations")

    return story, evaluation
