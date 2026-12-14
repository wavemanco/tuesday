# Job Underwriting Dossier — Product Manager, Platform APIs at Quartzline

**Decision: conditional_go.** Strong adjacent fit from seven years of integration leadership; the PM-title requirement is a transferability gap, not a capability one. Conditions: the bridge is positioned as adjacent (never as PM experience), and the squad-authority question verifies in interviews.

```json
{
  "dossier_version": "1.3",
  "generated_by": { "skill": "job-underwriter", "at": "2026-12-07" },
  "role": { "title": "Product Manager, Platform APIs", "company": "Quartzline", "stage": "interviewing" },
  "sections": {
    "role_profile": {
      "title": "Product Manager, Platform APIs",
      "company": "Quartzline",
      "responsibilities": ["Own the roadmap for the partner-facing API platform", "Run discovery with integration partners", "Write specs and drive delivery with two engineering squads", "Define and track adoption metrics"],
      "requirements": [
        { "id": "R1", "text": "3+ years product management experience", "priority": "must_have" },
        { "id": "R2", "text": "Shipped API or platform products", "priority": "must_have" },
        { "id": "R3", "text": "Technical fluency: API docs, schemas", "priority": "important" },
        { "id": "R4", "text": "Stakeholder management across engineering, sales, customers", "priority": "important" },
        { "id": "R5", "text": "Agile delivery experience", "priority": "preferred" }
      ],
      "unknowns": ["Decision authority versus the two squad leads", "How adoption is measured today"]
    },
    "decision": { "status": "conditional_go", "summary": "Adjacent fit with a credible bridge; positioning discipline is the condition.", "hard_gates": [], "severe_red_flags": [] },
    "handoff_to_mock_interview": {
      "high_priority_requirements": ["3+ years product management experience (R1)", "Shipped API or platform products (R2)", "Stakeholder management across engineering, sales, customers (R4)"],
      "verified_candidate_evidence": [
        "Led 30+ end-to-end client integrations of the vendor's REST APIs — scoping, requirements, architecture, UAT, go-live — high confidence, inspectable (integration playbook provided)",
        "Wrote the internal integration playbook their team uses — high confidence, inspectable",
        "Ran quarterly roadmap-input sessions feeding client evidence to product — medium confidence: confirmed, limited inspectable proof, expect a probe"
      ],
      "uncertain_or_weak_areas": [
        { "requirement": "3+ years product management experience (R1)", "gap_type": "transferability", "confidence": "low", "allowed_interview_strategy": "bridge" },
        { "requirement": "Owning a roadmap and prioritization authority (R1 sub-claim)", "gap_type": "capability", "confidence": "none", "allowed_interview_strategy": "acknowledge_gap" },
        { "requirement": "Agile delivery inside a product org (R5)", "gap_type": "discovery", "confidence": "low", "allowed_interview_strategy": "clarify" }
      ],
      "likely_interviewer_objections": ["You have never held the PM title or owned a roadmap — why should we hire you into one instead of a PM with three years of the actual job?"],
      "opportunity_risks_to_validate": ["Decision authority versus the two squad leads is asserted in the JD but not evidenced", "Adoption metrics are named as a responsibility but no current baseline is stated"],
      "questions_for_employer": ["Which roadmap decisions does this PM make alone, and which belong to the squad leads?", "How is partner API adoption measured today, and what is the current baseline?"],
      "prohibited_claims": ["Having held a product manager title or role", "Having owned a product roadmap", "Having set prioritization for an engineering squad"]
    }
  }
}
```
