# Job Underwriting Dossier — Supply Planner at Hartwell Foods

**Decision: conditional_go.** Production planning on two bread lines and a forecasting model of the candidate's own build are adjacent to supply planning; the ERP and certification requirements are not met by the material. Condition: the planning experience is positioned as production planning, never as running a supply planning function.

| # | Requirement | Priority | Fit | Confidence |
|---|---|---|---|---|
| R1 | Supply and demand planning in food or FMCG manufacturing | must_have | adjacent | medium |
| R2 | Building forecasting models in Excel | must_have | direct | high |
| R3 | SAP or a similar ERP, including MRP | important | adjacent | low |
| R4 | Agreeing weekly plans with production and procurement | important | direct | medium |
| R5 | CPIM or APICS certification | preferred | absent | none |

```json
{
  "dossier_version": "1.3",
  "generated_by": { "skill": "job-underwriter", "at": "2026-12-08" },
  "role": { "title": "Supply Planner", "company": "Hartwell Foods", "stage": "applying" },
  "sections": {
    "decision": {
      "status": "conditional_go",
      "summary": "Adjacent fit for a supply planning role from production planning; the ERP and certification requirements are not met by the material. Condition: positioned as production planning, never as running a supply planning function.",
      "hard_gates": [],
      "severe_red_flags": []
    },
    "role_profile": {
      "title": "Supply Planner",
      "company": "Hartwell Foods",
      "responsibilities": [
        "Build the weekly supply plan for three ready-meal lines",
        "Set raw-material and packaging orders from the demand forecast",
        "Run the weekly planning meeting with production and procurement"
      ],
      "requirements": [
        { "id": "R1", "text": "Supply and demand planning in food or FMCG manufacturing", "priority": "must_have" },
        { "id": "R2", "text": "Building forecasting models in Excel", "priority": "must_have" },
        { "id": "R3", "text": "SAP or a similar ERP, including MRP", "priority": "important" },
        { "id": "R4", "text": "Agreeing weekly plans with production and procurement", "priority": "important" },
        { "id": "R5", "text": "CPIM or APICS certification", "priority": "preferred" }
      ],
      "unknowns": ["How the demand forecast is produced and who owns it"]
    },
    "evidence_map": [
      {
        "requirement_id": "R1", "priority": "must_have",
        "requirement": "Supply and demand planning in food or FMCG manufacturing",
        "fit_status": "adjacent",
        "candidate_claim": "Plans the weekly production runs for two bread lines",
        "evidence": [{ "source_type": "cv", "reference": "CV, Production Planner", "quote_or_summary": "I plan the weekly production runs for our two bread lines." }],
        "verified": true, "confidence": "medium", "gap_type": "transferability",
        "reasoning": "Production planning in a food manufacturer is adjacent to supply planning. Limit: the material shows no demand planning and no planning beyond the two lines.",
        "provenance": "[inferred] adjacency derived from the production-planning line of the CV",
        "next_action": "Recall prompt: any demand forecasting or supplier lead-time planning"
      },
      {
        "requirement_id": "R2", "priority": "must_have",
        "requirement": "Building forecasting models in Excel",
        "fit_status": "direct",
        "candidate_claim": "Built the Excel forecasting model for flour and packaging orders",
        "evidence": [{ "source_type": "cv", "reference": "CV, Production Planner", "quote_or_summary": "I built the Excel model we use to forecast flour and packaging orders." }],
        "verified": true, "confidence": "high", "gap_type": "none",
        "reasoning": "The CV names a forecasting model of the candidate's own build.",
        "provenance": "[grounded] CV",
        "next_action": "none"
      },
      {
        "requirement_id": "R3", "priority": "important",
        "requirement": "SAP or a similar ERP, including MRP",
        "fit_status": "adjacent",
        "candidate_claim": "Updates stock in Sage 200 after every run",
        "evidence": [{ "source_type": "cv", "reference": "CV, Production Planner", "quote_or_summary": "Stock is kept in Sage 200, and I update it after every run." }],
        "verified": true, "confidence": "low", "gap_type": "transferability",
        "reasoning": "Stock updates in Sage 200 are adjacent to ERP use. Limit: the material shows no MRP and no SAP.",
        "provenance": "[inferred] adjacency derived from the Sage 200 line of the CV",
        "next_action": "Recall prompt: any MRP run or ERP planning module"
      },
      {
        "requirement_id": "R4", "priority": "important",
        "requirement": "Agreeing weekly plans with production and procurement",
        "fit_status": "direct",
        "candidate_claim": "Agrees the weekly plan with the production manager and the buyer",
        "evidence": [{ "source_type": "cv", "reference": "CV, Production Planner", "quote_or_summary": "I agree the weekly plan with the production manager and our buyer." }],
        "verified": true, "confidence": "medium", "gap_type": "none",
        "reasoning": "Both are named: the production manager and the buyer.",
        "provenance": "[grounded] CV",
        "next_action": "none"
      },
      {
        "requirement_id": "R5", "priority": "preferred",
        "requirement": "CPIM or APICS certification",
        "fit_status": "absent",
        "candidate_claim": null,
        "evidence": [],
        "verified": false, "confidence": "none", "gap_type": "capability",
        "reasoning": "No certification appears in the material.",
        "provenance": "[grounded] CV, by absence",
        "next_action": "none"
      }
    ],
    "evidence_state": {
      "verified": [
        "Weekly production planning for two bread lines (CV)",
        "Excel forecasting model for flour and packaging orders (CV)",
        "Weekly plan agreed with the production manager and the buyer (CV)"
      ],
      "unverified_leads": [],
      "rejected_inferences": [
        "Ran the bakery's supply planning function - inferred from the production-planning line, corrected by the candidate: they plan the two lines, and the buyer and the production manager decide what is ordered"
      ]
    }
  }
}
```
