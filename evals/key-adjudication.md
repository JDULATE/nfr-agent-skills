# Routing key adjudication

Before this change every `vague` prompt accepted only `ask`. Some of those prompts
contain a word that already names one quality's boundary, so routing straight to
that skill is a correct answer, not a guess. For those 68 prompts the key now
accepts that skill **or** `ask`. No prompt lost `ask`, no prompt text changed, and
no other group changed, so no previously correct answer becomes wrong.

Rule used: accept the skill only when a word in the prompt itself selects one side
of that skill's routing question (for example "across nodes" is placement, "swap"
is substitution). Prompts that stay open between siblings ("Make this faster.",
"Make this configurable.", "Keep checkout working.") keep `ask` only. The adjudication
was made from the prompt wording and each skill's routing question, before
rescoring any run.

The previous key is kept unchanged at `evals/history/routing-key-before-adjudication.json`.

| id | prompt | also accepts | cue in the prompt |
| --- | --- | --- | --- |
| r-0d6c45b5898145ff | Both changes help alone but not together. | additivity | help alone but not together: the gains do not combine |
| r-1e6b8acc8d9139d7 | Can this model cover more cases? | generality | cover more cases: one abstraction |
| r-d8fbd88e3c5c9e47 | Can we actually build this? | feasibility | can we build: initial achievability |
| r-9d5130866c3f7b13 | Can we afford this export? | affordability | afford: a spending question |
| r-157b888a5921cb23 | Can we get rid of this machinery? | simplicity | remove machinery: an unnecessary mechanism |
| r-8bb78924fbb37f35 | Can we make upgrades less painful? | installability | upgrades: setup/upgrade on a target |
| r-97d13e456376587b | Can we prove this can't happen? | provability | prove: a proof under assumptions |
| r-395aa30520cc1f56 | Can we run both versions? | compatibility | run both: coexistence |
| r-90a885445e668703 | Changing config loses work. | reconfigurability | changing config loses work: the transition |
| r-452685b877e17f09 | Changing networks breaks my work. | mobility | changing networks: continuity while moving |
| r-3caae219ae15a22e | Does this pass on a rerun? | repeatability | rerun: same-setup repetition |
| r-544e2a4c3a959b68 | Fit this tool to our team. | tailorability | fit to our team: context fitting |
| r-e202f25015e74188 | Give on-call a way to stop this. | controllability | a way to stop: one command's effect |
| r-43cc98bae0a49eaf | Give responders better controls. | defensibility | responders: active containment |
| r-3a93b57e292b6093 | Give the installation more headroom. | expandability | installation headroom: admitting resources |
| r-136e0a1f295bde94 | Help me debug this failure. | debuggability | debug this failure: one execution |
| r-56677163d27567d6 | Help us hand this project over. | transferability | hand over: assets to a recipient |
| r-52c0dc8b3ab03d92 | Help us wire these services together. | integratability | wire together: assembly work |
| r-65962c0fc744f0cf | Help us with a customer issue. | supportability | customer issue: a support case |
| r-e7f93ec80c7a461b | Is this still worth running? | viability | still worth running: continued value |
| r-cc382c417659b490 | Keep one workload from hurting another. | quality-of-service | one workload vs another: competing classes |
| r-433b980de66d650c | Keep this working as I move. | mobility | as I move: continuity while moving |
| r-f9b80679850c9047 | Keep us working through a disaster. | survivability | through a disaster: severe disruption |
| r-591489b007912170 | Let admins tweak this. | adjustability | tweak: tune a value |
| r-2875138ec6d35605 | Make our backups useful. | recoverability | backups: restored state |
| r-9bc5df77b7002ca8 | Make the screen explain itself. | self-descriptiveness | screen explains itself: state/action context |
| r-e906f9ac93ac06df | Make the system easier to understand. | understandability | the system: whole-system model |
| r-8bfd522e94801264 | Make these rules precise. | formality | precise rules: precise notation |
| r-94e3d0d51dd15ca6 | Make this code easier to read. | readability | code easier to read: reading representation |
| r-53bb9c6161763cce | Make this dataset less identifying. | anonymity | less identifying: identity linkage |
| r-1d3450cfae00e2ec | Make this easier to look after. | maintainability | look after: recurring upkeep |
| r-70a726446274b284 | Make this input path immune. | immunity | immune: names the class-exclusion claim |
| r-5bcdd44bf4b7c3e5 | Make this integration secure. | security-control-and-security | secure: broad threat/control design |
| r-b4f2c7711d799a00 | Make this service greener. | sustainability | greener: environmental stewardship |
| r-cfa11658661e7b94 | On-call can't finish the job. | operability | finish the job: a complete operator task |
| r-3e20a3b68eff4295 | People do not enjoy this. | likeability | enjoy: subjective response |
| r-68c83d508f9634a9 | People misread these IDs. | legibility | misread IDs: character recognition |
| r-e5a4d18a59da6042 | Put a new API around this old function. | wrappability | API around old function: wrapping |
| r-2eec4750902942a8 | Should we keep this product? | viability | keep the product: continued value |
| r-b757ae54a49d084a | Some feature combinations don't work. | variability | feature combinations: product-family rules |
| r-f6f5291508e402a3 | Sometimes this call is much slower. | predictability | sometimes much slower: run-to-run spread |
| r-68251e946af55326 | Split this module up. | decomposability | split: separating responsibilities |
| r-fe27712e62d948ec | Spread this work across nodes. | distributivity | across nodes: placement |
| r-2a15293fe4223b00 | Stop adding a special case for every input. | generality | special case per input: one abstraction |
| r-2820e20b462b3c0d | Stop copying this helper. | reusability | copying a helper: reuse one artifact |
| r-212779d1e8c015fc | Stop the import corrupting data. | integrity | corrupting data: unintended alteration |
| r-f02044e5b76544fb | Swap this backend. | replaceability | swap: substitute the implementation |
| r-c767a2d18ade0424 | Tell us who did this. | accountability | who did this: actor attribution |
| r-ebe06c04252d4ce8 | The export feature is missing. | functionality | feature missing: absent capability |
| r-241bf7e42eedd129 | The package layout is a mess. | structuredness | package layout: dependency organization |
| r-c378de28f4a6b0c7 | The pause button doesn't help. | controllability | pause button: one command's effect |
| r-cdb119bd268c8ba9 | The receiver doesn't understand our export. | interoperability | receiver doesn't understand: exchanged meaning |
| r-5c2b9641f0aa635c | The report sounds too sure. | certainty | too sure: confidence beyond evidence |
| r-55de38f948e12b22 | These imports go everywhere. | structuredness | imports everywhere: dependency organization |
| r-4cada3939b1a1220 | These screens disagree. | consistency | screens disagree: representations disagree |
| r-8603efdd7d009787 | This feature doesn't fit our workflow. | suitability | doesn't fit our workflow: task fit |
| r-d80e4afa0c3a60d8 | This feels overengineered. | simplicity | overengineered: unnecessary mechanisms |
| r-f9a6306357de5710 | This is hard to test. | testability | hard to test: control/observation seams |
| r-43071ab7a17cb5f6 | This rule language can't say what we need. | expressiveness | can't say: inexpressible distinction |
| r-212433c508cb6344 | Use the validator in the CLI too. | reusability | same validator in another context |
| r-779c30432ea37800 | We need a demo for the reviewers. | demonstrability | demo: inspectable demonstration |
| r-13028345a362fe87 | We need another language. | localizability | another language: language adaptation |
| r-d3dc202ad6acb822 | We need better fleet controls. | manageability | fleet: many targets |
| r-25efb477bee0fd0a | We need different editions. | variability | editions: product-family variants |
| r-5174f6e026d7200e | We need to stop using the old provider. | replaceability | stop using the old provider: substitution |
| r-5d6985e8f00a2ac7 | We need to support cancellation. | functionality | support cancellation: absent operation |
| r-d13d56649866b943 | What exactly are we counting? | measurability | what are we counting: measurement definition |
| r-50cd37978f2a9caf | Which worker owns this job? | distributivity | which worker owns: placement/ownership |
