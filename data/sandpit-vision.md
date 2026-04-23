# Quantexa Analytical Vision

HTML presentation source document for the proposed Analytical Decision Intelligence layer.

---

## Metadata

- **Title:** AI and Quantexa - Vision Slides
- **Subtitle:** Enablement Sessions
- **Date:** April 2026
- **Version:** 1.0

---

## Contents

1. [Executive Summary](#executive-summary)
2. [What and Why](#what-and-why)
3. [High Level Architecture](#high-level-architecture)
4. [Functionality Drill Down](#functionality-drill-down)
5. [Example Use Cases](#example-use-cases)

---

## Executive Summary

### Vision Statement

> Agile development of an additional strategic decision intelligence layer within platform, allowing all decision logic to be efficiently developed, evaluated and maintained, by human or agent, validating and optimizing decision strategies against historical data, to improve overall outcomes.

### Key Terms Explained

| Term | Meaning |
|------|---------|
| **Agile development** | Rapid time to value on initial capabilities with early customer feedback |
| **Additional** | Not a rework of existing capability |
| **Strategic** | Enabling offline build and review of decision logic, not operational running |
| **All decision logic** | Ultimately addressing every configuration within platform, from ingestion to scoring |
| **Efficiently** | Targeting TCO to ensure adoption; current custom decision evaluation is cost prohibitive |
| **Human or agent** | Single architecture supports both data scientists and future agentic approaches |
| **Validating and optimizing** | Both proving logic works as intended and enabling advanced improvement methods |
| **Historical data** | Capabilities for lookback and what-if analysis; simulated data would be an extension |

---

## What and Why

### AI at Quantexa: Two Pillars

#### 1. Improve Customers' AI
Customers use Quantexa to build an accessible and trusted data foundation for AI solutions:
> "Get your data ready for AI"

#### 2. AI in Our Platform
Quantexa Platform capabilities use AI to improve efficiency and performance:
> "Be powered by AI"

This initiative reduces barriers to entry for AI powered by Quantexa while also increasing ability to leverage AI in the platform. Both are key strategic capabilities in GTM materials.

### Quantexa North Star

> To empower organizations to drive confident decision-making with trusted, context-driven data and AI.

This requires efficiently creating, deploying, and maintaining automated decision-making, including enterprise AI/ML.

### Problem Statement

Current platform limitations:
- Painful for clients to tune and maintain solutions
- Low adoption of Quantexa as a foundation for in-house AI/ML solutions
- Frustration from Data Science users
- Very slow deployment speeds for custom DS functionality, particularly Scoring

### Solution Approach

**Introduce Data Science user personas and extend functionality/interfaces to support the entire analytical lifecycle.**

| Principle | Description |
|-----------|-------------|
| **Evolution not revolution** | Doubling down on using industry standard tools against existing platform, not rearchitecting |
| **Agile** | Rapid value through phased build, designed for early deployment and feedback |
| **Adopt not build** | Select commodity components, focusing R&D on Quantexa USPs (context, solution-specific IP) |
| **Opinionated but open** | Select specific technologies (Open Source + Proprietary) but leverage open architecture |
| **AI Powered** | Leverage new technology to solve previously complex architectural and deployment problems |
| **Future focused** | Prepare for future AI and analytical approaches; bet on interfaces with best survival chance |

### Key Benefits

- Provides strategic platform to optimize decision logic deployed within Quantexa
- Focus on efficient, agile development of tested decision logic
- Reduces TCO
- Targets Data Scientists as advocates not detractors
- Futureproofs platform for AI Driven Development (AIDD) of decision flows (e.g., context graph-based approaches)
- Enables platform to meet non-functional requirements: Security, efficient storage, timely iteration
- Increases analytics use for improved solution accuracy
- Improves competitive position against ML-first platforms (e.g., Google AML)
- Reduces barriers for customer-developed AI solutions powered by Quantexa
- Provides analytical Graph environment to counter GraphDBs
- Foundation layer for point solutions: AML Optimization, Credit Risk, Shell Risk Detection

---

## High Level Architecture

### Architecture Overview

The architecture introduces an **additional layer** to the existing operational DI platform, not a rework of existing functionality.

```
┌─────────────────────────────────────────────────────────────────────┐
│                    Q Assist & Agent Gateway                         │
├─────────────────────────────────────────────────────────────────────┤
│                                                                     │
│  ┌─────────────────────────────────────────────────────────────┐   │
│  │              POINT ANALYTICAL SOLUTIONS                      │   │
│  │   "Lower barrier to entry for tried and tested approaches"  │   │
│  │   Users: Citizen data scientists, BAs                        │   │
│  └─────────────────────────────────────────────────────────────┘   │
│                              │ CALL                                 │
│  ┌─────────────────────────────────────────────────────────────┐   │
│  │            SANDPIT / ANALYTICAL DATA LAYER                   │   │
│  │   "Actualizing context for population level analysis"        │   │
│  │                                                               │   │
│  │   ┌─────────────────┐  ┌─────────────────────────────────┐   │   │
│  │   │ Contextual      │  │ Capabilities:                    │   │   │
│  │   │ Fabric          │  │ • Ad hoc analysis                │   │   │
│  │   │ ─────────────── │  │ • What-if analysis and testing   │   │   │
│  │   │ • Transactions  │  │ • Feature / score building       │   │   │
│  │   │ • Records       │  │ • Graph tools                    │   │   │
│  │   │ • Documents     │  │ • Model build                    │   │   │
│  │   │ • Entities      │  │ • Monitoring AI components       │   │   │
│  │   │ • Ego-graphs    │  └─────────────────────────────────┘   │   │
│  │   │ • Knowledge     │                                        │   │
│  │   │   graphs        │  Users: Data Scientists                │   │
│  │   │ • Scores        │  Security: IT managed                  │   │
│  │   │ • Scorecards    │                                        │   │
│  │   └─────────────────┘                                        │   │
│  └─────────────────────────────────────────────────────────────┘   │
│         │ POPULATE              │ CALL/SIMULATE                    │
│         ▼                       ▼                                   │
│  ┌─────────────────────────────────────────────────────────────┐   │
│  │           DECISION INTELLIGENCE OPERATIONAL PLATFORM         │   │
│  │                "Operational decision making"                  │   │
│  │   ┌──────────────────────────────────────────────────────┐   │   │
│  │   │ Data Ingestion → Entity Resolution → Graph Generation │   │   │
│  │   │ → Contextual Analytics → Data Exploration             │   │   │
│  │   └──────────────────────────────────────────────────────┘   │   │
│  │   Users: Business users                                       │   │
│  └─────────────────────────────────────────────────────────────┘   │
│                              │                                      │
│  ┌─────────────────────────────────────────────────────────────┐   │
│  │                   DEPLOYMENT PROCESS                         │   │
│  │          "Production grade decision logic"                   │   │
│  │   • Python scoring logic within Assess                       │   │
│  │   • Config: Fusion, resolver, scoring                        │   │
│  │   • Target any batch, user defined function                  │   │
│  │   • Real time through AIDD                                   │   │
│  └─────────────────────────────────────────────────────────────┘   │
│                                                                     │
│  Open interfaces to Native tools & interfaces                       │
└─────────────────────────────────────────────────────────────────────┘
```

### Architecture Layers

#### 1. Decision Intelligence Operational Platform
- Existing business users retain existing interaction with the platform
- Core pipeline: Data Ingestion → Entity Resolution → Graph Generation → Contextual Analytics → Data Exploration & Visualization

#### 2. Sandpit / Analytical Data Layer
- Central to the solution - a new data layer
- Enables strategic evaluation of different decision approaches and configurations
- Reduces TCO and complexity compared to custom development
- **Contextual Fabric** provides temporal views of: Transactions, Records, Documents, Entities, Ego-graphs, Knowledge graphs, Scores, Scorecards

#### 3. Deployment Process
- Enables efficient deployment of decision logic from development to production
- Supports Python scoring logic within Assess
- Configuration management for Fusion, resolver, scoring
- Real-time capabilities through AIDD

#### 4. Point Analytical Solutions
- Lower barrier to entry for proven approaches
- Small packaged applications for repeat problems
- Uses same sandpit interfaces with reduced flexibility
- Examples: Reporting, ER tuning, Optimization, OOTB model monitoring
- Future-proofed for AI agents

---

## Functionality Drill Down

### Sandpit / Analytical Data Layer (Now)

**What:**
- Stored data objects interfaced by Python libraries
- Historical view of context over multiple resolver runs
- Data simplification: Optimized for development not operations (denormalization etc.)
- Basic security options via partner third-party components (e.g., Databricks) with ability to censor PII
- Graph tools for Data Scientists based on Knowledge Graph
- Efficient storage of multiple snapshots with better-than-linear scaling (using deltas, smart sampling)
- Ability to store and share new DS artifacts for efficient development (Feature store - next/later)
- Model monitoring (monitor sandpit rather than live platform)
- Ability to add ad-hoc files: reference data, labels
- Sampling strategies for efficient development

**Why:**
- Enables full range of analytics from end-to-end what-if analysis to ML without extensive engineering
- Meets customer demand for lookback and security
- Faster analytical cycles of production detection logic

*Note: This layer is being prototyped on Citi POC and feedback will be incorporated.*

### Populate (Next)

**What:**
- Research network censorship approaches to efficiently populate multiple snapshots

**Why:**
- Enables timely and cost-efficient population of sandpit functionality
- Current approach took 116 days at Citi to run 12 monthly snapshots

### Call / Simulate

**What:**
- Allow calling platform components for what-if analysis (Now)
- Replicate scoring as of any point in time (Now)
- Simulation for rapid iteration of config for slow components, potentially with heuristics for speed at cost of accuracy (Next/Later)
- Examples: ERO, Continuous scores (Now)

**Why:**
- Enables population-level analysis of configuration
- Faster evaluation enables iterative tuning and stronger solutions

### Deployment Process

**Vision:** Efficient deployment automates engineering to allow rapid development with DS skillsets.

**What:**
- Deploy without recoding using native DS functionality (e.g., Assess/Python) - Now
- Ensure deployed artifacts are fit for purpose (incorporate processes for tested updates) 
- Enable deployment from sandpit to operational data model without IT skills (Next)
- All Quantexa public functions should accept AI components (Later): ETL parsing, Entity Quality, Graph (ego and KG), Scores, Scorecards
- Evaluate AIDD for dynamic/streaming code if required (Later)

**Why:**
- Enables intuitive data model and native DS tools for faster development cycles
- Automates engineering to reduce TCO while ensuring production quality
- Reduces complexity of Quantexa scoring code

### Point Analytical Solutions (Later)

**Vision:** Rapid deployment of proven analytical approaches available to wider user base with lower barriers.

**Characteristics:**
- Analytical applications CALL the Sandpit functionality rather than impacting operational platform
- Strong dependency on high stability sandpit functionality to avoid costly upgrades
- PUBLISH process to convert established data science methods to integrated UI functionality
- Reduces complexity of R&D owned solutions
- Future option for marketplace with partner solutions or customer automation of DS workflows

---

## Example Use Cases

### Use Case 1: Customer-Led AML Solution

**Scenario:** Customer Data Science team takes ownership of tuning and maintaining AML detection.

**Flow:**
1. Quantexa delivery deploys standard blueprint solution to DI Operational Platform
2. POPULATE sandpit with full context and scores; enable customer DS team on technology
3. Customer runs tuning on existing scores (and entities) on SANDPIT against 12 months of historical data
4. Release tuned MVP
5. Customer creates new custom supervised/unsupervised models: scores, risk typology predictions, segments - without extensive Quantexa-specific skills
6. Customer regularly monitors solution on sandpit with ability to retune within SANDPIT if required

### Use Case 2: Shell Company Model

**Release 1: Quantexa Delivery trains client-specific Shell model**
1. Customer adds new labels to SANDPIT
2. Quantexa DS creates feature set in SANDPIT feature store, combining existing scores with new requirements
3. Train and test ML model in SANDPIT using full data science toolkit (Scikit-learn, etc.)
4. Use DEPLOYMENT PROCESS on final scoring model, publishing entire scoring pipeline to Assess as new score

**Release 2: Quantexa R&D publishes as Point Analytical Solution**
1. Quantexa R&D automates and PUBLISHES the Release 1 model architecture as a point solution
2. Customer loads new labelled data into SANDPIT
3. Customer selects model scope to train new/updated models using same features and algorithm
4. New models require low skillset following established approach

### Use Case 3: AML Optimization

**Release 1: Quantexa Delivery trials multiple approaches**
1. Create prototype scores (especially mitigating scores) and segmentation approaches in Python
2. Compare with high-volume cases including outcomes over multiple months
3. Create optimal alerting config with additional scores/segments as required
4. Iterate until exit criteria achieved
5. Push configuration and new scores to production using DEPLOYMENT PROCESS

**Release 2: Quantexa R&D publishes optimization approach**
1. PUBLISH additional scores required for optimization
2. Create basic UI to allow optimization to run
3. Customer loads cases with outcomes and scoring model
4. Use application to obtain optimal configuration within risk tolerances
5. Deploy config to operational platform

---

## Platform Context

### Quantexa Platform Capabilities

| Domain | Description |
|--------|-------------|
| Data Management | Foundation layer |
| Customer Intelligence | Customer-centric insights |
| Financial Crime | AML, fraud detection |
| Risk | Risk assessment and management |
| Fraud & Security | Fraud prevention |
| Know Your Customer | KYC/CDD processes |

**Deployment:** Modular, cloud, on-premise or hybrid

---

## Appendix

### User Personas

| Persona | Layer | Access |
|---------|-------|--------|
| Business Users | Operational Platform | Existing UI/workflows |
| Data Scientists | Sandpit/Analytical | Full tooling, Python |
| Citizen Data Scientists/BAs | Point Solutions | Simplified interfaces |
| IT | Deployment/Security | Configuration, security |

### Technology Decisions

| Area | Approach |
|------|----------|
| Data Storage | Efficient multi-snapshot with deltas |
| Interfaces | Open, industry standard |
| Security | Partner components (e.g., Databricks), PII censorship |
| AI/ML | Native Python, Scikit-learn, feature stores |
| Deployment | Python within Assess, AIDD for real-time |
