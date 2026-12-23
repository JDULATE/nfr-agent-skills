# Rendered symbol-recognition patterns

Establish the real content and viewing conditions before proposing style changes.
These patterns contain no universal size/contrast threshold or compliance claim.

## Recognition decisions

| Observed evidence | Intervention | Trade-off | How to verify |
| --- | --- | --- | --- |
| Specific glyphs or symbols are mistaken for one another | Apply an identifier style with distinct forms for the confused pairs (sketch below) | Separating one pair may worsen another; keep the real confusing content and full symbol set in the comparison | Obtain unaided literal transcriptions under the agreed conditions; compare exact character positions with the source oracle |
| Requested assets or glyph coverage may differ from delivered content | Inspect what the target render actually uses, including fallback | Source styling cannot establish the delivered render; a fallback can change shapes without changing the string | Compare intended and actual glyph output, including a missing-asset fixture where the environment supports it |
| Scaling, spacing, or restyling is proposed | Preserve every required character in the final region, including prefixes and suffixes | Larger symbols consume space and can hide other content; a recognized fragment is not the full identifier | Inspect rendered boundaries at agreed conditions and transcribe the whole string; count clipping and substitution as failures |

Identifier-style sketch (no real font names or numeric thresholds; adapt to the
project's styling system):

```text
identifier-style:
  family: monospace family with distinguishable 0/O and l/I/1 glyph forms
  applies-to: elements showing literal identifiers only
  overflow: wrap or scroll, never clip the identifier
verify: the delivered glyph in the target render, not the declared family
```

For an illustrative recognition fixture, propose 0 symbol-transcription errors;
confirm with the user/stakeholder. Ask the user for audience, viewing setup and
allowed changes; style names and author preference cannot establish viewer recognition.
