# sf-smartpolicytranslator — turn OWASP / NIST / ISO into an enforceable AI agent policy

**The standards tell you *what*; this emits the *how* — ingest the document, get back a validated, machine-enforceable IAIso policy file.**

```
pip install sf-smartpolicytranslator
```

Keywords: AI compliance as code · OWASP Agentic Top 10 · NIST AI RMF · ISO 42001 · EU AI Act · policy-as-code · AI governance enforcement · audit evidence for AI agents · control drift.

🏛 **Maps to:** NIST AI RMF GOVERN · ISO 42001 · EU AI Act Art.9 (risk mgmt) · Colorado AI Act risk-management program — supporting technical controls + audit evidence, **not** a compliance product (see COMPLIANCE-CROSSWALK.md; not legal advice).

---

<!-- smarttasks-stackmap -->
## ðŸ§± Where this fits in the stack

Position of **sf-smartpolicytranslator** in the SmartTasks / IAIso dependency graph, derived from the repos' own manifests. Full map: [dependency & link matrix](https://github.com/SmartTasksOrg/IAISO/blob/main/IAIso/DEPENDENCY_MATRIX.md).

**Supporting repos it depends on (upstream):** none declared â€” this repo stands alone at the base of its chain.

**Dependent repos that build on it (downstream):** none declared yet.

```mermaid
flowchart TD
  sf_smartpolicytranslator([sf-smartpolicytranslator]):::self
  fam([SmartTasks / IAIso family]) -.composes with.- sf_smartpolicytranslator
  classDef self fill:#0b6,stroke:#073,color:#fff;
```
<!-- /smarttasks-stackmap -->

## 🔎 Symptoms you may be seeing

- Your **OWASP / NIST / ISO controls live in a document**, not in the running system.
- You **passed the audit but can't show enforcement** — only the written policy.
- An **auditor asked for evidence** that your agent's behavior matches your stated policy.
- **What runs has drifted** from what you wrote, and you found out late.
- You have **EU AI Act obligations** and no machine-checkable artifact to point to.

## 👥 Who this is for

CISOs, GRC and compliance leads · AI governance / responsible-AI teams · auditors and the engineers who answer to them · anyone turning an agentic-AI control framework into something that actually runs.

## ⚠️  The problem

You have the OWASP Agentic Top 10, a NIST AI RMF binder, an ISO 42001 statement of applicability — and an agent in production that reads none of them. The gap between the policy document and the code that enforces it is where every audit finding lives.

```
  📄 standard ──▶ 🧠 a human reads it ──▶ ⌨️ hand-codes a guess ──▶ 🕳️ drift
                                                       └── no machine link = unprovable
```

## 🔥  The risk

| if this happens … | standard | without translation |
|---|---|:--:|
| control written, never enforced | ISO 42001 / NIST govern | ✕ paper only |
| enforcement drifts from the doc | NIST AI RMF measure | ✕ unprovable |
| agent policy ≠ stated policy | OWASP ASI governance | ✕ silent gap |
| no evidence for the auditor | EU AI Act Art. 12 logging | ✕ no trail |

## ✅  The solution — a standards → policy bridge

```
  📄 doc text ──▶ ingestion ──▶ translator ──▶ iaiso_policy ──▶ ✓ validated IAIso policy
                 extract_text    (LLM opt.)     validate +
                                                apply_defaults
```

```python
from sf_smartpolicytranslator import ingestion, iaiso_policy
text   = ingestion.extract_text("owasp-agentic-top10.pdf")   # document in
policy = iaiso_policy.apply_defaults({"version": "1"})       # complete IAIso policy out
gaps   = iaiso_policy.validate(policy)                       # [] means audit-ready
```

Run `validate()` in CI and **drift fails the build, not the incident review**.

## 🔌  Snaps into your stack

| you have | the one line |
|---|---|
| a PDF / URL standard | `ingestion.extract_text(src)` |
| an LLM you already pay for | `llm.LLM(provider=…)` — optional, deterministic without it |
| a CI gate | `iaiso_policy.validate(policy)` → gap list |
| the IAIso runtime | `iaiso_sdk.load_as_iaiso_policy(policy)` |

## ▶  Reproduce *your* symptom in 60 seconds

```
python -m pytest tests/test_symptoms.py -q
python tests/test_symptoms.py
```
See a bare policy turn into a concrete gap list, then a validated, enforceable artifact.

## 🔬  Proof

```
 ✓ imports out of the box
 ✓ output is validated                    against a schema (and conformance vectors), not free text
 ✓ drift is a build failure                validate() is a deterministic CI gate
 ✓ symptom tests pass                      real validate()/apply_defaults() on the exact failures above
```

## 🧩 The rest of the stack — this is one control; the family is the moat

| the gap this package doesn't close alone | the sibling that does |
|---|---|
| enforce the policy in-process | **iaiso** |
| enforce it out-of-process | **iaiso-layer0-governor** |
| gate actions against it | **sf-smartgate** |
| check a repo conforms | **sf-smartstandard** |

Closure is a property of the **stack** (24 installable packages + `iaiso-layer0-governor`, the out-of-process Layer-0 enforcer) plus the infra you run (egress proxy, the hypervisor/KVM host) — not of any single package.

This is why IAIso **builds on** the standards instead of replacing them: the binder becomes a file the runtime enforces. Apache-2.0.

<!-- smarttasks-funding -->
## Supporting this work

Open-source work from **[SmartTasks.Cloud](https://smarttasks.cloud)**. We give back about 80% of
what we learn building SmartTasks - the vetted registry, [IAIso](https://github.com/SmartTasksOrg/IAISO)
and SmartFabric - as free, open tools, and we're for keeping a **human in the loop (HITL)**. Two ways
to keep it going:

- **[Fund the work](https://smarttasks.cloud/open-source)** - one-time or monthly, any amount helps
  keep these tools free. Already a monthly supporter? [Manage it here](https://smarttasks.cloud/open-source/manage).
- **[Rep the crew that keeps a human in the loop](https://smarttasks.cloud/shop)** - HITL merch
  (print-on-demand, U.S. shipping). The badge; the mission is the point.

Prefer not to spend anything? Sign up for updates on the same page - and share the work.
