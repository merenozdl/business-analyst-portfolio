**English** | [Türkçe](README.tr.md)

# Fraud Alert Management: from a Shared Spreadsheet to a Risk-Based Case Process

**Recommendation: pilot a process that holds high-risk transactions before the money leaves and routes each alert by risk level.** PayKolay's fraud team can review only 44% of its alerts, in order of arrival, after the money has already left. In a test on 16 days of transactions, the redesigned process holds transactions covering **94% of the fraud amount** and can be run **by the same 10-person team** on a 24/7 shift plan.

*PayKolay is a fictional e-money company. The test uses PaySim, a synthetic dataset. Documents are in Turkish. Service level figures are simulation estimates.*

![To-be process](05-bpmn-to-be.png)

## Business problem

The [fraud detection project](https://github.com/merenozdl/data-analyst-portfolio/tree/main/05-fraud-detection) in my data portfolio built the model that raises the alerts. A model does not say who reviews an alert, in what order, how quickly, or by which rule. This project designs that process.

Three problems stand out today: the team receives 2,951 alerts a week and can review 1,300; transactions are completed before an alert is raised; and closing decisions are not recorded, so the rules do not improve and an audit cannot see the reasons.

**Goal, by the end of a three-month pilot and without growing the team:** at least 90% of the fraud amount held before it leaves, at least 75% of red cases picked up within 15 minutes, and a decision code on every closed case.

## The design in one table

| Level | Share of the fraud amount | What happens | Who decides |
| --- | --- | --- | --- |
| **Red** | 87% | Transaction is held | Analyst, picked up within 15 minutes |
| **Orange** | 21% | Transaction is held, the customer confirms in the app | Customer first; an analyst within 30 minutes if the customer refuses or does not answer |
| **Yellow** | 1% | Transaction is completed, the customer is notified | Customer; an analyst if the customer objects |
| **Green** | – | Transaction is completed | Weekly sample check |

One fraud event can raise alerts at more than one level, so the shares do not add up to 100%.

## Deliverables

| Deliverable | Content | File |
| --- | --- | --- |
| Project charter | Problem, goals, 3 solution options, scope, assumptions, decisions, accepted risks | [01](01-proje-kunyesi.md) |
| Stakeholders and RACI | 9 stakeholders, 12 activities across 8 roles | [02](02-paydaslar-ve-raci.md) |
| As-is and to-be processes (BPMN 2.0) | Swimlanes, timers, escalation | [03](03-bpmn-as-is.png), [05](05-bpmn-to-be.png) |
| Decision tables | Alert level (tested on data) and case outcome | [04](04-karar-tablosu.md) · [test](04-karar-testi/karar_testi.py) |
| Case state diagram | 10 states and the events between them | [06](06-vaka-durum-diyagrami.png) |
| Gap analysis | 16 gaps across people, process and technology | [07](07-gap-analizi.md) |
| Capacity, SLA and KPI | Queue simulation of shift plans, 5 SLAs, 8 KPIs | [08](08-kapasite-sla-kpi.md) |
| Business requirements document | 3 business, 6 stakeholder, 31 functional, 6 non-functional and 4 transition requirements | [09](09-brd.md) |
| User stories | 5 epics, 22 stories with Given/When/Then criteria and 4 transition tasks, also in Jira | [10](10-user-stories.md) |
| Wireframes (Figma) | 6 desktop and 4 mobile screens, each mapped to its requirements | [11](images/11-wireframe-genel.png) · [Figma](https://www.figma.com/design/bBnLQEtiW93U9tBN1ecGYe) |
| Traceability matrix | Every functional requirement linked to its source, story and test | [12](12-rtm.md) |
| UAT scenarios | 20 scenarios with boundary values | [13](13-uat-senaryolari.md) |

## Key decisions

- **The alert threshold follows team capacity.** A fixed score threshold raised 1,317 alerts on a single day. A threshold based on the last 24 hours raised 260 on the same day.
- **A customer's confirmation is not always enough.** If a device was added in the last 24 hours, the app does not ask for confirmation, because someone who has taken over the account would simply approve. If the customer seems to be coached by a caller, a senior analyst must review the case.
- **Nothing is released or cancelled because time ran out.** After two hours the case moves to the shift lead, who decides.
- **Customers are told about the transaction, never about a report.** Turkish law forbids disclosing a suspicious transaction report to the parties involved, so messages come only from templates approved by Compliance.
- **The night shift is the largest.** Three analysts work from 00:00 to 08:00 and two on each of the other shifts, because more than half of the red alerts arrive at night. Moving one analyst to the day shift lowers red SLA compliance from 78% to 59%.

![Case review screen](images/11-inceleme-ekrani.png)

## Jira backlog

The backlog is kept in Jira (Scrum): 5 epics, 22 stories and 4 tasks, with keys matching the documents (AY-1 to AY-31). No software was built, so all items are in the backlog. The screenshot shows the first 16 stories.

![Jira backlog](images/jira-backlog.png)

## Gaps found through traceability

Comparing the documents through the matrix exposed four gaps. In the clearest one, the decision table told analysts to call an unreachable customer again, but no requirement, story or case state supported it. FR-31, story AY-31 and a new case state were added.

## Limits

- The data is synthetic and covers 16 days. Shift needs must be recalculated on live data.
- The result depends on a review time of 10 minutes on a single screen. At today's 15 minutes, red SLA compliance falls to 46%.
- The customer confirmation rate (80%) and objection rate (50%) are assumptions to be measured in the first two weeks of the pilot.
- The dataset has no device information, so the workload of the new-device rule could not be measured.
- A team of 10 covers the shifts with no reserve for leave or sickness. Raising red SLA compliance to 88–89% would take 14 to 16 people.
- Regulatory points need confirmation from Compliance and Legal.

## How to run the test

```bash
cd 04-karar-testi
pip install pandas numpy matplotlib
python karar_testi.py    # prints the result tables and draws the threshold chart
```

`alarm_adaylari.csv` was derived from [PaySim](https://www.kaggle.com/datasets/ealaxi/paysim1) (E. A. Lopez-Rojas): it keeps only the transactions near the thresholds, the old rules' alerts and the fraud cases, and adds the model's risk score. PaySim is published under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/), and this derived file is shared under the same licence.

## Tools

draw.io (BPMN 2.0, state diagram) · Jira (Scrum) · Figma · Python (pandas, NumPy, matplotlib) · Markdown and Git
