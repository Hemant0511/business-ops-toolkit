# Business Operations Toolkit

Four small, independent Python prototypes for common sales and operations workflows. Designed around business requirements from insurance, B2B sales, and distribution. All examples are synthetic. No client names, data, or production source code are included.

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
