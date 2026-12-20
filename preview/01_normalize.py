# Paste this file into the first Python cell.
import re
from collections import namedtuple


CAP_MARKER = "[CAP]"
ESCAPE_MARKER = "[ESC]"
CAP_FORMS = {"Wie": "wie", "Was": "was"}
VERB_BASE = "heißen"
VerbRule = namedtuple("VerbRule", ["marker", "form", "prefix", "suffix"])
VERB_RULES = (
    VerbRule("[V1SG]", "heiße", r"\bIch\s+", r"\b"),
    VerbRule("[V2SG]", "heißt", r"\b", r"\b(?=\s+Du\b)"),
)

CAP_PATTERN = re.compile(
    r"\A(\s*)(" + "|".join(re.escape(form) for form in CAP_FORMS) + r")\b"
)
RULE_MARKERS = (CAP_MARKER,) + tuple(rule.marker for rule in VERB_RULES)
RULE_MARKER_PATTERN = "|".join(re.escape(marker) for marker in RULE_MARKERS)
RESERVED_MARKER_PATTERN = RULE_MARKER_PATTERN + "|" + re.escape(ESCAPE_MARKER)


def normalize(text):
    """Prepare one text field for the preview tokenizer."""
    text = re.sub(RESERVED_MARKER_PATTERN, ESCAPE_MARKER + r"\g<0>", text)
    text = CAP_PATTERN.sub(
        lambda match: match[1] + CAP_MARKER + CAP_FORMS[match[2]], text
    )
    for rule in VERB_RULES:
        pattern = "(" + rule.prefix + ")" + re.escape(rule.form) + rule.suffix
        text = re.sub(pattern, r"\g<1>" + rule.marker + VERB_BASE, text)
    return text
