---
id: earned-value-analysis
name: Earned Value Analysis
type: technique
---

Earned value management is a framework to monitor and control project performance in the domains of scope, cost and schedule. 
To do so, the value-adding work is operationalized in money and scheduled across the planned project-lifetime.
The progress of value-production is tracked, as well as the resources spent.
This gives us the foundational numbers that are used to express if a project is above or below budget, behind or in front of planned progress and if the remaining work must be accelerated or not, if efficiency must be increased etc.

The principal variables are:

**Budget at completion (BAC)**: The planned total cost of the project.
**Actual Cost (AC)**: The cost of the project so far from start to now (can also be calculated for any time frame until now)
**Planned value (PV)**: The authorized budget for the project until now (or any time frame until now)
**Earned Value (EV)**: The performed work, expressed in terms of budget, until now (or any time frame until now)

While "cost" and "value" are both represented in money (and must be, because they are combined in formulas), "cost" expresses actual money spent, while "value" expresses the progress of work. "Value" is based on the expected cost of a given use-value.

## Formulas
Based on these four principal numbers, **variances and indices** can be built:

To check if the progress so far is within budget (in total and relational terms):
Cost Variance: EV - AC
Cost Performance Index: EV/AC

To check if the project so far is within schedule (in total and relational terms):
Schedule variance: EV - PV
Schedule Performance Index: EV/PV

A projection of the current project state can be made to calculate the **Estimate at Completion (EAC)**. This number expresses the cost of the total project on the basis what we know at the moment. There are multiple ways to calculate this, depending on our expectation
- if the cost performance will be equal for the rest of the project
- if the cost performance will be as originally planned for the rest of the project
- if not only the cost performance but also the schedule performance affects the remaining work
- if the initial plan is not valid anymore re-estimating all remaining work, or

With a static CPI, one can easily calculate EAC = BAC/CPI

If we assume cost performance to continue or return to plan, EAC is AC + BAC - EV

To get the SPI into the calculation, one would do the same, but make the CPI-SPI-relation part of it: EAC = AC + ((BAC-EV)/(SPI * CPI)) 

With BAC not being a valid reference anymore, we must re-estimate the remaining work, the result is the **Estimate to Complete (ETC)**. This number plus the already spent money is the new EAC: EAC = AC + ETC.

If you want to know the necessary money to complete and the original BAC is still valid, the ETC can be calculated instead of re-created simply with EAC - AC.

The most relevant index you can calculate would be the **To Complete Performance Index (TCPI)**. This number will tell you if it is harder or easier than planned to complete the project.
There are two formulas for the TCPI.
* If you want to know how hard it is to finish the project on the original budget, it is (BAC – EV)/(BAC – AC).
* If you want to know how hard it is to finish the project based on the current EAC instead, it is (BAC – EV)/(*EAC* – AC)

\> 1.0: Harder
< 1.0: Easier


## EVM execution
EVM relies on proper decomposing of the work in a Work Breakdown Structure and **Work Packages**.
Work packages are scheduled and budgets are assigned to them.
The budget will be allocated to specific time frames, e.g. a third to the first month and the rest to the second and last month.
For every work package, the budget must be aligned on the schedule baseline.
The result is a **Performance Measurement Baseline**. *The amounts of money assigned to each time slice and each work package does not express planned expenses, but planned value-production.*

**PV answers: "When is how much of the work package's budgeted value planned to be produced?"**

**EV answers: "How much of that budgeted value has actually been produced?"**

