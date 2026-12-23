# Applying another operating arrangement

Inspect actual ownership and checkpoint semantics. None of these patterns alone
promises interruption-free service, duplicate-free delivery, or reversible state.

## Distinguish a scalar readback from transition identity

If one consumer synchronously snapshots a scalar without changing arrangement or
ownership, use `adjustability`: applied-value readback and an affected-work probe
can suffice. Do not introduce a transition engine merely to expose that parameter.
If old/target ownership can coexist, application is asynchronous, or recovery must
distinguish repeated configurations, retain an applied revision or equivalent
arrangement identity with each owner/checkpoint and its accepted work.
Verify mixed application by delaying a target owner: a requested revision must
not label that owner's work applied until the owner actually adopts it.
Use existing components; offer any added authentication, persistence, server,
or response headers separately and obtain the user's yes unless already authorized.

## Transition decisions

| Observed evidence | Intervention | Trade-off | How to verify |
| --- | --- | --- | --- |
| New work can enter during a drain or transfer | Name when the old arrangement stops accepting work and which owner records target admission | Pausing admission delays work; continuing needs a declared route so accepted tasks cannot fall between arrangements | Submit work before, during, and after cutover; reconcile arrangement identity, owner, and completed outcome |
| Application can stop after ownership begins changing | Keep old in-flight and target-accepted work in separate resumable stage records (sketch below) | Checkpoints depend on real storage/acknowledgement semantics; a persisted target file does not show the receiver accepted the work | Interrupt after transfer begins, resume from retained records, and detect missing owners or repeated effects |
| Target processing writes state the old arrangement may not read | Compare actual new writes with the old reader before choosing rollback; otherwise design forward recovery | Forward recovery keeps the changed arrangement longer; reversal may need state conversion and more disruption | Rehearse from a partly processed target task, check old/new reader meanings, and record any unsupported reversal |

Per-task checkpoint record sketch (field names illustrative; map to real storage):

```text
checkpoint { id, arrangement, owner, step, ack }
transfer(task):  task.owner = old, task.step = "transferring"   # old keeps it
on target ack:   task.owner = target, task.arrangement = target, task.ack = true
reconcile():     every accepted id has exactly one owner at each checkpoint
```

An illustrative rehearsal bound is 0 unexplained lost accepted identities;
confirm with the user/stakeholder. Choose interruption and duplicate-effect rules
separately. Completion evidence includes target-processed work and ownership
reconciliation, not just successful parsing or readiness of an empty target.
