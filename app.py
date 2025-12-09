"""Streamlit UI for Bedtime Story Generator."""

import streamlit as st
from src.models import Story, StoryEvaluation
from src.pipeline import run_story_pipeline
from src.generator import generate_story
from src.judge import judge_story
from src.llm_client import get_available_models, set_model, get_model
from src.illustrator import generate_story_illustration

st.set_page_config(
    page_title="Bedtime Story Generator",
    page_icon="🌙",
    layout="centered"
)

st.title("🌙 Magical Bedtime Story Generator")
st.markdown("*Create wonderful stories for children ages 5-10*")

# Sidebar for settings
with st.sidebar:
    st.header("⚙️ Settings")

    models = get_available_models()
    model_options = list(models.keys())

    selected_idx = model_options.index(get_model())
    selected_model = st.selectbox(
        "AI Model",
        options=model_options,
        index=selected_idx,
        format_func=lambda x: f"{x} - {models[x]}"
    )

    if selected_model != get_model():
        set_model(selected_model)

    st.caption("Note: gpt-3.5-turbo is the default per assignment requirements.")

    st.divider()

    # Illustration toggle (ON by default)
    enable_illustration = st.toggle("🎨 Generate Illustration", value=True)
    if enable_illustration:
        st.caption("Uses DALL-E 3 (~$0.04/image)")

    st.divider()
    st.markdown("### Model Comparison")
    st.markdown("""
    | Model | Quality | Speed | Cost |
    |-------|---------|-------|------|
    | gpt-3.5-turbo | ⭐⭐⭐ | 🚀🚀🚀 | $ |
    | gpt-4o-mini | ⭐⭐⭐⭐ | 🚀🚀 | $$ |
    | gpt-4o | ⭐⭐⭐⭐⭐ | 🚀 | $$$ |
    """)

st.divider()

# Story request input
st.subheader("What kind of story would you like?")

# Example prompts as clickable buttons
examples = [
    ("🐰", "A brave rabbit exploring the forest"),
    ("🐉", "A princess who befriends a dragon"),
    ("🐧", "A shy penguin making new friends"),
    ("🏝️", "Twins finding treasure on a beach"),
]

st.caption("Click an example or type your own:")
cols = st.columns(len(examples))
for i, (emoji, example) in enumerate(examples):
    with cols[i]:
        if st.button(f"{emoji}", key=f"example_{i}", help=example):
            st.session_state.story_input = example  # Directly set the text input value
            st.session_state.is_prefill = True  # Mark as prefill to avoid auto-generate
            st.rerun()


def generate_new_story(user_input: str, enable_illust: bool):
    """Generate a new story and optionally illustration."""
    with st.spinner(f"🎭 Creating your magical story with {get_model()}..."):
        story, evaluation = run_story_pipeline(user_input, verbose=False)
        st.session_state.story = story
        st.session_state.evaluation = evaluation
        st.session_state.user_input = user_input
        st.session_state.illustration_url = None

    if enable_illust:
        with st.spinner("🎨 Creating illustration..."):
            try:
                image_url = generate_story_illustration(story.title, story.content)
                st.session_state.illustration_url = image_url
            except Exception as e:
                st.warning(f"Could not generate illustration: {str(e)}")


def revise_story(feedback: str, enable_illust: bool):
    """Revise story based on feedback and optionally regenerate illustration."""
    with st.spinner("🔄 Revising story..."):
        new_story = generate_story(
            st.session_state.user_input,
            st.session_state.story.category,
            feedback
        )
        new_eval = judge_story(new_story, st.session_state.user_input)
        st.session_state.story = new_story
        st.session_state.evaluation = new_eval
        st.session_state.illustration_url = None

    if enable_illust:
        with st.spinner("🎨 Creating new illustration..."):
            try:
                image_url = generate_story_illustration(new_story.title, new_story.content)
                st.session_state.illustration_url = image_url
            except Exception as e:
                st.warning(f"Could not generate illustration: {str(e)}")


# Text input - key syncs with session_state.story_input
user_input = st.text_input(
    "Your story idea (press Enter to generate):",
    placeholder="A curious kitten goes on an adventure...",
    key="story_input"
)

# Track if this is a prefill (don't auto-generate)
is_prefill = st.session_state.get("is_prefill", False)
st.session_state.is_prefill = False

# Generate on Enter (when input changes and is not empty, and not a prefill)
if user_input and user_input != st.session_state.get("last_input", "") and not is_prefill:
    st.session_state.last_input = user_input
    generate_new_story(user_input, enable_illustration)
    st.rerun()

# Also keep button for explicit generation
if st.button("✨ Generate Story", type="primary") and user_input:
    generate_new_story(user_input, enable_illustration)
    st.rerun()

# Display story if exists
if "story" in st.session_state:
    story = st.session_state.story
    evaluation = st.session_state.evaluation

    st.divider()

    # Story display
    st.subheader(f"📖 {story.title}")
    st.caption(f"Category: {story.category.value.title()} | {story.word_count} words")

    # Show illustration if available
    if st.session_state.get("illustration_url"):
        st.image(st.session_state.illustration_url, caption=f"Illustration for '{story.title}'")

    st.markdown(story.content)

    st.info(f"💫 **Moral:** {story.moral}")

    # Generate illustration button (only if illustration mode is off and no image)
    if not enable_illustration and not st.session_state.get("illustration_url"):
        if st.button("🎨 Generate Illustration"):
            with st.spinner("🎨 Creating illustration..."):
                try:
                    image_url = generate_story_illustration(story.title, story.content)
                    st.session_state.illustration_url = image_url
                    st.rerun()
                except Exception as e:
                    st.error(f"Could not generate illustration: {str(e)}")

    # Quality scores
    st.divider()
    st.subheader("📊 Story Quality")

    col1, col2 = st.columns(2)
    with col1:
        st.metric("Overall Score", f"{evaluation.overall_score:.1f}/10")
        st.progress(evaluation.age_appropriateness / 10, "Age Appropriate")
        st.progress(evaluation.story_structure / 10, "Story Structure")
        st.progress(evaluation.engagement / 10, "Engagement")
    with col2:
        st.metric("Status", "✅ Approved" if evaluation.is_acceptable else "⚠️ Needs Work")
        st.progress(evaluation.educational_value / 10, "Educational Value")
        st.progress(evaluation.language_complexity / 10, "Language Level")
        st.progress(evaluation.positive_messaging / 10, "Positive Message")

    # Feedback section
    st.divider()
    st.subheader("🔄 Want changes?")

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        if st.button("📝 Shorter"):
            revise_story("Make the story shorter, around 300 words.", enable_illustration)
            st.rerun()
    with col2:
        if st.button("📜 Longer"):
            revise_story("Expand the story to around 800 words.", enable_illustration)
            st.rerun()
    with col3:
        if st.button("⚡ More exciting"):
            revise_story("Add more exciting moments and action.", enable_illustration)
            st.rerun()
    with col4:
        if st.button("😴 Calmer"):
            revise_story("Make the story calmer and more soothing.", enable_illustration)
            st.rerun()

    custom = st.text_input("Or describe your changes:", placeholder="Add a funny sidekick character...", key="custom_feedback")
    if st.button("Apply Custom Change") and custom:
        revise_story(custom, enable_illustration)
        st.rerun()

# Footer
st.divider()
st.caption(f"🤖 Powered by {get_model()} | Built for Hippocratic AI")
