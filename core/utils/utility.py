def blueprint_to_context(bp: dict) -> str:
    """Convert the blueprint dict into a single readable context string
    for the model to consume. This ensures consistency across examples.

    Args:
        bp: Blueprint parsed dictionary.

    Returns:
         Generated string from blueprint.
    """
    return (
        f"Target Persona: {bp['target_persona']}\n"
        f"Core Insight: {bp['core-insight']}\n"
        f"Persuasion Tactic: {bp['persuasion_tactic']}\n"
        f"Key Message: {bp['key_message']}\n"
        f"Call to Action: {bp['call_to_action']}"
    )