# Paste this file into the second Python cell and run it after the first.
import json


RESTORE_FORMS = {(CAP_MARKER, base): form for form, base in CAP_FORMS.items()}
RESTORE_FORMS.update({(marker, VERB_BASE): form for marker, form, _, _ in VERB_RULES})
RESTORE_PATTERN = re.compile(
    re.escape(ESCAPE_MARKER) + "(?P<literal>" + RESERVED_MARKER_PATTERN + ")"
    + "|(?P<markers>(?:" + RULE_MARKER_PATTERN + r")+)(?P<base>\w*)"
)


def restore(text):
    """Restore one text field and preserve unsupported marker sequences."""
    def replace(match):
        literal = match["literal"]
        if literal is not None:
            return literal
        return RESTORE_FORMS.get((match["markers"], match["base"]), match[0])

    return RESTORE_PATTERN.sub(replace, text)


example_jsonl = """\
{"question":"Wie heißt Du?","answer":"Ich heiße GPT."}
{"question":"Was ist Dein Name?","answer":"Mein Name ist GPT."}
{"question":"Was ist mein Name?","answer":"Dein Name ist Peter."}
"""

for line in example_jsonl.splitlines():
    original = json.loads(line)
    prepared = dict(original)
    for field in ("question", "answer"):
        prepared[field] = normalize(original[field])
        assert restore(prepared[field]) == original[field], field
    print(json.dumps(prepared, ensure_ascii=False))
