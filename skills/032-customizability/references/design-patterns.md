# Stakeholder-authored artifact patterns

Inspect the real grammar and host boundary. These choices do not establish an
existing plugin facility or support for an arbitrary scripting language.

## Authoring decisions

| Observed evidence | Intervention | Trade-off | How to verify |
| --- | --- | --- | --- |
| Stakeholders need results beyond built-in choices | Store author-owned content and select it through the normal feature invocation | Authoring adds compatibility and ownership obligations; a hardcoded customer branch does not remove them | Edit content independently of host source; compare the normal result with the content's expected, non-preset result |
| Custom artifacts read host fields or request actions | Expose only agreed public data and explicit operations; reject anything else | Restricted inputs can make a desired result impossible; expose the missing capability instead of reading private state | Exercise available fields and a forbidden expression; check the declared rejection with no partial output |
| Saved drafts, previews, and active artifacts can diverge | Define which revision each invocation uses and how an invalid edit affects the prior selection | Keeping the previous revision preserves use but can conceal a failed edit unless the author sees the invalid result | Save a changed draft, preview, invoke normally, and compare revision traces; save an invalid draft and confirm the prior selection still runs |

Token renderer sketch with reject-on-unknown (pseudocode for an invented grammar):

```text
render(artifact, public_inputs):
  for each segment in parse(artifact.content):   # parse fails on unclosed [[
    if segment is literal: append(segment)
    elif segment.token in public_inputs: append(public_inputs[segment.token])
    else: reject("unsupported token", segment.token)  # never drop or guess
  return output, artifact.revision
```

For an illustrative starting scope, demonstrate 1 user-authored artifact;
confirm with the user/stakeholder. Obtain actual grammar, allowed data, authoring
rights, result contract, failure behavior, revision lifecycle, and host-change scope.
