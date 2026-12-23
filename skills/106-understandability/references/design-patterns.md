# Source-grounded system model patterns

Model the path needed for the audience's questions. Distinguish an explanation
of implemented behavior from a proposed design before drawing responsibilities.

## Model decisions

| Observed evidence | Intervention | Trade-off | How to verify |
| --- | --- | --- | --- |
| Readers know component names but not who changes a business state or whose record makes it authoritative | Add a writer/reader ownership table for the path (sketch below) | Listing every module hides the relevant owner; excessive abstraction omits the writer/reader distinction | Trace selected writes and reads in source, reconcile diagram and narrative, and ask which component makes the outcome true |
| Acceptance, queued work, persisted result, and visible completion happen at different points | Show each intermediate state relevant to the audience's task | More states cost explanation; collapsing them implies an acknowledgement proves the result | Walk the normal path and an interrupted handoff; predict what exists, what is absent, and what can be concluded |
| An explanation claims readers understand relationships | Test with causal prediction scenarios across owners, not name recall | A narrow set cannot prove a complete model; harder questions may need context the audience never had | Supply agreed material and fresh cases without hints; score against the source key and name the missing causal link |

Writer/reader ownership sketch (fill from source; names here are placeholders):

```text
| State or record      | Writer (component, step) | Readers           | Authoritative for |
| {job_record.phase}   | {api: submit}, {worker}  | {status_reader}   | {readiness}       |
| {artifact}           | {worker}                 | {download}        | {content only}    |
| {acknowledgement}    | {api}                    | {caller}          | {handoff only}    |
```

An illustrative trial asks 3 causal questions with required answers correct;
confirm with the user/stakeholder. Ask the user which audience, material, states,
and failure paths make that trial meaningful. Source consistency and audience
prediction evidence remain separate; author fluency establishes neither by itself.
