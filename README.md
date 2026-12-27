# sf-smartpolicytranslator

**Turn OWASP / NIST / ISO text into an enforceable IAIso policy file — the standards tell you *what*, this emits the *how*.**

```
pip install sf-smartpolicytranslator      # one command · imports out of the box
```

Part of the **IAIso** family: the layer that makes a standard *run*, not just sit in a binder.

---

## ⚠️  1 · The problem you already have

You have the OWASP Agentic Top 10, a NIST AI RMF binder, an ISO 42001 statement of applicability — and an agent in production that reads *none* of them. The gap between "the policy document" and "the code that enforces it" is where every audit finding lives.

```
  📄 standard (OWASP · NIST · ISO)  ──▶  🧠 a human reads it  ──▶  ⌨️ hand-codes a guess  ──▶  🕳️ drift
                                                                                 └── no machine link = unprovable
```

## 🔥  2 · The risk — named, not vague

| if this happens … | standard it maps to | without translation |
|---|---|:--:|
| control written, never enforced | ISO 42001 / NIST govern | ✕ paper only |
| enforcement drifts from the doc | NIST AI RMF measure | ✕ unprovable |
| agent policy ≠ stated policy | OWASP ASI governance | ✕ silent gap |
| no evidence for the auditor | EU AI Act Art. 12 logging | ✕ no trail |

## ✅  3 · The solution — a standards → policy bridge

```
  📄 doc text ──▶ ingestion ──▶ translator ──▶ iaiso_policy ──▶ ✓ validated IAIso policy.json
                 extract_text    (LLM opt.)     validate +        (runs the conformance vectors)
                                                apply_defaults
```

```python
from sf_smartpolicytranslator import ingestion, iaiso_policy, iaiso_sdk
text   = ingestion.extract_text("owasp-agentic-top10.pdf")   # doc in
policy = iaiso_policy.apply_defaults(iaiso_policy.validate(translated))   # → real policy
iaiso_sdk.load_as_iaiso_policy(policy)      # hands straight to the IAIso runtime
iaiso_policy.run_vectors(policy)            # proves it against shipped conformance vectors
```

One pipeline: **document in → validated, conformance-checked IAIso policy out** — the same policy the gate, the governor, and the fabric all enforce.

## 🔌  4 · Snaps into your stack

| you have | the one line |
|---|---|
| a PDF / URL standard | `ingestion.extract_text(src)` |
| an LLM you already pay for | `llm.LLM(provider=…)` — optional, deterministic without it |
| the IAIso runtime | `iaiso_sdk.load_as_iaiso_policy(policy)` |
| a CI gate | `python -m sf_smartpolicytranslator.cli …` |
| a review step | `iaiso_policy.run_vectors(policy)` → pass/fail |

## 🔬  Proof

```
 ✓ pip install sf-smartpolicytranslator   imports out of the box
 ✓ submodules are real                    ingestion · translator · iaiso_policy · iaiso_sdk · llm · pipeline · cli
 ✓ output is validated                    against a JSON schema AND conformance vectors, not free text
 ✓ LLM optional                           deterministic parser path when no model is configured
```

This is why IAIso **builds on** the standards instead of replacing them: the binder becomes a file the runtime enforces. Apache‑2.0.
