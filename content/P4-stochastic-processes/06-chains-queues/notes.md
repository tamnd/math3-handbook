---
title: Notes
---

## History

A. K. Erlang wrote on the calls at a telephone exchange in 1909 [@erlang1909]. Andrey Kolmogorov set up Markov processes in continuous time in 1931 and derived the forward and the backward equation for them [@kolmogorov1931b]. Willy Feller, later William Feller, treated the processes that move only by jumps in 1940 [@feller1940]. The minimal solution is often named after him.

David Kendall studied queues through embedded Markov chains in 1953 [@kendall1953]. Names such as M/M/c are called Kendall's notation. Paul Burke proved in 1956 that a queue in equilibrium with exponential services sends out the same kind of stream that it receives, for each number of servers [@burke1956]. James Jackson's paper on networks of waiting lines followed in 1957 [@jackson1957].

## Where it goes

The next chapter, on renewal theory, allows gaps between events that are not exponential. It gives a second way to the convergence of $P_t(x, y)$, through the return times to one state. The chapter on branching processes proves a limit like that of @prop:ctq-yule for populations that grow in generations, with general numbers of children.

## Further reading

James Norris (1997) treats chains in continuous time in Chapters 2 and 3, with queues and networks among the applications [@norris1997].

## Lean

Mathlib has the exponential of a matrix as `NormedSpace.exp`, and `Matrix.exp_add_of_commute` for commuting matrices, which @exr:ctq-lean-semigroup uses. We know of no Q-matrices, minimal chains or queues in Mathlib [@mathlib2026].
