# Import-recovery teaching example

Use this synthetic contract for the example only. Ask the user for real recovery semantics.

## Contract and practice assets

In the fictional sandbox, an import with rejected records does not automatically
retry. A learner must inspect a rejection reason, correct the source, and create
a new attempt without claiming the original attempt was successful.
Practice `import-slate` rejects `record-amber` for a missing required category.
Assessment `import-mint` rejects another record for a different known invalid category.
Both demand interpreting the reason and correcting category input; neither adds a new skill.
The fictional allowed categories are `operations` and `sales`. Contract rule taught
in the lesson: the correct category is the department named in the record's source
document. Practice `record-amber` starts with category absent and source department
operations; its key corrects it to `operations`. Assessment case 1 (`import-mint`)
starts with unsupported `archived` and source department sales; its key corrects it
to `sales`. Assessment case 2 (`import-birch`) starts with unsupported `retail` and source
department operations; its key corrects it to `operations`, and the expected new
attempt is accepted. Keep those keys with the instructor, not in the learner
assessment prompt; the learner sees the record, its source document, and the reason. Successful output is a new
accepted attempt with the corrected record; the original rejection remains in history.

| Stage | Input/state | Learner output | Carried evidence |
| --- | --- | --- | --- |
| Explanation | Contract and rejection meanings | Identify original failed/partial result | Material/product revision |
| Guided exercise | import-slate plus correction hints | Corrected source and new accepted attempt | Hints recorded |
| Reset | Modified sandbox fixture | Original rejection state restored | No accepted attempt left for next learner |
| Assessment 1 | import-mint; answer-bearing steps withheld | Category sales from source; new accepted attempt | Output, reasoning, help retained |
| Assessment 2 | import-birch; answer-bearing steps withheld | Category operations from source; new accepted attempt | Output, reasoning, help retained |

## Specification example

Illustrative assessment scope; confirm with the user/stakeholder:
Use 2 changed-instance assessment cases with contrasting category corrections.
For the agreed prerequisites, require the confirmed task output and explanation
under the permitted assistance rule. No timing promise or credential is implied.

## Concrete negative case

Reset before and after (fictional sandbox state for the next learner):

| State | import-mint history | Accepted attempts | Scorable? |
| --- | --- | --- | --- |
| Before repair | rejected attempt-1, accepted attempt-2 (previous learner) | 1 | No: a learner could point to attempt-2 without doing the work |
| After repair | rejected attempt-1 only | 0 | Yes: declared starting state restored |

Reject the before fixture and score only after the after state is inspected. If the instructor names the category correction,
classify the result as assisted rather than independently demonstrated.

These are proposed assets and checks, not a training outcome. Passing this sandbox
would establish neither live-system permission nor retention after an untested delay.
