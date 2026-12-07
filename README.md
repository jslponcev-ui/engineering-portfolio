# Technical operations, integrations & automation | Portfolio

**[jslponcev-ui](https://github.com/jslponcev-ui)** · Based in Peru · Open to remote technical operations, integrations, support, reporting and automation roles.

I contribute to [Home Assistant Core](https://github.com/home-assistant/core), working on reliability, asynchronous integrations, state handling, database-backed history and regression tests. This portfolio documents independently reviewable changes accepted upstream. It is **not** a claim of employment by Home Assistant or Nabu Casa.

[Versión en español](README.es.md) · [All merged Home Assistant Core PRs](https://github.com/home-assistant/core/pulls?q=is%3Apr+is%3Amerged+author%3Ajslponcev-ui)

**Recruiting:** [Role-specific evidence in one page](RECRUITER.md) · [Reproducible results and limitations](EVIDENCE.md)

## Applied business & support labs

[Reproducible lab index](labs/README.md) · [Automated regression workflow](.github/workflows/portfolio-labs.yml)

| Lab | Demonstrated workflow |
| --- | --- |
| [Business automation](https://github.com/jslponcev-ui/business-automation-lab) | Intake, validation, deduplication, routing; optional n8n example |
| [Sales intelligence](https://github.com/jslponcev-ui/sales-intelligence) | CSV consolidation, gross profit, margin, Power Query example |
| [CRM implementation](https://github.com/jslponcev-ui/crm-implementation-lab) | Lead routing and controlled pipeline transitions |
| [Technical support](https://github.com/jslponcev-ui/technical-support-lab) | HTTP triage and optional local WordPress practice |

These are AI-assisted practice projects using synthetic data, not client deployments. n8n, Chromium and WordPress/free Elementor integrations have CI evidence; HubSpot remains mocked and Power Query is not validated in Excel. [Evidence and interview practice](EVIDENCE.md).

## Open-source contribution record

**11 merged pull requests in Home Assistant Core**, individually linked below. Counts refer to PRs, not years of professional employment or a quantified production impact.

| Area | Accepted change | Engineering focus |
| --- | --- | --- |
| Automation reload | [#189625](https://github.com/home-assistant/core/pull/189625): Prevent calling automations from cancelling their own reload | Lifecycle and cancellation handling |
| OVO Energy | [#185557](https://github.com/home-assistant/core/pull/185557): Avoid redundant refresh when discovering sensors | Coordinator refresh and integration reliability |
| Reolink playback proxy | [#186166](https://github.com/home-assistant/core/pull/186166): Preserve HTTP 503 responses | Forward `Retry-After` when present and cover recovery in regression tests |
| Template state filter | [#188228](https://github.com/home-assistant/core/pull/188228): Evaluate `states` at render time | Prevent stale values and preserve dependency tracking with regression tests |
| Recorder / Statistics | [#188407 — Fix statistics initialization selecting oldest history samples](https://github.com/home-assistant/core/pull/188407) | SQL query ordering, bounded history, cache behavior and regression coverage |
| Template tracker tests | [#188224 — Name tracker preview test cases explicitly](https://github.com/home-assistant/core/pull/188224) | Test readability and parameterization |
| Template device tracker | [#188036 — Fix zone calculation in device tracker previews](https://github.com/home-assistant/core/pull/188036) | Consistent preview/state logic and regression tests |
| Trigger-based templates | [#187978 — Handle validator errors in template entities](https://github.com/home-assistant/core/pull/187978) | Error handling and resilient entity updates |
| OVO Energy | [#185519 — Handle missing daily usage in sensors](https://github.com/home-assistant/core/pull/185519) | Defensive data handling, async updates and late entity discovery |
| OwnTone | [#184276 — Fix updates after an empty queue response](https://github.com/home-assistant/core/pull/184276) | Recovery from empty external-service responses |
| Wallbox | [#178492 — Avoid naive datetime in token validity check](https://github.com/home-assistant/core/pull/178492) | Datetime correctness and authentication robustness |

These contributions vary in scope: some fix runtime behavior, while #188224 improves test clarity. Each link provides the authoritative implementation, discussion and merge record.

## Featured technical case

### OVO Energy — recovering from absent usage data

**Problem:** missing daily electricity or gas usage could break sensor reads; data absent during setup could also prevent sensors from being created at all.

**Change:** guard missing entries while preserving valid zero values; discover sensors when data becomes available on subsequent coordinator updates.

**Evidence:** [merged PR #185519](https://github.com/home-assistant/core/pull/185519) · [maintainer approval](https://github.com/home-assistant/core/pull/185519#pullrequestreview-5473411354) · [successful CI](https://github.com/home-assistant/core/actions/runs/37962899805) · **17 integration tests passed** for the documented final implementation.

[Read the technical case study](contributions/home-assistant/ovo-energy.md).

## What the public evidence demonstrates

- **Python development:** changes accepted into an established, large open-source codebase.
- **Reliability engineering:** handling missing responses, edge cases, state consistency and date/time correctness.
- **Testing:** targeted regression coverage and maintainable test cases.
- **Collaboration:** making changes through public PRs, CI checks and upstream maintainer review.

## Verification and representation

All eleven PRs are publicly marked merged in the linked upstream repository. Test counts and CI status are stated only where linked to a specific implementation. Other projects and unmerged work are intentionally excluded from the accepted-contributions table.

AI tools assisted the development workflow. The external evidence is the code, public review and test history—not a claim of unaided implementation. A candidate using this portfolio should be prepared to explain the underlying design and tests during an interview.

**Contact:** [GitHub profile](https://github.com/jslponcev-ui) (no email address published here).
