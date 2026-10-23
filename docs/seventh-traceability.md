# Capstone traceability and qualification

This is a functional **local reference capstone**, not a declaration that every
enterprise PRD/release requirement is production-qualified.

| Requirement | Local implementation / proof | Remaining boundary |
|---|---|---|
| CH24-FR-01 interfaces | Typed evaluation, job, approval APIs; OpenAPI/browser inventory | Contract migration and production compatibility policy |
| FR-02 identity/scope | Issued server-mapped principals; role/owner/tenant negative tests | Real login, expiry/revocation, SSO and tenant provisioning |
| FR-03 protected action | Atomic grade/approval transaction; wrong-role/digest/stale denial | Independent production policy review |
| FR-04 evidence | Native MCP, exact original source/arithmetic checks | Complete reviewed exam-objective content and retrieval ACLs for future private documents |
| FR-05 MCP boundary | Fixed capabilities; validated native results | Production transport/TLS and independent adversarial review |
| FR-06 budgets | Two durable jobs, three activities, three attempts each | Per-tenant fairness and production capacity/cost SLOs |
| FR-07 human approval | Exact digest, reject/expiry, idempotent apply; durable job cancellation | Real approver identity; richer approval revocation/change workflows |
| FR-08 uncertainty | Actual same-ID durable reconciliation; explicit nonterminal/error states | General exactly-once external writes are excluded |
| FR-09 telemetry/audit | W3C correlation, safe-field store, scope-filtered audit | Collector deployment, production access/retention governance |
| FR-10 release gate | Versioned retained evaluation; critical mutants block; missing coverage/review blocks | Independent security/technical review and real model qualification |
| FR-11 operations | Actual API restart and isolated application database restore | Cloud rollout/rollback ownership and full Temporal/application DR |
| FR-12 traceability | This matrix, current API diagrams, runtime/unit/browser reports | Independent manuscript/reader review and approved release evidence |

The release API intentionally cannot turn these pending gates green via client
fields. Six domain introductions are not a complete official leaf-objective
inventory. Fictional instructor rehearsal is not independent human approval.
Original source, dependency locks, image IDs and per-file inventories bind the
local evidence; no new manuscript/EPUB publication is implied.
