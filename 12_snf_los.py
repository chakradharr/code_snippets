 Exploring MeshOS for the Readmission Avoidance Model

## Handoff brief for a follow-on agent

**Purpose:** Provide the context, proposed use case, demo plan,
discovery questions, and concrete next steps for evaluating CVS
Enterprise AI's MeshOS platform in the context of the Readmission
Avoidance / readmission prediction workflow.

**Audience:** A follow-on agent or data scientist who will explore
MeshOS, its memory files, graph database/knowledge graph, and its
integration with Claude.

**Status:** Exploratory. The actual CVS MeshOS implementation,
interfaces, supported features, and integration mechanisms have not yet
been verified. Treat all MeshOS capabilities described as hypotheses to
validate, not confirmed product behavior.

------------------------------------------------------------------------

# 1. Executive summary

The team is exploring MeshOS, a platform developed by the CVS Enterprise
AI team. It has been described internally as a tool for storing memory
files and representing knowledge in a graph database. The initial
comparison was to Obsidian because Obsidian offers interconnected notes
and a visual knowledge graph.

The proposed evaluation is not simply whether MeshOS can store
documents. The key question is whether it can help data scientists and
AI assistants retrieve, connect, and reuse project knowledge across the
data science lifecycle.

A particularly relevant pilot is the **Readmission Avoidance /
readmission prediction model**. The proposed demonstration would connect
model documentation, feature definitions, data sources, business rules,
monitoring information, and prior investigations. Claude would receive a
natural-language question, search MeshOS through its supported
integration, follow graph relationships where supported, retrieve
relevant documents, and synthesize an answer with source references.

The desired outcome is a practical demonstration of whether MeshOS can
reduce repeated investigation, preserve technical rationale, improve
knowledge transfer, and give AI assistants useful project context.

## Core idea

> Move beyond storing project documents. Build connected, reusable
> project knowledge that people and approved AI assistants can discover
> and use.

------------------------------------------------------------------------

# 2. Conversation context and initial framing

The initial presentation objective was to give data scientists a concise
introduction to MeshOS:

1.  What MeshOS is.
2.  What it can do.
3.  How memory files and graph relationships work.
4.  Where it may be useful in data science and analytics workflows.
5.  How the team could evaluate it through a practical use case.

The recommended framing was:

**MeshOS as a potential knowledge and memory layer for AI-assisted data
science.**

Obsidian is a useful conceptual analogy for interconnected notes and
knowledge graphs, but it must not be presented as proof that MeshOS has
the same architecture or features. MeshOS is an internal CVS Enterprise
AI tool, and its exact implementation needs to be confirmed with its
owners.

## Why this matters to data scientists

Project knowledge is often spread across:

-   JIRA tickets and project backlogs.
-   Confluence pages and design documents.
-   GitHub repositories and code comments.
-   SQL scripts, notebooks, and experiment outputs.
-   Model documentation and monitoring dashboards.
-   Emails, meeting notes, and individual team members' knowledge.

Examples of questions that can be difficult to answer later:

-   Why was a feature included or excluded?
-   Which source table supplies a model feature?
-   What business rule affects a prediction or outreach workflow?
-   Have we seen a similar model performance issue before?
-   What assumptions were used in the previous model version?
-   What changed between model versions, and why?
-   Which prior experiment or investigation is relevant to the current
    issue?

A connected knowledge layer may make this information easier to retrieve
and relate, provided that MeshOS supports the necessary ingestion,
relationship, retrieval, permissions, and integration capabilities.

------------------------------------------------------------------------

# 3. Relevant readmission-model context

The pilot should use a small, synthetic or appropriately de-identified
representation of the readmission model. Do not place PHI or
confidential production data into an unapproved environment.

The following is relevant project context available for designing the
use case. The follow-on agent should verify current definitions and
source documents with the model owner before treating any of it as
authoritative.

## 3.1 Model and analytical approach

-   The current model approach discussed for risk-adjusted readmission
    analysis is XGBoost.
-   The retrospective analysis compares observed versus expected 30-day
    readmissions at facility/vendor level.
