"""Current Opinion style annotated references.

Entries tagged `interest-outstanding` or `interest-special` in their `keywords` are
rendered with a leading bullet marker and, after the citation, the rating phrase and
whatever is in the entry's `annote` field.

    ••  Of outstanding interest. <one or two sentences on why it matters>
    •   Of special interest.     <ditto>

Registered as the pybtex formatting style `gabstars`; selected in _config.yml via
`bibtex_default_style`.
"""

from pybtex.plugin import register_plugin
from pybtex.richtext import Tag, Text
from pybtex.style import FormattedEntry
from pybtex.style.formatting.plain import Style as PlainStyle

MARKERS = [
    ("interest-outstanding", "••", "Of outstanding interest."),
    ("interest-special", "•", "Of special interest."),
]


class GabStarsStyle(PlainStyle):
    def format_entry(self, label, entry, bib_data=None):
        formatted = super().format_entry(label, entry, bib_data)
        keywords = {
            k.strip().lower()
            for k in entry.fields.get("keywords", "").replace("\n", " ").split(",")
        }
        for key, marker, phrase in MARKERS:
            if key in keywords:
                break
        else:
            return formatted

        annote = " ".join(entry.fields.get("annote", "").split())
        tail = " " + phrase + ((" " + annote) if annote else "")
        text = Text(Tag("strong", marker + " "), formatted.text, Tag("em", tail))
        return FormattedEntry(formatted.key, text, formatted.label)


register_plugin("pybtex.style.formatting", "gabstars", GabStarsStyle)


def setup(app):
    return {"version": "0.1", "parallel_read_safe": True, "parallel_write_safe": True}
