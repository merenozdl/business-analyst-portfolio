**English** | [Türkçe](README.tr.md)

# QR Code Payment: Business Analysis for a Mobile Wallet

**Recommendation: launch in-store QR payment first and keep a prepaid card on the roadmap.** PayKolay's 2 million wallet users hold balances in the app but pay in stores with bank cards, so the payment volume goes to the banks. This project takes the feature from the business problem to a testable backlog and delivers process models, 28 functional requirements, 17 user stories in Jira, 13 wireframe screens, a traceability matrix and 18 acceptance test scenarios.

*PayKolay is a fictional e-money company. All documents are in Turkish.*

![To-be process](03-bpmn-to-be.png)

## Business problem

Large banks already offer QR payment in stores through the TCMB TR Karekod standard. PayKolay users switch to their bank apps at the till, so the project is about **competitive parity**, and the difference has to come from a faster, simpler payment flow.

**Goal:** increase in-store payment volume through the app by **20% within 12 months**.

## Deliverables

| Deliverable | Content | File |
| --- | --- | --- |
| Stakeholder interview plan (Risk and Compliance) | 10 questions, decisions they led to | [00](00-gorusme-plani-risk-uyum.md) |
| Project charter | Problem, goal, 3 solution options, scope in/out, KPIs, decisions, accepted risks, open questions | [01](01-proje-kunyesi.md) |
| As-is and to-be processes (BPMN 2.0) | Swimlanes, gateways, a 60-second timer, error end events | [02](02-bpmn-as-is.png), [03](03-bpmn-to-be.png) |
| Gap analysis | 16 gaps across people, process and technology | [04](04-gap-analizi.md) |
| Business requirements document | 2 business, 5 stakeholder, 28 functional, 6 non-functional and 3 transition requirements, MoSCoW priorities | [05](05-brd.md) |
| User stories | 5 epics, 17 stories with Given/When/Then acceptance criteria, 3 tasks, Definition of Done | [06](06-user-stories.md) |
| Wireframes (Figma) | 13 low-fidelity screens, each mapped to its requirements | [07](images/07-wireframe-genel.png) · [Figma](https://www.figma.com/design/bZGnUikUwFe8GW9V7votIw) |
| Traceability matrix | All 28 functional requirements linked to their source, Jira story and UAT scenario, and to a process step and screen where applicable | [08](08-rtm.md) |
| UAT scenarios | 18 scenarios with entry/exit criteria, test data and boundary values | [09](09-uat-senaryolari.md) |

## Key decisions

- **Dynamic QR only.** A static QR lets the customer type the amount, which creates disputes for the merchant. Each payment gets its own code and amount from the POS.
- **QR first, card later.** A prepaid card gives the fastest checkout but needs a card program and a card scheme agreement. The QR flow is designed to stay within two taps from opening the app to approval.
- **The user sets their own daily limit,** within an upper bound set by Risk and Compliance. A limit change needs biometric or password re-authentication and takes effect at once. The risk of an instant change was accepted and mitigated with a notification (FR-26) and an audit log (FR-25).
- **Payments above 10,000 TL are reviewed afterwards** by the risk team and are never held at the till.

## Gaps found through traceability

The traceability matrix exposed six gaps between the documents. The clearest example: the to-be diagram said "10,000 TL **and above**" while the requirement said "**above** 10,000 TL", so a payment of exactly 10,000 TL behaved differently in the two documents. The diagram was corrected, the missing "cancel" path and two missing screens were added, and a boundary-value test for exactly 10,000 TL was defined (UAT-18).

## Wireframes

![Wireframes](images/07-wireframe-genel.png)

## Jira backlog

The backlog is managed in Jira (Scrum): 5 epics, 17 stories and 3 tasks, with keys matching the documents (QR-1 to QR-25). The sprint state in the screenshot is **illustrative**: no software was built.

![Jira board](images/jira-board.png)

## Tools

draw.io (BPMN 2.0) · Jira (Scrum) · Figma · Markdown and Git