-   The analysis has covered cases from 2024 through the end of 2025.
-   Historical reference rates were derived using 2023 data (January 1,
    2023 through December 31, 2023), grouped by DRG, discharge type, and
    diagnosis grouping.
-   Facility-specific historical rates were not used in that
    reference-rate construction.
-   Other predictive/contextual features include claims utilization,
    SDOH, and other information available before the index event.
-   The described feature lookback for relevant utilization information
    is six months before the index date / medical case start. Confirm
    the exact index-date convention and implementation in the current
    code and documentation.
-   A potential production approach discussed was to score 2026 cases
    using a model trained/calibrated on 2025 data, 2026 scoring-time
    features, and 2025 reference information. This is a design idea to
    validate, not an approved production specification.
-   The retrospective model was observed to underpredict across nearly
    all deciles in one analysis, while pilot results were above
    expected. This is an important example of a finding that should be
    connected to its data, cohort, period, calibration, and methodology
    rather than stored as an isolated statement.

## 3.2 Related operational/readmission avoidance context

Other relevant workflow concepts include:

-   Acute and SNF pathways may have different authorization and
    operational context.
-   Acute cases are associated with acute inpatient authorization; SNF
    cases with SNF authorization.
-   A threshold of at least 12.5 and a days-since-discharge window of
    0--4 were discussed for a particular workflow. Verify the exact
    score, units, eligibility, and use before loading it into the pilot.
-   An acute-to-SNF card may be suppressed when outreach is already
    active.
-   RAP-to-CEC and related workflow data were discussed, including a
    table referred to as SHJ RAP-to-CEC.
-   SHJ launched in mid-2025; Q3/Q4 2025 data were considered cleaner
    for certain analyses.
-   Post-discharge score performance was discussed with MAE of
    approximately 2.3 days and 97.0% within four days for current
    performance versus 97.66% predicted. Verify cohort, evaluation
    period, target definition, and source before using these figures in
    a demo.

These details are useful examples of the types of business rules,
operational dependencies, model metrics, and historical context that a
knowledge graph could connect. They should not be mixed into the
risk-adjusted 30-day readmission model unless the model owner confirms
that they belong to the same workflow.

## 3.3 Monitoring context

The team's broader model-monitoring work has included:

-   Vertex AI and BigQuery metrics.
-   Readmission-related KPIs such as identified and engaged rates.
-   Monthly trend views and average length-of-stay summaries.
-   Potential drift metrics such as KS, PSI, and Jensen-Shannon
    divergence.
-   Consideration of categorical/one-hot feature semantics, such as an
    `is_medicare` feature.
-   A need for clearer, standardized data-quality practices.

These are useful candidate knowledge entities for a monitoring-focused
MeshOS pilot.

------------------------------------------------------------------------

# 4. Proposed pilot: MeshOS knowledge base for the readmission model

## 4.1 Pilot objective

Evaluate whether MeshOS can represent and retrieve connected knowledge
about one readmission model/workflow, and whether Claude can use that
knowledge to answer data-science questions more accurately and
efficiently than simple document search.

## 4.2 Proposed scope

Start small. Use approximately 6--10 curated memory files and a clearly
defined set of graph relationships. Do not begin by ingesting every
project artifact.

Suggested initial memory files:

  -----------------------------------------------------------------------
  Memory file                         Contents
  ----------------------------------- -----------------------------------
  `readmission_model_overview.md`     Model purpose, prediction target,
                                      population, model type,
                                      training/evaluation periods,
                                      intended use, owner

  `cohort_and_target_definition.md`   Index event, 30-day readmission
                                      definition, inclusion/exclusion
                                      criteria, observation window,
                                      outcome attribution

  `feature_catalog.md`                Feature names, business
                                      definitions, transformations,
                                      lookback windows, availability
                                      timing, feature rationale

  `data_sources_and_lineage.md`       Source systems/tables, refresh
                                      cadence, join keys, lineage, known
                                      limitations

  `business_rules_and_workflow.md`    Eligibility, operational
                                      thresholds, suppression rules,
                                      outreach state, acute/SNF
                                      distinctions where applicable

  `training_and_validation.md`        Training cohorts, time splits,
                                      validation approach, metrics,
                                      calibration, known limitations

  `model_monitoring.md`               Production metrics, performance
                                      thresholds, drift checks,
                                      data-quality checks, monitoring
                                      cadence

  `past_investigations.md`            Prior incidents, observed symptoms,
                                      investigation steps, root causes,
                                      fixes, unresolved questions

  `decisions_and_assumptions.md`      Technical decisions, alternatives
                                      considered, rationale, decision
                                      date, owner, superseded decisions

  `glossary.md`                       Acronyms and terms such as RAP,
                                      CEC, SHJ, LOS, index date,
                                      expected/observed readmission
  -----------------------------------------------------------------------

