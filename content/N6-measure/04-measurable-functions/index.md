---
title: "Measurable functions"
---

Lebesgue's idea in Chapter 1 was to cut the range of a function, not its domain. Cut the heights of $f \ge 0$ into slabs of height $2^{-n}$, and round each value of $f$ down to the bottom of its slab. The result is a staircase $\varphi_n$ that lies under the graph of $f$, as in @fig:mfn-opening, and it takes each value on a set of the form $\{a \le f < b\}$. To give the staircase an area we must measure these sets. A function whose sets $\{f > t\}$ can be measured is a measurable function, and this chapter is about such functions.

::: figure fig:mfn-opening {fig=n6-mfn-opening width=0.95}
The function $f(x) = 1 + \sin(3x)/2 + x/4$ on $[0, 3]$ and, from left to right, the staircases $\varphi_1$, $\varphi_2$ and $\varphi_3$ under its graph. The staircase $\varphi_n$ rounds each value of $f$ down to a multiple of $2^{-n}$. Each step of $\varphi_n$ lies over a set $\{k 2^{-n} \le f < (k + 1) 2^{-n}\}$, which can be a union of several intervals.
:::

A measurable map pulls measurable sets back to measurable sets, and for real functions it is enough to test the sets $\{f > t\}$ (@sec:mfn-measurable). Sums, products and pointwise limits of measurable functions are measurable, so we never leave the class by taking limits (@sec:mfn-operations). Each measurable $f \ge 0$ is the limit of an increasing sequence of simple functions, the staircases of the picture (@sec:mfn-simple). Changes on a null set do not matter, and complete measures make this easy (@sec:mfn-ae). Two theorems then say that measurable functions are nearly as good as the best ones. Pointwise convergence is nearly uniform (@sec:mfn-egorov), and a measurable function is nearly continuous (@sec:mfn-lusin). Last, a measurable map carries a measure to a new measure, the image measure (@sec:mfn-image). In probability this is the law of a random variable (@sec:mfn-link-p1).

## Goals

After this chapter you can:

- test whether a function is measurable with the sets $\{f > t\}$, and show that continuous and monotone functions are Borel measurable;
- prove that sums, products, suprema and pointwise limits of measurable functions are measurable;
- write a simple function in standard form, and build the increasing staircases of a measurable function $f \ge 0$;
- say why a change on a null set keeps a function measurable when the measure is complete;
- state and prove the theorems of Egorov and Lusin, and give examples where their hypotheses fail;
- compute the image of a measure under a map, and the distribution function $t \mapsto \mu\{|f| > t\}$.

## Prerequisites

From Chapter 2 you need σ-algebras (@def:salg-sigma-algebra), generated σ-algebras (@def:salg-generated), Borel sets and their generators (@def:salg-borel, @prop:salg-borel-generators), measures and their continuity (@def:salg-measure, @thm:salg-continuity), null sets and complete measures (@def:salg-null-set, @def:salg-complete). From Chapter 3 you need Lebesgue measure (@def:omeas-lebesgue-measure) and its regularity (@thm:omeas-regularity, @cor:omeas-borel-modulo-null). From N1 you need uniform convergence (@def:uniform-convergence) and the lim sup of a sequence (@def:limsup). From G1 you need the Tietze extension theorem (@thm:ury-tietze-unbounded).
