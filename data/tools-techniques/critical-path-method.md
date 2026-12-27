---
id: critical-path-method
name: Critical Path Method
type: technique
---

Critical path method arranges all necessary work of an iteration or work package or a whole project in a diagram and describes their dependencies. From the diagram, it is possible to determine the minimal time necessary to complete the work as well as the time buffer each activity has before delays happen.

Activities can have one of four dependency types:
1. Finish-to-start: Most common, one task can only start after another task has finished
2. Start-to-start: One task can only start after another task has started (but they can be done in parallel)
3. Finish-to-finish: One task can only finish after another task has finished
4. Finish-to-start: One task can only finish after another task has started

The **critical path** is now the longest sequence of activities that depend on each other (that must be finished on time).
When you have established this chain, it represents the shortest amount of time the whole package can be finished in.
All activities that are in the critical path cannot delay without delaying everything.

Activities not on the critical path may have float, that is a certain amount of time they can be delayed without delaying the everything. The float is the difference between early start and late start of an activity (or early end and late end). Those values are calculated in the forward- and backward pass through the diagram.

If an activity ends at a certain time but requires time after finish before the next activity can start (a mandatory review for example), this is a *lag*.

A *lead* says that an activity is still dependent on a previous task to finish, but can already start a certain amount of time early (e.g. QA can start with setting up a test environment before the build comes in).

Lead and lag become relevant especially in **schedule compression**, where fast tracking can be used to overlap dependent activities (fast tracking).

A *critical path drag* is the amount of time the critical path is prolonged if certain activities are inserted in it. Critial path drag *cost* is the amount in money it takes from the return of investment.