Use synthetic examples if real documentation is unavailable or cannot be
shared. Each memory should include metadata such as title, project,
version/date, owner or source, status (draft/validated/superseded), and
references to authoritative sources.

## 4.3 Candidate graph entities and relationships

Potential entities:

-   Project
-   Model
-   Model version
-   Prediction target
-   Cohort
-   Feature
-   Feature transformation
-   Source table / dataset
-   Business rule
-   Monitoring metric
-   Experiment
-   Investigation / incident
-   Decision
-   Document
-   Owner / team (only where permitted by internal policy)

Potential relationships:

-   Project **contains** Model
-   Model **has version** Model version
-   Model **predicts** Prediction target
-   Model **uses** Feature
-   Feature **derived from** Source table
-   Feature **transformed by** Feature transformation
-   Feature **subject to** Business rule
-   Model **evaluated by** Monitoring metric
-   Monitoring metric **reported in** Document
-   Investigation **concerns** Model version
-   Investigation **observed** Monitoring metric
-   Investigation **examined** Feature or Source table
-   Decision **changed** Feature, Business rule, or Model
-   Decision **documented in** Document
-   Document **supersedes** Document

Important: confirm whether MeshOS supports explicit entity/relationship
modeling, automatic relationship extraction, manual linking, graph
traversal, and versioning. Do not assume these capabilities.

------------------------------------------------------------------------

# 5. Claude + MeshOS demonstration

## 5.1 Intended architecture

The conceptual flow to validate is:

1.  A data scientist asks Claude a natural-language question.
2.  Claude invokes an approved MeshOS integration, potentially an MCP
    server or API.
3.  MeshOS searches its memory/document store.
4.  Where supported, MeshOS traverses graph relationships to discover
    connected entities and documents.
5.  MeshOS returns relevant content, relationship context, and source
    references.
6.  Claude synthesizes the results and cites the underlying memory
    files.
7.  The user can inspect the source material and verify the answer.

Conceptual flow:

``` text
Data scientist
      |
      v
Claude
      |
      | tool call through approved integration
      v
MeshOS retrieval interface
      |
      +----------------------+
      |                      |
      v                      v
Memory/document search   Graph relationship traversal
      |                      |
      +-----------+----------+
                  |
                  v
     Relevant documents and relationships
                  |
                  v
          Claude synthesis
                  |
                  v
     Answer + evidence + source references
```

This is a target demonstration architecture, not a verified description
of the CVS implementation. Confirm the actual integration and retrieval
behavior with the Enterprise AI team.

## 5.2 Critical distinction to demonstrate

**Document search** finds content that matches a query.

**Graph-based retrieval** can potentially start from a known entity and
follow relationships to find additional relevant context that was not
explicitly named in the original question.

For example:

``` text
Readmission Model
  |
  +-- uses --> Feature
                  |
                  +-- derived from --> Source Dataset
                  |
                  +-- governed by --> Business Rule
  |
  +-- evaluated by --> Monitoring Metric
                          |
                          +-- investigated in --> Past Investigation
```

The demo should show actual tool calls, graph traversal or relationship
lookup, and the retrieved evidence. A response generated from a folder
of Markdown files alone is not sufficient to establish that graph
connections were used.

------------------------------------------------------------------------

# 6. Recommended live demo scenarios and prompts

Use a synthetic knowledge base so that expected results can be prepared
and checked in advance.

