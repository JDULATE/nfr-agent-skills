# Supported-choice and resolution patterns

Establish actual option meanings from the reader and owner before applying these
choices. A schema is not evidence of live transition behavior.

## Establish a missing runtime setting surface

| Observed evidence | Intervention | Trade-off | How to verify |
| --- | --- | --- | --- |
| A hardcoded value has no supported change path | Give it a scoped location, the existing value as default, a domain check, and a point-of-use reader | An in-memory choice is lost on restart; persistence is an offered extension | Check default behavior, rejection without mutation, and the actual consumer's resolved value |
| No caller or interface is specified | Reuse the existing authorized invocation path, or propose an in-process setter under the same privileges | It offers no new remote administration interface | Invoke through that boundary and check that no new server or external endpoint was added |
| The surface exists but new values must affect active processing | Hand application timing and running-work semantics to `adjustability`; use `reconfigurability` if ownership or arrangement changes | Valid options alone cannot establish safe application | Compare resolved choice with affected work at the chosen boundary |

Settle the location and who may change it before implementation. Keep any new
authentication, persistence, server, or response headers as offered extensions
requiring the user's yes unless already requested. Use applied-value readback
for an unambiguous synchronous consumer; require an applied revision only when
asynchronous or partial application needs change identity across consumers/work.

## Choice contract decisions

| Observed evidence | Intervention | Trade-off | How to verify |
| --- | --- | --- | --- |
| Individually valid keys can express an unsupported combination | Validate the resolved document as a whole and name the conflicting keys | Rejecting old combinations can break existing documents; retaining ignored legacy keys needs an explicit compatibility policy | Pair valid documents with conflicting, unknown, and compatibility inputs; compare accepted meaning with the consumer's observed choice |
| Defaults and overrides treat explicit empty or false like absence | Carry a supplied/absent tag per key through the declared precedence (sketch below) | Explicit semantics may expose previously ambiguous inputs; changing their meaning needs an owner decision | Resolve omitted, empty, false, and competing-source fixtures; retain the winning source and reject merges that become invalid |
| A valid key is ignored or overridden by its consumer | Expose the selected value and winning source at the declared scope | The resolution view has its own access boundary; it must not dump all configuration contents | Change a supported choice, follow it to the actual consumer, and compare behavior with the resolved meaning |

Supplied-aware resolver sketch (pseudocode; adapt names to the project):

```text
resolve(layers in precedence order low->high, keys):
  for key in keys:
    winner = last layer where key is present   # presence, not truthiness
    result[key] = (winner.value, winner.name)  # false/empty stay supplied
  if combination(result values) not in supported_pairs:
    reject(conflicting keys, their winning sources)   # no silent repair
  return result
```

An illustrative schema-fixture target is 0 silently accepted unknown keys;
confirm with the user/stakeholder. Some real systems intentionally retain unknown
extension keys; obtain that policy rather than imposing this example universally.
Record supported domains, dependencies, defaults, precedence, scope, effective
observation, compatibility handling, and the owner for each unresolved meaning.
