---
id: branch-and-bound
name: Branch And Bound
type: technique
---

Branch and bound is an algorithm used in scheduling to find an optimal solution to schedule a series of tasks without examining every possible combination.
It is useful for example in finding the critical path. 
The idea is to first branch (decompose) a problem, so you have a tree-like structure with "A vs B" nodes. Now you generate your first validated solution by following one path, making a valid choice on every node.
Then you calculate optimistic bounds for other branches, that is the best-case path through the tree down into the "leafs" to determine what ideal value other paths in the branch should be compared against. This does not have to be a valid solution, does not have to take into account dependencies etc., only adding up each nodes cost to see if validity even have to checked. Now we prune, that is eliminating whole branches that have no chance of being better than our currently best validated path.