## Demo 1: Basic document retrieval

**Prompt for Claude:**

> I'm working on the readmission prediction model. Find the
> documentation describing the model architecture, prediction target,
> features used, data sources, and business rules. Summarize the
> information and provide references to the source documents.
> Distinguish validated facts from assumptions or outdated information.

**What to observe:**

-   Which MeshOS search tool does Claude invoke?
-   Which memory files are returned?
-   Does Claude retrieve the full relevant content or only snippets?
-   Does the answer cite source files?
-   Does it identify missing or conflicting information?

This establishes basic memory/document retrieval.

## Demo 2: Graph-based contextual investigation --- primary demo

**Prompt for Claude:**

> Our readmission model is showing a decline in prediction performance.
> Investigate what could be contributing to this issue. Start with the
> model's features, trace them back to their source datasets, check
> whether any relevant business rules or data refresh dependencies
> exist, and look for similar issues investigated previously. Explain
> the relationships between the findings and cite the supporting
> documentation. Do not invent a root cause; distinguish confirmed
> evidence from hypotheses and identify what additional checks are
> needed.

**Desired retrieval journey:**

1.  Search for the readmission model.
2.  Identify the model's feature dependencies.
3.  Follow feature-to-source relationships.
4.  Retrieve source refresh schedules and data-quality notes.
5.  Follow relevant feature/business-rule relationships.
6.  Find monitoring definitions and model evaluation context.
7.  Find historical investigations related to the model, features, or
    data sources.
8.  Return a structured investigation with evidence and references.

**Expected output structure:**

-   Summary of the reported performance issue.
-   Relevant model version, target, cohort, and evaluation period.
-   Potentially affected features.
-   Related source datasets and refresh dependencies.
-   Relevant business rules and transformations.
-   Similar historical investigations and their outcomes.
-   Confirmed findings versus hypotheses.
-   Recommended validation checks.
-   Source references for every material claim.

The answer must not claim that a data refresh, business rule, or feature
caused the performance decline unless the retrieved evidence supports
that conclusion.

## Demo 3: Cross-project knowledge reuse

**Prompt for Claude:**

> I'm starting a new model development project. Based on our existing
> data science projects, identify reusable feature engineering
> approaches, data sources, model monitoring practices, and lessons
> learned. Highlight which existing components could be reused and which
> assumptions need to be validated for the new project. Cite the source
> projects and documents.

**What to observe:**

-   Can MeshOS search across more than one project?
-   Can graph connections identify shared data sources, features, or
    monitoring practices?
-   Can Claude distinguish reusable patterns from project-specific
    assumptions?
-   Can it show where each recommendation originated?

This demonstrates the potential for organizational knowledge reuse.

## Optional Demo 4: Explain a business metric

**Prompt for Claude:**

> Explain how the identified-to-engaged rate is defined for the
> readmission avoidance workflow. Find the source definition, relevant
> business rules, data elements, exclusions, and any known changes to
> the definition. Identify which dashboards or reports use this metric
> and cite the source documentation.

This is useful for demonstrating analytics and business-definition
retrieval, provided the metric and its authoritative definitions are
included in the sample knowledge base.

------------------------------------------------------------------------

# 7. What the live demonstration must show

Ask the Enterprise AI team to expose the retrieval process, not just the
final Claude response.

Capture or show:

1.  The original user question.
2.  The MeshOS tool(s) Claude invokes.
3.  The search query or entity used as the starting point.
4.  The initial memory files or entities retrieved.
5.  The graph relationships followed.
6.  Additional entities/documents discovered through those
    relationships.
7.  The content returned to Claude.
8.  The final answer and its source references.

A useful live-demo comparison is:

  ---------------------------------------------------------------------------------------
  Test                    Document search only    Search plus graph traversal
  ----------------------- ----------------------- ---------------------------------------
  Find model overview     Expected                Expected

  Find feature            If indexed/retrieved    Via model-to-feature relationship
  definitions                                     

  Find feature source     Only if search          Via feature-to-source relationship
  tables                  retrieves them          

  Find relevant business  Only if search          Via feature/model-to-rule relationship
  rules                   retrieves them          

  Find related historical Only if search          Via
  investigation           retrieves it            model/metric/feature-to-investigation
                                                  relationships

  Explain why the         Requires explicit       Can use retrieved graph relationships
  documents are related   evidence in retrieved   
                          text                    
  ---------------------------------------------------------------------------------------

