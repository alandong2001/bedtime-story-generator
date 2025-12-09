"""Data models for the bedtime story generator."""

from dataclasses import dataclass
from enum import Enum
from typing import List


class StoryCategory(Enum):
    """Categories for different types of bedtime stories."""
    ADVENTURE = "adventure"
    FANTASY = "fantasy"
    FRIENDSHIP = "friendship"
    EDUCATIONAL = "educational"
    ANIMAL = "animal"
    FAMILY = "family"
    NATURE = "nature"
    MYSTERY = "mystery"


@dataclass
class Story:
    """Represents a generated story with metadata."""
    title: str
    content: str
    category: StoryCategory
    moral: str
    word_count: int


@dataclass
class StoryEvaluation:
    """Structured evaluation from the LLM judge."""
    age_appropriateness: int  # 1-10
    story_structure: int  # 1-10
    engagement: int  # 1-10
    educational_value: int  # 1-10
    language_complexity: int  # 1-10 (ideal: 6-8 for ages 5-10)
    positive_messaging: int  # 1-10
    overall_score: float
    feedback: str
    improvement_suggestions: List[str]
    is_acceptable: bool
