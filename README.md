# sf-smartpolicytranslator — turn OWASP / NIST / ISO into an enforceable AI agent policy

**The standards tell you *what*; this emits the *how* — ingest the document, get back a validated, machine-enforceable IAIso policy file.**

```
pip install sf-smartpolicytranslator
```

Keywords: AI compliance as code · OWASP Agentic Top 10 · NIST AI RMF · ISO 42001 · EU AI Act · policy-as-code · AI governance enforcement · audit evidence for AI agents · control drift.

🏛 **Maps to:** NIST AI RMF GOVERN · ISO 42001 · EU AI Act Art.9 (risk mgmt) · Colorado AI Act risk-management program — supporting technical controls + audit evidence, **not** a compliance product (see COMPLIANCE-CROSSWALK.md; not legal advice).

---

<!-- smarttasks-finder -->
## ðŸ§­ Which problem are you solving? â€” SmartTasks / IAIso system finder

SmartTasks / IAIso is a family of open-source **AI governance and safety** tools: they sit between your AI agents, LLMs
and the systems they touch, and enforce limits, consent, audit and human approval. If you arrived here from any of the
situations below, this table points you at the system that addresses it. Everything is Apache-2.0 and installable from
source; the Python pieces publish to PyPI.

**Are you dealing with any of these?**

| If you're seeing / worried aboutâ€¦ (AI Â· IT Â· infrastructure Â· security Â· OT) | The system that addresses it |
|---|---|
| **Runaway AI agents**, agents that ignore safety prompts, infinite tool-call loops, unbounded autonomous behaviour, agentic AI with no brakes | [IAIso framework](https://github.com/SmartTasksOrg/IAISO) Â· [iaiso-governor](https://github.com/SmartTasksOrg/iaiso-governor) |
| **Multi-agent / swarm** coordination risk, agents amplifying each other, cascading automation | [iaiso-governor](https://github.com/SmartTasksOrg/iaiso-governor) Â· [sf-smartmoat](https://github.com/SmartTasksOrg/sf-smartmoat) |
| **Surprise LLM bills**, token-spend runaway, no per-agent cost cap, OpenAI/Anthropic/Bedrock cost control, FinOps for AI | [sf-smartllmcost](https://github.com/SmartTasksOrg/sf-smartllmcost) |
| **Prompt injection, jailbreaks**, tool-call abuse, untrusted content steering an agent | [sf-smartprompt](https://github.com/SmartTasksOrg/sf-smartprompt) Â· [sf-smartmoat](https://github.com/SmartTasksOrg/sf-smartmoat) |
| **Secrets / PII leaking** into prompts, logs or uploads; data exfiltration by an agent; secret scanning | [sf-smartpangolin](https://github.com/SmartTasksOrg/sf-smartpangolin) |
| Needing a **human in the loop** â€” approvals for risky or irreversible actions, routed to Slack / Teams / email | [IAIso approvals + HITL](https://github.com/SmartTasksOrg/IAISO) |
| **Consent / identity / scope** for machine actions â€” OIDC, single-use tokens bound to an exact action | [sf-consentsync](https://github.com/SmartTasksOrg/sf-consentsync) |
| **OT / SCADA / ICS / industrial** exposure â€” agents touching PLCs, Modbus, OPC-UA, DNP3, IEC 61850, BACnet, EtherNet/IP, CNC machine tools | [iaiso-integrations](https://github.com/SmartTasksOrg/iaiso-integrations) Â· [sf-smarthardwareguard](https://github.com/SmartTasksOrg/sf-smarthardwareguard) |
| **Network / infrastructure** device governance, automation reaching switches, routers, firewalls | [sf-smartnetguard](https://github.com/SmartTasksOrg/sf-smartnetguard) |
| **Automotive / vehicle / robotics** control safety (CAN, UDS, ROS 2 motion commands) | [sf-smartvehicleguard](https://github.com/SmartTasksOrg/sf-smartvehicleguard) Â· [iaiso-integrations](https://github.com/SmartTasksOrg/iaiso-integrations) |
| **GPU / compute / energy** runaway â€” GPU power and thermal limits, per-process energy, Kubernetes / cgroup resource caps, datacenter & edge compute | [iaiso-integrations](https://github.com/SmartTasksOrg/iaiso-integrations) Â· [iaiso-layer0-governor](https://github.com/SmartTasksOrg/iaiso-layer0-governor) |
| **Compliance & audit** â€” EU AI Act, NIST AI RMF, ISO 42001, ISO 27001, SOC 2, GDPR, HIPAA, OWASP LLM/Agentic Top-10, MITRE ATLAS; a tamper-evident audit trail | [sf-smartstandard](https://github.com/SmartTasksOrg/sf-smartstandard) Â· [sf-smartpolicytranslator](https://github.com/SmartTasksOrg/sf-smartpolicytranslator) |
| **MCP / agent-framework** governance â€” LangGraph, CrewAI, AutoGen, OpenAI Agents SDK, Claude Agent SDK, Model Context Protocol | [iaiso-integrations](https://github.com/SmartTasksOrg/iaiso-integrations) Â· [sf-smartgate](https://github.com/SmartTasksOrg/sf-smartgate) |
| **Reliability** â€” agent failover, canary rollout, circuit-breaking, safe routing and switchover | [sf-smartfallback](https://github.com/SmartTasksOrg/sf-smartfallback) Â· [sf-smartcanary](https://github.com/SmartTasksOrg/sf-smartcanary) Â· [sf-smartroute](https://github.com/SmartTasksOrg/sf-smartroute) Â· [sf-smartswitch](https://github.com/SmartTasksOrg/sf-smartswitch) |

**The common thread:** most AI safety "hopes" the model behaves. These tools make safety *mechanical* â€” measured limits,
consent bound to the exact action, fail-closed behaviour when signals go missing, and an audit trail â€” so an agent is
contained whether or not it cooperates. New here? Start with the [IAIso framework](https://github.com/SmartTasksOrg/IAISO)
for the model, then pick the system above that matches your angle. Full list: [SmartTasksOrg on GitHub](https://github.com/SmartTasksOrg).
<!-- /smarttasks-finder -->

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