This is a conceptual comparison. Actual behavior must be measured using
the CVS MeshOS implementation.

------------------------------------------------------------------------

# 8. Questions for the CVS Enterprise AI team

These questions should be answered before or during the pilot.

## 8.1 Integration with Claude

-   Does MeshOS expose an MCP server, API, or another integration for
    Claude?
-   How is Claude authenticated and authorized?
-   What tools are exposed to Claude?
-   Is there a separate tool for memory search, document retrieval,
    graph traversal, and relationship lookup?
-   Can Claude retrieve connected nodes and their relationship types?
-   Can we inspect the tool calls and returned results?
-   Can Claude access only the projects and documents the user is
    authorized to see?

## 8.2 Memory and ingestion

-   What exactly is a memory in MeshOS?
-   Are memories Markdown files, structured records, graph entities, or
    a combination?
-   Can existing Markdown, PDF, DOCX, notebooks, code, and other
    documentation be ingested?
-   Can documents be added manually and updated?
-   Is knowledge extracted automatically from uploaded content?
-   How are duplicate, conflicting, and outdated memories handled?
-   Is there metadata for source, owner, date, version, and validation
    status?
-   Can we link a memory to an authoritative source such as a GitHub
    file or Confluence page?

## 8.3 Graph capabilities

-   What graph database or graph technology is used?
-   What are the node and edge/entity relationship concepts?
-   Are relationships created manually, inferred automatically, or both?
-   Can we define our own entity and relationship types?
-   Can we view and explore the graph?
-   Can we query paths between a model, feature, source dataset, and
    investigation?
-   Can we limit traversal depth or scope?
-   How are changes to entities and relationships versioned?

## 8.4 Search and retrieval

-   Does MeshOS support keyword, semantic/vector, and graph-based
    retrieval?
-   Can it combine semantic search with graph traversal?
-   Can it retrieve complete documents or selected chunks?
-   Can it return source references, file names, and relevant excerpts?
-   How does it rank results?
-   Can it identify conflicting or superseded information?
-   How does it handle access controls during retrieval?

## 8.5 Enterprise governance

-   What data classifications are permitted?
-   Can PHI or other sensitive data be stored? Under what controls and
    approvals?
-   Are permissions enforced at document, memory, entity, and
    relationship levels?
-   Are retrieval and update activities audited?
-   Where is the data stored and processed?
-   What are the retention and deletion policies?
-   Which LLMs and model endpoints are approved?
-   What are the operational costs, limits, and support model?

------------------------------------------------------------------------

# 9. Proposed evaluation plan

## Phase 1: Discover the platform

**Goal:** Understand what MeshOS actually supports.

Tasks:

-   Obtain official CVS Enterprise AI documentation and architecture.
-   Request access to a non-production or approved sandbox.
-   Identify the Claude integration mechanism.
-   List available retrieval tools and their schemas.
-   Confirm supported file formats and ingestion process.
-   Confirm graph entity, relationship, query, and visualization
    capabilities.
-   Confirm access controls and data classification requirements.

**Deliverable:** A short capability matrix distinguishing confirmed
capabilities, limitations, and unanswered questions.

## Phase 2: Build a small synthetic knowledge base

**Goal:** Create a testable readmission-model knowledge graph.

Tasks:

-   Create 6--10 synthetic Markdown memory files.
-   Include model, cohort, target, features, source tables, business
    rules, monitoring, decisions, and historical investigation examples.
-   Add clear metadata and source references.
-   Define a small set of explicit graph entities and relationships.
-   Load the files using the supported MeshOS workflow.
-   Verify that the graph contains the intended relationships.

**Deliverable:** A small, documented readmission-model knowledge base
with a known expected graph structure.

## Phase 3: Connect Claude and run the scenarios

**Goal:** Verify retrieval and graph-assisted question answering.

