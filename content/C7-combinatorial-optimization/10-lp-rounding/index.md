---
title: LP rounding and the primal-dual method
---

A town plans its fire stations. It has seven districts and seven sites where a station can stand, and each district needs a station that is near. Nobody wants to pay for more stations than necessary. A linear program gives an answer at once: build two thirds of a station here, one third there, and half a station at three other sites. It is cheaper than each real plan, and nobody can build it. @fig:lpro-opening shows this strange answer next to a real plan.

::: figure fig:lpro-opening {fig=c7-lpro-opening width=0.98}
Seven districts a to g and seven sites 1 to 7 for a fire station. A line means that a station at the site is near the district. (a) The best solution of the linear program. The filled part of a circle is the part of a station, and the parts have the sum $\frac{19}{6}$. (b) A best real plan with four stations, at the sites 1, 2, 5 and 6.
:::

The strange answer is useful in two ways. Its value $\frac{19}{6}$ is a bound: each real plan needs at least four stations. And the parts are a hint where to build. A site with a large part is probably a good site. So we compute the fractions, and then we make them whole. The question of this chapter is what this costs. For the problems here we can prove a price before we see the instance: at most two times the bound, at most three times, or at most a logarithm.

There is a second way, and it does not solve the program at all. Each linear program has a dual, and each feasible solution of the dual is a bound too. So we let a dual solution grow like water in a set of tanks. When a tank is full, we buy the thing that belongs to it. In the end we have a real plan and a bound, and we compare the two. This is the primal-dual method. It needs no program that solves linear programs.

All problems of this chapter are NP-hard, with the exception of shortest paths. We do not hope for a best solution. We look for a good one together with a proof that it is good.

## Goals

After this chapter you can:

- write a covering problem as a linear program and use its value as a bound;
- round a fractional solution and prove the ratio, also with weights;
- show that the greedy algorithm for set cover pays at most a harmonic number times the bound;
- use the fractions as probabilities, and then replace the coins by a computation;
- let dual variables grow, buy what is paid, and remove what is not needed;
- run the algorithm for Steiner forests by hand on a small graph;
- choose places for stores in a metric with the ratio 3;
- use a corner of a program with few fractions to plan jobs on machines.

## Prerequisites

From Chapter 1 you need the ratio of an [[approximation-algorithm|approximation algorithm]] (@def:gopt-ratio) and relaxations (@def:gopt-relaxation). From Chapter 2 you need the duality of linear programs in all forms (@prop:pldy-duality) and complementary slackness (@prop:pldy-slackness), and from Chapter 3 the idea of a cut that grows with a clock (@prop:spst-cut-gap). From C4 you need [[extreme-point|extreme points]] of polyhedra (@def:cvxs-extreme-point), which we call corners. From D12 you need [[np-hard]] problems, the greedy algorithm for set cover (@sec:grd-failures) and Dijkstra's algorithm (@alg:dijkstra). From D1 you need the counts of edges in forests (@prop:tree-forest-edges) and Hall's theorem (@thm:hall). Section 10.4 uses the [[expected-value|expected value]] and [[conditional-expectation|conditional expected values]] on finite sets.
