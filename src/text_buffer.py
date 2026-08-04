# ============================================================
# TEXT BUFFER
#
# This module detects complete sentences from
# streamed LLM text.
#
# IMPORTANT:
#
# This function:
#
# - Detects normal sentence endings: . ! ?
# - Does NOT treat numbered list markers such as:
#
#       1.
#       2.
#       3.
#
#   as complete sentences.
#
# - Preserves newline characters.
# - Preserves the original text formatting as much as possible.
# ============================================================

import re


# ============================================================
# EXTRACT COMPLETE SENTENCES
# ============================================================

def extract_complete_sentences(buffer: str):
    """
    Extract complete sentences from the text buffer.

    Returns:
        complete_sentences:
            List of complete sentences.

        remaining_text:
            Text that is not yet a complete sentence.

    Important:
        Numbered list markers such as "1.", "2.", "3."
        are NOT treated as sentence endings.
    """

    sentences = []

    current_sentence = ""

    # ========================================================
    # PROCESS BUFFER CHARACTER BY CHARACTER
    # ========================================================

    for character in buffer:

        # Add current character to buffer
        current_sentence += character


        # ====================================================
        # CHECK FOR SENTENCE-ENDING PUNCTUATION
        # ====================================================

        if character not in ".!?":

            continue


        # ====================================================
        # GET TEXT BEFORE THE CURRENT PERIOD
        #
        # Example:
        #
        # "1."
        #
        # "2."
        #
        # "Hello."
        # ====================================================

        stripped_sentence = (
            current_sentence.strip()
        )


        # ====================================================
        # CHECK IF THIS IS A NUMBERED LIST MARKER
        #
        # Examples:
        #
        # 1.
        # 2.
        # 3.
        # 10.
        #
        # These should NOT be treated as complete sentences.
        # ====================================================

        is_numbered_list_marker = re.fullmatch(
            r"\d+\.",
            stripped_sentence
        )


        # ====================================================
        # IF THIS IS A NUMBERED LIST MARKER
        #
        # Keep collecting text.
        # ====================================================

        if is_numbered_list_marker:

            continue


        # ====================================================
        # NORMAL SENTENCE END
        #
        # The sentence is complete.
        # ====================================================

        sentences.append(
            current_sentence
        )


        # ====================================================
        # RESET CURRENT SENTENCE
        # ====================================================

        current_sentence = ""


    # ========================================================
    # REMAINING INCOMPLETE TEXT
    # ========================================================

    remaining_text = current_sentence


    # ========================================================
    # RETURN RESULTS
    # ========================================================

    return (
        sentences,
        remaining_text
    )