Tasks:

-   Configure Claude using the approved MeshOS integration.
-   Inspect the tools available to Claude.
-   Run Demo 1 (basic document retrieval).
-   Run Demo 2 (model performance investigation).
-   Run Demo 3 (cross-project reuse).
-   Capture tool calls, retrieved documents, graph paths, and final
    answers.
-   Verify the answer against the source memory files.

**Deliverable:** A reproducible demonstration showing exactly how Claude
used MeshOS.

## Phase 4: Evaluate quality and usefulness

**Goal:** Decide whether the tool provides measurable value.

Evaluate:

  -----------------------------------------------------------------------
  Dimension                           Evaluation question
  ----------------------------------- -----------------------------------
  Retrieval relevance                 Did it find the right memories and
                                      documents?

  Graph traversal                     Did it discover useful connected
                                      information not found by the
                                      initial search alone?

  Answer accuracy                     Were claims supported by source
                                      documents?

  Traceability                        Could users verify the answer from
                                      source references?

  Completeness                        Did it find relevant data, model,
                                      rule, and investigation context?

  Freshness                           Did it distinguish current from
                                      superseded knowledge?

  Permissions                         Did retrieval respect user access
                                      controls?

  Usability                           Could a data scientist ask
                                      questions without knowing the exact
                                      file names?

  Maintenance                         How difficult is it to keep
                                      memories and graph relationships
                                      current?

  Performance                         Were retrieval latency and answer
                                      time acceptable?
  -----------------------------------------------------------------------

**Deliverable:** A pilot assessment with examples of successful
retrieval, failure cases, limitations, and a recommendation on whether
to expand.

------------------------------------------------------------------------

# 10. Suggested test cases and scoring rubric

Create a small benchmark set of 10--15 questions with known expected
evidence.

Example test questions:

1.  What is the readmission model's prediction target and index-date
    definition?
2.  Which features are used by the model?
3.  Which source datasets supply the prior inpatient utilization
    features?
4.  What is the lookback window for those features?
5.  Which transformations and business rules affect a particular
    feature?
6.  What monitoring metrics are used to evaluate model performance?
7.  Which historical investigation involved the same source dataset?
8.  What was the documented root cause and resolution of that
    investigation?
9.  Which model assumptions changed between two model versions?
10. Which components could be reused in another model project?

For each question, record:

-   Expected source documents.
-   Expected graph entities and relationships.
-   Whether a direct document search should be sufficient.
-   Which additional graph paths should be explored.
-   Whether the final answer is factually correct.
-   Whether the answer cites the correct evidence.
-   Whether the answer invents unsupported details.

A simple scoring approach:

  -----------------------------------------------------------------------
  Score                               Meaning
  ----------------------------------- -----------------------------------
  0                                   Failed to retrieve relevant
                                      information

  1                                   Retrieved partially relevant
                                      information

  2                                   Retrieved the correct source
                                      information

  3                                   Retrieved correct information and
                                      relevant graph connections

  4                                   Produced a correct, complete,
                                      traceable answer with appropriate
                                      caveats
  -----------------------------------------------------------------------

Compare document-only retrieval with graph-assisted retrieval on the
same questions. This is the most direct way to test whether graph
relationships add value.

------------------------------------------------------------------------

# 11. Risks and limitations to watch

1.  **Graph value may be overstated.** A graph visualization alone does
    not prove that Claude is using graph relationships to retrieve
    information.
2.  **Poor memory quality leads to poor answers.** Incorrect,
    incomplete, or outdated memory files can produce misleading
    responses.
3.  **Relationship quality matters.** Incorrect or overly broad edges
    can lead retrieval in the wrong direction.
4.  **Conflicting definitions need governance.** Model targets, cohorts,
    feature definitions, and metric definitions can change over time.
5.  **Source traceability is essential.** Claude should cite the exact
    source document and, where possible, the relevant section or
    excerpt.
6.  **Permissions must be preserved.** The knowledge layer must not
    expose content that the requesting user cannot access.
7.  **Sensitive data must be controlled.** Start with synthetic data and
    obtain approval before using internal or PHI-containing content.
