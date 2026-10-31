# Artifact State Protocol v5.1

Track independent facts instead of a single linear pipeline state:

- `approval`: OPEN, REVIEW, CONFIRMED, FROZEN. A draft can be reviewed before approval. CONFIRMED means the named authority accepted the declared scope; FROZEN protects declared locked fields.
- `freshness`: CURRENT, STALE, SUPERSEDED. STALE means consumed information changed and impact is unresolved; SUPERSEDED means a newer approved version replaces it for new work.
- `validation`: NOT_RUN, PASS, FAIL, INCONCLUSIVE. Its evidence is bound to the exact artifact content and environment; it does not grant design approval.

The artifact's record maintainer reflects the named user/project authority's acceptance as CONFIRMED and records the authority, scope and locked fields when that acceptance is FROZEN; producing or testing the artifact does not supply that approval. After a consumed-input change, restore CURRENT only when the impact is resolved and the current dependencies plus affected checks or a justified no-impact finding are recorded. Changed content needs a new version; preserve old records, and mark an old revision SUPERSEDED when its replacement is accepted. Approval and validation remain separate throughout.

Only CURRENT dependencies with the approval appropriate to the task can support production. Experiments can explicitly consume drafts without upgrading them to approved production inputs. QA may inspect any state. FROZEN + STALE is valid: preserve that historical record, do not reuse its old PASS for current work.

Create a new id/version record when content changes; record its parent. Preserve frozen files using immutable paths or a resolvable Git revision. Mark the older current version SUPERSEDED when the replacement is accepted. Keep the newer candidate REVIEW until accepted; a failed candidate does not silently displace the accepted version.

Derivation lives in dependencies (`artifact-id@version`, consumed fields), not in source approval. Mark only actual dependents STALE. Content changes or changed consumed inputs reset applicable validation to NOT_RUN until fresh evidence exists. Keep old evidence linked as historical evidence. `locked_fields` and `flexible_fields` state the approved change boundary; flexibility does not waive revalidation of modified behavior.

Result definitions and aggregation of validation follow `evidence-protocol.md`. Gate decisions use a separate namespace in `gate-protocol.md`; no value in approval/freshness/validation supplies an acceptance profile or a delivery status.
