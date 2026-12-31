# Business Operations & Growth Portfolio

**Hemant | Growth marketing • Revenue operations • Insurance & customer lifecycle**

This portfolio explores practical business workflows through interactive, AI-assisted learning prototypes and an anonymized real-world case study. The examples demonstrate business problem framing, metric design, data quality, human-reviewed automation and validation. No employer names, customer records, production source code or credentials are included.

## Featured business impact

[![Vehicle dealership digital transformation: six years of records and a reported ₹27,000 additional insurance commission in one month](dealership-renewal-case-study.png)](dealership-renewal-case-study.md)

**[Vehicle dealership digital transformation →](dealership-renewal-case-study.md)**

An independent vehicle dealer: website, Google Business Profile, Google Ads, historical customer-data consolidation, and insurance renewal follow-up via WhatsApp, SMS and company calls. Approximately ₹27,000 additional insurance sales commission in one month was reported by the project owner. It is a reported, unaudited outcome, not a guaranteed recurring figure or causal estimate. The diagram is illustrative.

## Interactive marketing portfolio

These four standalone dashboards use **entirely fictional data**. Download the linked HTML file using GitHub's Download raw file control and open it in a modern browser. No installation, account, cloud service, live API, CRM or email integration is required.

| Project | Business question | What to explore |
| --- | --- | --- |
| [LeadLens · Lead intelligence & campaign performance](marketing-intelligence.html) | Which campaign and lead segments need attention? | Lead scoring, deduplicated funnels, CPL, CAC, ROAS, opt-out suppression, score explanations and review queue |
| [Campaign ROI & attribution lab](marketing-attribution-lab.html) | How does attribution model choice change channel credit? | First-touch, last-touch and linear attribution; transparent revenue allocation, ROAS, modeled CAC and adjustable hypothetical LTV:CAC scenario |
| [B2B outbound campaign automation](b2b-outbound-automation.html) | How can teams prioritize follow-up without spamming contacts? | Account segmentation, synthetic outreach cadence, suppression rules, human review and draft-only actions |
| [Retention & renewal analytics](retention-renewal-analytics.html) | Which renewal cohorts need attention and why? | Renewal rates, cohort segmentation, projected opportunities and a follow-up queue; no real policies or payment actions |

### Verification

Run the dependency-free engine regression suite with Node.js from the repository root:

```sh
node test_marketing_demos.js
```

The test runner executes each demo's embedded synthetic-data engine tests and compiles its UI JavaScript. It does not prove browser layout, production security, live integration, or actual business outcomes. Review the interactive dashboards in a browser before relying on any presentation.

## Python business operations toolkit

Four independent Python prototypes with synthetic examples, designed around common insurance, B2B sales and distribution requirements.

| Module | What it demonstrates |
| --- | --- |
| Marketing planner | Draft-only outreach cadence and an editable AI prompt for copywriting; no email sending or AI API dependency |
| Insurance KPIs | Aggregate premium, target attainment, policy renewal rate and sales conversion |
| CRM follow-up | Prioritize overdue leads by stage and age, excluding closed and opted-out contacts |
| Distributor orders | Reserve inventory, reject insufficient stock, validate order status changes and restore stock on cancellation |

## Quick start

Requires Python 3.10+; no third-party packages. From the repository root:

```sh
python run.py marketing --input example-marketing.json
python run.py insurance --input example-insurance.json
python run.py crm --input example-crm.json --today 2026-12-30
python run.py distributor --input example-distributor.json
python -m unittest -v
```

## Design choices

- Marketing generates reviewable drafts; no contacts are collected and nothing is sent. Integrating an AI provider is optional future work.
- Insurance ratios use summed numerators and denominators, with null when a base is zero. Policy renewal rate is a simplified count-based indicator, not a regulatory persistency calculation.
- CRM ranking is stage weight plus overdue days capped at 30; follow-ups in the future are excluded.
- Distributor is an in-memory single-user model, not a payment processor. Inventory changes are local to one run.

## Scope and roadmap

These are runnable educational prototypes, not production systems. Future development could include CSV imports, accessible dashboards, persistence, authentication, audit logs and real provider integrations. Real financial or customer data requires appropriate authorization, security and privacy controls.

## Contributing

Report an issue with sample input, expected and actual output, or submit a small reproducible change with tests. Do not include secrets or private customer data.

## License

MIT (see LICENSE).
