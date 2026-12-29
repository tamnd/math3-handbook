---
title: Notes
---

## History

This note follows the notes to Chapters 8 and 10 of [@odonnell2014]. By these notes, Margulis proved the formula of @thm:shth-margulis-russo in 1974, and Russo proved it again on his own, in his work on percolation [@russo1981]. Russo also studied influences on biased bits and their link to thresholds [@russo1982]. The same notes say that these two papers already hold the germ of the idea that monotone functions with small influences have sharp thresholds. They credit the inequality of @exr:shth-isoperimetric to Russo, and also to Kahn and Kalai, who found it on their own [@kahnkalai2007].

Talagrand developed Fourier analysis on biased bits for threshold problems, and proved the theorem of Kahn, Kalai and Linial in this setting [@talagrand1994]. Friedgut and Kalai obtained similar results with an earlier theorem of Bourgain, Kahn, Kalai, Katznelson and Linial on product spaces [@friedgutkalai1996]. The title of their paper says that every monotone graph property has a sharp threshold. There the word speaks of the length of the window. Since $\lambda_c \ln(1/\lambda_c) \le 1/e$, @eq:shth-fk gives $W(\varepsilon) \le 118 \ln(1/\varepsilon)/\ln n$ for each nontrivial increasing graph property on $n \ge 3$ vertices, so $W(\varepsilon) \to 0$. The triangle fits this, because its $p_c$ tends to $0$ as well. For a window that is short compared with $p_c$ more is needed. In the form of [@odonnell2014, Theorem 10.29] the result needs $p_c$ not too small, as @cor:shth-graphs does, and the triangle shows that some such condition is needed. The constants $\frac{1}{40}$ and $320$ come from our proof and are far from the best. The same notes say that Bollobás and Thomason proved weak threshold results with the theorem of Kruskal and Katona in place of the inequality of Poincaré [@bollobasthomason1987].

Friedgut proved his theorem for graph and hypergraph properties in 1999 [@friedgut1999]. By the book of O'Donnell, Bourgain gave a shorter proof of a weaker conclusion for all product spaces, and Hatami extended the work of Bourgain [@hatami2012]. The conjecture of Friedgut for all monotone functions was open when O'Donnell wrote. The preprint [@liumeng2026] of 2026 claims it, and at our check date of 29 December 2026 it is not refereed. The paper [@keevashlifshitzlongminzer2023] adds tools for global functions.

## Links

D4 is the source of the random graphs and of the critical probability. Its Chapter 4 proves the thresholds of the triangle and of connectivity, and Chapter 12 proves the theorem of Park and Pham [@parkpham2024]. D18 goes on with the thresholds of $G(n, p)$ and with random formulas. P10 uses the formula of Margulis and Russo to find the width of the critical window of percolation. Chapter 9 of this volume studies the case where all influences are small.

## Other books

The book of O'Donnell treats biased bits and the formula of Margulis and Russo in Chapter 8 [@odonnell2014]. It treats the theorem of Friedgut and Kalai and the theorems of Friedgut and Bourgain in Chapter 10. Its total influence is $4p(1 - p)$ times ours (@pit:shth-normalization).

Mathlib has the measure `ProbabilityTheory.setBernoulli`, under which each element is in a random set with probability $p$, and the law `PMF.bernoulli` of one biased bit [@mathlib2026]. It has Harris's inequality for $p = \frac{1}{2}$ in the counting form `IsUpperSet.le_card_inter_finset`. A search of its source found no form of the formula of Margulis and Russo, of the biased Fourier basis or of a sharp threshold theorem.
