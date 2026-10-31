# Evidence Protocol v5.6

Evidence answers what was checked, against which contract/version, and where the proof is. Evidence classes: STATIC (file/schema/dependency), EXECUTION (runtime/build), VISUAL (actual image/video inspection), USER_CONFIRMATION (explicit acceptance), REGRESSION (preserved behavior), PLAYER_OBSERVATION (real participant actions under recorded conditions).

`criterion_result` uses the same enum as artifact `validation`: NOT_RUN, PASS, FAIL, INCONCLUSIVE. NOT_RUN means the check was not executed; PASS means observed evidence satisfies that criterion; FAIL means observed evidence contradicts it; INCONCLUSIVE means an attempt or available evidence cannot establish either. Mark lack of access NOT_RUN when no check occurred, not a fabricated FAIL. Applicability/N/A is a separate recorded decision, not a fifth result.

Artifact validation summarizes only its declared validation scope: any required FAIL -> FAIL; else any required INCONCLUSIVE -> INCONCLUSIVE; else any required NOT_RUN -> NOT_RUN; else all applicable required checks PASS -> PASS. Preserve individual results so a partial summary cannot conceal failures or omissions. An empty applicable test set cannot demonstrate runtime PASS; record validation NOT_RUN and the scope/applicability decision. Approval and freshness remain independent facts.

`gate_decision` (PASS/HOLD/RETURN) belongs to `gate-protocol.md`; a criterion PASS never automatically grants Gate PASS. Static evidence cannot replace required execution, player observation or visual inspection. USER_CONFIRMATION records authority, not unperformed tests.

For actual run/capture records and content identities use runtime-evidence.md when applicable. A source/proof fingerprint check reports only freshness; it is not a fifth validation result or approval. Changed/deleted relevant inputs or proof make affected evidence unusable for current acceptance until revalidated or a justified no-impact case is recorded. Hashes do not prove that the input set is complete, the environment is unchanged, the media was inspected or the recorded outcome is authentic.

```text
Artifact: <id/version/content identity>
Criterion / required and applicable scope: <criterion and scope>
Evidence type: <class>
Producer / reviewer / origin: <identities; independent or producer-self-check>
Environment / actions: <actual conditions>
Location: <proof or missing-access explanation>
Observed: <fact; none if NOT_RUN>
criterion_result: NOT_RUN | PASS | FAIL | INCONCLUSIVE
```
