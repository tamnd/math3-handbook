---
title: The second machine costs less
---

Take the workshop of the picture, and write down all choices. For a set $S$ of projects let $f(S)$ be the cost of the machines that $S$ needs, minus the gains of the projects in $S$. So $f(S)$ is the loss, and $-f(S)$ is the profit.

| Projects $S$ | $\emptyset$ | 1 | 2 | 3 | 1, 2 | 1, 3 | 2, 3 | 1, 2, 3 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Machines | none | A, B | A | B, C | A, B | A, B, C | A, B, C | A, B, C |
| Cost | 0 | 10 | 6 | 9 | 10 | 15 | 15 | 15 |
| Gain | 0 | 8 | 5 | 4 | 13 | 12 | 9 | 17 |
| $f(S)$ | 0 | 2 | 1 | 5 | $-3$ | 3 | 6 | $-2$ |

The smallest value is $-3$. So the projects 1 and 2 are the best choice, with the profit 3. An owner who starts with nothing and adds projects one by one, as long as the profit grows, never gets there. The first step already leads to a loss.

## The same choice as a cut

With 30 projects the table has $2^{30}$ columns, more than a thousand million. But we know a better way from D12 (@prop:flw-project-selection). Build the network of @fig:subm-opening. The arc from $s$ to a project has its gain as capacity, the arc from a machine to $t$ has its cost, and the arcs between them have the capacity $\infty$. A cut with a finite capacity that has a project on the side of $s$ also has its machines there.

Let $S$ be the projects on the side of $s$, with exactly the machines that they need. The arcs of the cut go from $s$ to the projects that we refuse, and from the machines that we buy to $t$. So the capacity of the cut is
$$ \underbrace{17 - \text{gain of } S}_{\text{refused}} + \underbrace{\text{cost of } S}_{\text{bought}} = 17 + f(S) . $$ {#eq:subm-cut-value}
Here 17 is the sum of all gains. The *largest* profit has become the *smallest* cut, because the profit enters with a minus sign. For $S = \{1, 2\}$ the cut has the arcs $(s, 3)$, $(\mathrm{A}, t)$ and $(\mathrm{B}, t)$, and its capacity is $4 + 6 + 4 = 14 = 17 - 3$. One computation of a [[network-flow|flow]] finds a smallest cut (Section 4.2), and the flow of the value 14 proves that no cut is smaller.

## What makes this work?

The network knows the machines. Suppose that somebody hides them and only answers questions of the form "What is $f(S)$?". Can we still find the best set without asking for all sets?

For an arbitrary function we cannot: the best set could be the one that we did not ask for. So we need a property of $f$. Look at the extra cost of the machines for project 2.

| Already chosen | $\emptyset$ | 3 | 1 | 1, 3 |
| --- | --- | --- | --- | --- |
| Extra cost for project 2 | 6 | 6 | 0 | 0 |

When the chosen set grows, the extra cost can only fall. A machine that is there already is never bought twice, and a machine that is new for a large set is also new for each smaller set. The gains do not disturb this, since each project adds the same gain to each set. *This chapter shows that the property in the last table is enough.* It gives a polytope, a convex function, a certificate for the smallest value, and an algorithm that only asks for values.

::: check chk:subm-opening
1. Compute the extra cost of the machines for project 3, for each set of the other projects.
2. Which cut belongs to the projects 1 and 3? Check its capacity with @eq:subm-cut-value.
3. How large must the gain of project 3 be so that all three projects together are a best choice?
4. A machine wears out: for one project it costs 4, and for two projects it needs a repair and costs 9 in total. Does the extra cost still fall?
:::
