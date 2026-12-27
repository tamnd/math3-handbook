---
title: Notes
---

## History

Mark Kac proved his lemma on return times in 1947 [@kac1947]. Peter Elias gave codes for the integers in 1975 [@elias1975]. Jacob Ziv and Abraham Lempel published the method with pointers into a window in 1977 [@zivlempel1977] and the method with phrases in 1978 [@zivlempel1978]. Terry Welch changed the second method in 1984 [@welch1984].

R. Krichevsky and V. Trofimov studied the estimator with the start value $\frac12$ in 1981 [@krichevskytrofimov1981]. Jorma Rissanen proved the lower bound for general classes in 1984 [@rissanen1984]. Frans Willems, Yuri Shtarkov and Tjalling Tjalkens published a method in 1995 that mixes models with contexts of many lengths [@willems1995]. Aaron Wyner and Jacob Ziv connected return times with the entropy in 1989 [@wynerziv1989]. D. Ornstein and B. Weiss proved the convergence with probability one in 1993 [@ornsteinweiss1993].

## Where it goes

Chapter 7 shows that the price for not knowing the source is itself the capacity of a channel, for a finite family of sources. N16 treats return times for maps that keep a measure, and there Kac's lemma is a theorem on sets. F5 studies the shortest program for a single string.

## Other books

Thomas Cover and Joy Thomas treat universal codes and both Lempel-Ziv methods in Chapter 13 [@coverthomas2006]. Yury Polyanskiy and Yihong Wu treat universal codes and the idea of pointers into the past in Chapter 13 [@polyanskiywu2025]. Paul Shields treats entropy, return times and codes for general ergodic sources with methods of ergodic theory [@shields1996].

## Lean

Mathlib has the beta function as `Complex.betaIntegral` and the binomial law as `ProbabilityTheory.binomial` [@mathlib2026]. The estimator of Krichevsky and Trofimov, the Lempel-Ziv parsing and their theorems were not found there. @exr:lziv-lean-order proves a small part.
