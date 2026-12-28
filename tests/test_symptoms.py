"""Does this match what you're seeing?  —  sf-smartpolicytranslator symptom reproduction.

    python -m pytest tests/test_symptoms.py -q
    python tests/test_symptoms.py

Reproduces the governance/compliance symptoms teams report, using the real
validate()/apply_defaults() API: a written policy that cannot be machine-checked
becomes a concrete gap list and then an enforceable, validated IAIso policy.
"""
from sf_smartpolicytranslator import iaiso_policy as ip


def check_symptom_written_policy_is_not_machine_checkable():
    """SYMPTOM: 'our OWASP/NIST/ISO controls live in a document, not in the system.'
    A bare doc fails validation with a precise list of what is missing — no more
    'the policy says so' hand-waving."""
    gaps = ip.validate({})
    assert isinstance(gaps, list) and len(gaps) > 0
    return gaps


def check_symptom_no_enforceable_artifact_for_the_auditor():
    """SYMPTOM: 'we passed the audit but cannot show enforcement.'
    apply_defaults() emits a complete IAIso policy that validates clean and is the
    same object the runtime enforces — that is the evidence."""
    policy = ip.apply_defaults({"version": "1"})
    gaps = ip.validate(policy)
    assert gaps == []
    assert "pressure" in policy and "consent" in policy and "enforcement_mode" in policy
    return policy, gaps


def check_symptom_policy_drift_between_doc_and_runtime():
    """SYMPTOM: 'what runs has drifted from what we wrote.'
    validate() is a deterministic gate you can run in CI on every change, so drift
    fails the build instead of surfacing in an incident."""
    good = ip.apply_defaults({"version": "1"})
    drifted = dict(good)
    drifted.pop("version")  # someone edited the policy and broke it
    assert ip.validate(good) == [] and ip.validate(drifted) != []
    return ip.validate(drifted)


if __name__ == "__main__":
    print("=" * 72)
    print("sf-smartpolicytranslator — do these symptoms match yours?")
    print("=" * 72)
    gaps = check_symptom_written_policy_is_not_machine_checkable()
    print("\n[1] 'Our controls live in a document, not in the system.'")
    print(f"    WITH policytranslator: validate(raw) -> {len(gaps)} concrete gaps, e.g. {gaps[:3]}")
    policy, _ = check_symptom_no_enforceable_artifact_for_the_auditor()
    print("\n[2] 'We passed the audit but cannot show enforcement.'")
    print(f"    WITH policytranslator: apply_defaults(...) -> a policy with sections {list(policy)}")
    print(f"    validate(policy) -> []  (clean)  -> the enforceable artifact the auditor asked for")
    drift = check_symptom_policy_drift_between_doc_and_runtime()
    print("\n[3] 'What runs has drifted from what we wrote.'")
    print(f"    WITH policytranslator in CI: a broken edit -> {drift}  -> build fails, not the incident review")
    print("\nFeed ingestion.extract_text(<your standard.pdf/url>) into your translator step to go doc -> policy.")
    print("ALL CHECKS PASSED - demonstrated on these example inputs.")
    print("(The control fired on these cases; engineering validity, not a field-efficacy claim.)")

# --- pytest entry points (assertions live in the check_* functions above) ---
def test_symptom_written_policy_is_not_machine_checkable():
    check_symptom_written_policy_is_not_machine_checkable()
def test_symptom_no_enforceable_artifact_for_the_auditor():
    check_symptom_no_enforceable_artifact_for_the_auditor()
def test_symptom_policy_drift_between_doc_and_runtime():
    check_symptom_policy_drift_between_doc_and_runtime()
