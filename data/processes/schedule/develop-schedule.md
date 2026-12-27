---
id: develop-schedule
name: Develop Schedule
focus-area: 2. planning
domain: schedule
inputs:
  - project-charter
  - project-management-plan:
    - scope-management-plan
  - development-approach
  - project-documents:
    - activity-attribute
    - activity-list
    - assumption-log
    - basis-of-estimates
    - duration-estimate
    - lessons-learned-register
    - milestone-list
    - project-schedule-network-diagrams
    - project-team-assignment
    - resource-calendars
    - resource-requirement
    - risk-register
  - agreements
  - enterprise-environmental-factors
  - organizational-process-assets
tools_and_techniques:
  - expert-judgment
  - decomposition
  - rolling-wave-planning
  - precedence-diagramming-method
  - logical-relationship
  - leads-and-lags
  - dependency-determination-and-integration
  - estimation-techniques
  - reserve-analysis
  - data-analysis:
    - what-if analysis
    - simulation
    - alternative analysis
  - voting
  - schedule-network-analysis
  - schedule-compression
  - critical-path-method
  - critical-chain-method
  - resource-optimization:
    - resource-leveling
  - project-management-information-system
  - agile-release-planning
outputs:
  - schedule-baseline
  - project-schedule
  - schedule-data
  - project-calendars
  - change-requests
  - updates:
    - project-management-plan:
      - schedule-management-plan
    - project-documents:
      - activity-list
      - activity-attribute
      - assumption-log
      - basis-of-estimates
      - duration-estimates
      - lessons-learned-register
      - milestone-list
      - project-schedule-network-diagrams
      - resource-requirement
      - risk-register
---

The process of developing a schedule model that determines start and end of project activities and milestones. Developing schedule requires revision and is an iterative process throughout the project. In conjunction with monitoring the schedule, the process realigns duration and resource estimates and buffers and updates the schedule baseline. An approved schedule is the base for monitoring project progress.
Developing a schedule includes four steps: 
1. Defining the activies to be scheduled
2. organizing them in a sequence,
3. estimating their effort and duration and
4. adjusting the schedule while the project progresses.

First, work packages (see scope performance domain) must be decomposed into activities are necessary steps in the production of the deliverables. This is done from the activity lis, the activity attributes and the milestones.

Second, the dependencies and relations between activities must be determined in order to establish a logical sequence of activities, where each activity is connected to at least two other activites (one predecessor and one successor). This can be done in a very granular way or on the level of the control account or work packages.

Third, the effort and duration is estimated. Domain experience is an important factor in determing the relevant factors, e.g. experience of the team, risk, qualities of the necessary resources etc. There are many methods for estimating effort, e.g. Delphi technique, analogous or parametric estimating, PERT, planning poker, story points etc. Because project progress produces data about effort of activities, this process can be iteratively refined. This includes scope of work, required resource types and skills, estimated resource quantities and resource calendars (see scope and resources performance domains). First, the amount of work and resources must be estimated, then the duration can be derived from that, using project calendars. Among other aspects, one must consider that increasing one factor while keeping the others constand has its limits ("Law of diminishing returns") might not reduce the duration linearly, e.g. because of increased risk and required coordination etc. ("Number of resources").

Fourth, the resulting draft for the schedule might need adjustment to be accepted. This should include confirmations from all team members that the assumptions on resource availability in the required quantity and time frame are correct, that the logical structure of the activity sequency makes sense and no other contradictions or conflicts exist.
