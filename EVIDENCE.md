# Portfolio evidence and interview practice | Evidencia y preparación

Updated: 2026-12-06 (Peru).

## Verified evidence

| Project | What was executed | Evidence |
| --- | --- | --- |
| Business Automation | Six Python/API tests and real n8n/Docker workflow | [Run](https://github.com/jslponcev-ui/business-automation-lab/actions/runs/47734288355) |
| Sales Intelligence | Two Python tests, seven JS tests, Chromium interaction tests and screenshot/recording | [Run](https://github.com/jslponcev-ui/sales-intelligence/actions/runs/47735475783) |
| Sales benchmark | 10,000 synthetic rows, 20 stores, 5 runs, median 40.39 ms parsing and aggregation only | [Run](https://github.com/jslponcev-ui/sales-intelligence/actions/runs/47735849401) |
| CRM | Ten tests including mocked HubSpot HTTP transport | [Run](https://github.com/jslponcev-ui/crm-implementation-lab/actions/runs/47735110213) |
| Technical support | Three regression tests and actual WordPress/Elementor free integration | [Run](https://github.com/jslponcev-ui/technical-support-lab/actions/runs/47735801752) |
| Website | Chromium desktop/mobile checks and screenshots | [Run](https://github.com/jslponcev-ui/jslponcev-ui/actions/runs/47735702418) |

These are synthetic-data practice projects created with AI assistance, not client engagements. Browser artifacts may expire. CI success is not proof of production readiness or personal mastery.

## Practice before applying

For each repository, run its documented demo yourself, reproduce one failure and explain the result without reading the README. Record a short narrated demo only after you can reproduce it.

- **n8n:** Why is a persistent unique ID necessary? What happens after a successful request is retried? Reproduce duplicate and conflicting IDs. Explain which operations are safe to retry.
- **Reporting:** What is the denominator of gross margin? Why are duplicate sale IDs rejected? Import a CSV containing invalid prices and explain the rejected rows. Describe the limits of the 40.39 ms benchmark.
- **CRM:** How are contacts matched? Why does the adapter look up existing records and avoid overwriting them? Explain what is mocked versus tested on a real account. Calculate win rate among closed leads.
- **Support:** Reproduce an HTTP 404 and the synthetic HTTP 503. Explain Retry-After, staging, role permissions, plugin deactivation and verification of recovery. Demonstrate the free Elementor fixture.
- **Open source:** Choose one merged upstream PR, explain the original bug, the change, the regression test and reviewer feedback. Do not claim unaided implementation or employment.

## Remaining external prerequisites

1. Enable GitHub Pages for the website and sales dashboard; verify public URLs after deployment.
2. Run HubSpot adapter in an authorized disposable test portal; do not share credentials in GitHub or chat.
3. Run the Power Query example inside Excel/Power BI; a browser dashboard is not a PBIX.
4. Elementor Pro requires a valid license; only free Elementor was verified.
5. Measure any manual-vs-automated time claim with a genuine human baseline and identical inputs, including validation and review.
6. Prepare personal narrated demonstrations and interview practice. Only the sales dashboard has a short browser recording at present.

No paid subscription or production account is needed for the existing local demos.
