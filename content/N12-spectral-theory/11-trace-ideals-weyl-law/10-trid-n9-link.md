---
title: "Link to N9: Weyl's law by bracketing"
---

## Two proofs of Weyl's law {#sec:trid-link-n9 link=N9}

N9 proves Weyl's law in @thm:psv-weyl for a bounded domain whose boundary has measure zero. Its proof brackets $U$ between the cubes of a grid that lie inside $U$, with the Dirichlet condition, and the cubes that meet $U$, with the Neumann condition. It counts the eigenvalues of the cubes by @lem:psv-cube (@fig:psv-bracketing). The error comes from the cubes that meet the boundary.

The proof of @thm:trid-weyl-law uses only the Dirichlet side: cubes inside $U$ for the lower bound, as in N9, and the free heat kernel for the upper bound (@prop:trid-heat-upper), with no outer cubes. So it holds for every open set of finite measure, such as the set of @ex:trid-disks. The price is the Tauberian step: @thm:trid-karamata gives no rate for $N(\lambda)$, while @thm:trid-heat-trace has the rate $O(\sqrt t)$ for the trace.

| | N9, @thm:psv-weyl | this chapter, @thm:trid-weyl-law |
| --- | --- | --- |
| domains | bounded, boundary of measure zero | open, finite measure |
| upper bound | Neumann cubes | heat kernel domination |
| remainder | from the boundary cubes | in the trace only |

The table in @ex:psv-count shows the counting functions of the square and the disk, and @sec:trid-computing computes the trace from the same eigenvalues.
