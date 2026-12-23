---
title: Notes
---

## History

Dedekind wrote in 1857 on congruences between polynomials modulo a prime number $p$. In this paper he stated the law of reciprocity for polynomials [@dedekind1857]. In his thesis Artin studied the quadratic extensions of $\mathbb{F}_p(t)$ after the model of $\mathbb{Q}(\sqrt m)$ [@artin1924]. He defined their zeta functions, saw that they are fractions in $p^{-s}$, and checked the analog of the Riemann hypothesis in many cases. Weil proved it for all curves, and his book appeared in 1948 [@weil1948b].

Carlitz found his action in 1935 [@carlitz1935], and in 1938 he described the polynomials that take the place of the cyclotomic ones [@carlitz1938]. For a long time few people knew these papers. In 1974 Hayes used them to describe all abelian extensions of $\mathbb{F}_q(t)$ [@hayes1974]. In the same year Drinfeld published a more general construction, and the Carlitz module is the first example of a Drinfeld module.

The theorem on forms over finite fields answers a question of Artin. Chevalley proved in 1935 that $0$ cannot be the only zero [@chevalley1935]. Warning found the divisibility by $p$, and his paper stands directly behind the one of Chevalley [@warning1935]. Tsen defined the properties $C_r$ in 1936 [@tsen1936]. Lang came to them again in his thesis, and he proved @thm:lpos-lang [@lang1952]. The conjecture on $\mathbb{Q}_p$ stood for about thirty years. Lewis proved it for cubic forms [@lewis1952], Ax and Kochen for almost all $p$ [@axkochen1965], and in 1966 a note of one page by Terjanian ended it [@terjanian1966].

## Where it goes

Chapter 11 treats quadratic forms over local fields, and there five variables are enough for each $\mathbb{Q}_p$. In T4 the zeta function of a curve over a finite field comes back, with the Riemann hypothesis for elliptic curves. T6 treats abelian extensions of all local and global fields together. The fields of roots of unity and the fields of Carlitz are its two explicit examples. The theorem of Fontaine and Wintenberger is the starting point of T14, where tilting compares whole spaces.

Mathlib has the Chevalley-Warning theorem for one polynomial (`char_dvd_card_solutions`) and for a family (`char_dvd_card_solutions_of_sum_lt`). It has the definition `FunctionField` for the finite extensions of $\mathbb{F}_q(t)$ [@mathlib2026]. Lang's theorem for Laurent series is an open task for the Lean text of this handbook.

## Other books

[@rosen2002, Chapters 1 to 4] treats the polynomials over a finite field, their law of reciprocity and their L-functions, and Chapter 12 has the fields of Carlitz. [@serre1979, Chapter IV] has the breaks of the equations $y^p - y = a$ in the exercises. [@serre1973, Chapter I] gives the proof of the Chevalley-Warning theorem that we followed. The small book [@greenberg1969] is about forms in many variables. It has the theorem of Ax and Kochen and the example of Terjanian.
