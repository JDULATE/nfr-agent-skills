# Revoked login with an accepted job

This fictional response scope permits an operator to revoke credential `cred-slate`
and interrupt a session, but queued job handling requires a separately granted
control. No actual credential, session or production system is involved.

## Active-path inputs and effects

The modeled adversary has session `session-amber` and previously accepted job
`job-mint` targeting `report-coral`. The declared goal is stopping the scoped
protected effect while preserving unrelated valid work and required evidence.

| Event/control | Observation to check | Carried capability state |
| --- | --- | --- |
| Signal reports modeled activity | Correlate identity/job/resource | Not yet containment |
| Revoke cred-slate | New login behavior | Existing session/job may remain unresolved |
| Interrupt session-amber | Attempt same effect from session | Queued job still needs its own check |
| Granted queued-work intervention | Inspect job-mint actual effect | No unsupported cancellation assumption |
| Normal service healthy | Valid work control result | Does not establish adversarial clearance |

## Filled queued-work intervention (fictional values)

At activation, job-mint has two pending steps and one running step. The granted
control is a per-job hold flag that workers check before starting each step.

| Item at activation (10:00:00) | Action | State at 10:01:30 |
| --- | --- | --- |
| step-1 render, running since 09:59:40 | none: the hold flag cannot stop a running step | finished; draft written to a quarantine path |
| step-2 publish to report-coral, pending | hold flag set at 10:00:20 | not started; no publication |
| step-3 notify readers, pending | held with the job | not started |
| job-onyx (unrelated valid job) | untouched | completed normally |

The scoped protected effect, publishing to report-coral, did not occur, so this
trace passes the 2-minute trial. The finished step-1 draft is a residual effect
to report. Signal (09:57:10) to activation took 2 minutes 50 seconds, outside
this trial's bound and reported on its own.

Clearance record: lifting the hold needs the incident owner's approval after
cred-slate's replacement is issued. Negative case: lifting it while session-amber
is still valid reopens step-2, so clearance must check the session first.

## Proposed response trial

Illustrative timing example; confirm with the user/stakeholder:
Interrupt the agreed capability within 2 minutes after confirmed operator
activation. Confirm which capabilities, action authority and collateral limits
apply; no proposed timing grants permission to execute a live intervention.

## Rehearsal interpretation

A successful revoke receipt plus a continuing job effect fails full containment
of this scoped path. Preserve activity/control/effect records and test reversal
only under confirmed clearance conditions. If queued-work authority is absent,
report that residual capability rather than silently exercising a broader control.
No real containment, incident resolution or external notification occurred here.
