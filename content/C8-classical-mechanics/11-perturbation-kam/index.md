---
title: Perturbation theory and KAM
---

Kick a frictionless wheel once in each second, always with the same force in the same direction. The turning effect depends on its angle. Will it spin faster and faster? The rule is one line of algebra, and @fig:kam-opening shows what it does.

::: figure fig:kam-opening {fig=c8-kam-opening width=0.75}
The kicked rotor for $K = 0.97$: angle $q$ and momentum $p$ before each kick, for many starts. Closed curves and wavy circles show order, and grey regions show chaos. The two accent curves are circles around the whole cylinder, with the golden frequency, found by computation. No orbit can cross them.
:::

Without kicks the wheel is an integrable system, and Chapter 10 describes it completely. With small kicks it is only near an integrable system. For two hundred years astronomers met the same problem in the sky: the planets disturb each other a little, and nobody knew whether the small effects add up. This chapter has two answers. Averaging tells what happens for a long but limited time. The theorem of Kolmogorov, Arnold and Moser says that most of the invariant tori survive for ever.

## Goals

After this chapter you can:

- write a system near an integrable one, and explain why a power series in $\varepsilon$ can fail;
- average a fast oscillation, and give a bound for the error;
- explain why a fast shaken pendulum can stand upright;
- use the action as an adiabatic invariant;
- solve the homological equation, and find its small divisors;
- decide whether a frequency vector is Diophantine, and compute a Lindstedt series;
- state the KAM theorem with its hypotheses, and say what it does not claim;
- simulate the kicked rotor, and estimate the width of a resonance.

## Prerequisites

From Chapter 10 you need action-angle variables (@thm:larn-action-angle), the frequency map (@def:larn-frequency-map) and dense orbits on tori (@prop:larn-weyl). From Chapter 9 you need generating functions (@prop:hjac-generating), and from Chapter 7 the theorem of Liouville (@thm:hmec-liouville). Chapter 4 gives the pendulum with a moving pivot (@eq:sosc-pivot). From N4 you need Gronwall's inequality (@cor:dep-gronwall-affine) and the continuation of solutions (@thm:exu-blowup). From N3 you need uniform convergence (@prop:nsp-m-test) and the complex Stone-Weierstrass theorem (@thm:sw-complex), and from N2 sets of measure zero (@rem:mult-measure-zero).