8.  **MeshOS is not automatically a system of record.** Confirm whether
    it references authoritative documents or stores copies that must be
    maintained.
9.  **Knowledge freshness requires an operating model.** Decide who
    updates memories, how changes are detected, and how old versions are
    marked.
10. **LLM synthesis is not validation.** Data scientists must verify
    important findings against source data, code, and approved business
    definitions.

------------------------------------------------------------------------

# 12. Suggested opening and closing for the presentation

## Opening

> Today, we're going to get our first introduction to MeshOS, a platform
> developed by our Enterprise AI team.
>
> As data scientists, we generate a lot of knowledge throughout our
> projects---from understanding data and developing models to running
> experiments, troubleshooting production issues, and making business
> decisions.
>
> However, much of that knowledge is distributed across different tools,
> documents, notebooks, and individual team members.
>
> The idea behind MeshOS is to explore whether we can bring this
> knowledge together, organize it through interconnected memories and
> relationships, and make it easier to retrieve and reuse.
>
> You can think of Obsidian as a conceptual analogy for interconnected
> knowledge, but today we're interested in understanding MeshOS's
> enterprise capabilities and how it could support AI-assisted
> workflows.

## Closing

> The interesting opportunity is moving beyond simply documenting our
> work to building reusable knowledge across projects.
>
> If we can retain the context behind our datasets, features, models,
> experiments, and technical decisions, we could potentially reduce
> repeated investigations, improve collaboration, and give our AI
> assistants much better context when helping us with data science
> tasks.
>
> Since this is our first exposure to MeshOS, the next step is to
> identify one or two practical use cases, explore the capabilities, and
> evaluate how well it fits into our existing workflows.

------------------------------------------------------------------------

# 13. Immediate next steps for the follow-on agent

Work through these in order:

-   [ ] **Find the official MeshOS documentation** from the CVS
    Enterprise AI team. Do not rely on public products with the same
    name.
-   [ ] **Confirm the actual Claude integration:** MCP, API, custom
    connector, or another mechanism.
-   [ ] **Discover the available tools and schemas:** especially memory
    search, document retrieval, graph query/traversal, and
    source-reference retrieval.
-   [ ] **Confirm whether graph traversal is genuinely available to
    Claude** and how to inspect its use.
-   [ ] **Request an approved sandbox** and verify data-handling
    restrictions.
-   [ ] **Create the synthetic readmission knowledge files** listed in
    Section 4.
-   [ ] **Define and load the graph relationships** using the actual
    MeshOS mechanism.
-   [ ] **Connect Claude** using the approved integration.
-   [ ] **Run the three core demo prompts** in Section 6.
-   [ ] **Capture the actual tool calls, graph paths, retrieved
    memories, and source citations.**
-   [ ] **Compare document-only search against graph-assisted
    retrieval** using the same benchmark questions.
-   [ ] **Document gaps, failure cases, security considerations, and
    maintenance requirements.**
-   [ ] **Prepare a short recommendation:** proceed with a larger pilot,
    refine the use case, or do not proceed yet.

## First question to resolve

The most important unknown is:

**How has CVS Enterprise AI exposed MeshOS to Claude, and does that
integration let Claude query graph relationships directly---not just
search memory files?**

Resolve this before spending time building the demo. It determines
whether the proposed graph-based demonstration is possible with the
current integration or whether additional setup is required.

------------------------------------------------------------------------

# 14. Definition of success

The pilot is successful if a data scientist can ask a natural-language
question about the readmission model and Claude can:

1.  Find the relevant model knowledge.
2.  Follow meaningful relationships to features, datasets, rules,
    monitoring metrics, and prior investigations.
3.  Retrieve the right supporting documents.
4.  Produce an accurate answer that distinguishes facts from hypotheses.
5.  Cite the source material so the data scientist can verify it.
6.  Respect access controls and avoid exposing restricted data.
7.  Demonstrate a meaningful improvement over ordinary document search
    for questions that require connected context.

**The final decision should be based on demonstrated retrieval quality,
traceability, governance, maintainability, and usefulness---not on the
graph visualization alone.**