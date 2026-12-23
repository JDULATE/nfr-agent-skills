# Selected-rule checking decisions

Use supplied local rules here; do not invent external obligations.

| Observed evidence / use when | Intervention | Trade-off | How to verify |
| --- | --- | --- | --- |
| Event payload omits a field the selected schema requires | Add a schema gate for the actual required-field predicate | Previously tolerated artifacts may now fail | Submit the missing-field and complete-field fixtures |
| Event name violates the chosen naming rule | Implement the supplied lexical predicate with rule-specific output | Naming exceptions require explicit treatment | Exercise accepted and violating names at the predicate boundary |
| A checker loads a different rule revision than the report states | Bind the result to the loaded rule identity and revision | Reports must carry revision metadata | Substitute a changed rule fixture and inspect the reported identity |
| Some applicable rules have no implemented check | Enumerate rule results and retain unknown/manual status | No single unqualified green result | Remove a check and verify that the omitted rule appears unknown |
| An exception is approved for a violating artifact | Record exempted status with unmet-rule evidence and authority | More result states for consumers | Check that the same violation outside exception scope still fails |

## Local predicate sketch

Illustrative pseudocode; these local names are not standard identifiers.

```text
check_event(event, rules, exceptions):
    results = {}
    has_kind = event.contains("kind")
    results["required-kind"] = pass if has_kind and is_text(event.kind) else fail
    if not has_kind:
        results["kind-spelling"] = unknown
    else:
        results["kind-spelling"] = pass if is_text(event.kind) and lower_snake_name(event.kind) else fail
    for rule in rules:
        if rule.id not in results:
            results[rule.id] = rule.evaluate(event)   // pass, fail, or unknown
        if rule.applicability(event) == false:
            results[rule.id] = not-applicable
        if rule.applicability(event) == unknown:
            results[rule.id] = unknown
        if matching_exception(exceptions, event, rule) and results[rule.id] == fail:
            results[rule.id] = exempted   // keep the violation evidence beside it
    return {rule_revision: rules.loaded_revision, results: results}
```

Use lower_snake_name only when the supplied naming rule actually selects it.
The fixture defines its accepted characters and separator behavior explicitly.
A nontext kind fails spelling because the supplied rule requires lowercase ASCII
text; a missing kind leaves spelling unknown because there is nothing to inspect.
Do not add a preferred style as an unstated obligation.

## Scope of results

The sketch returns one result per enumerated rule.
A rule missing from `rules` has no result, which says nothing about whether it holds.
Combine it with a rule-to-check inventory before producing a whole-scope result.
