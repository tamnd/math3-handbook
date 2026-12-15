---
title: Notes
---

## History

Bernard Bolzano proved the intermediate value theorem in a paper of 1817. Its title announces a purely analytic proof: he wanted a proof that used no geometry and no intuition of motion, only the properties of numbers [@russ1980]. To get the point $c$ he needed a form of completeness, and he took the least upper bound of a bounded set, close to the method of @sec:int-evt [@oconnor2005b]. The proof by bisection in @sec:int-ivt uses the nested interval property of Chapter 1 instead.

Karl Weierstrass made the proofs of this chapter standard in his lectures at Berlin [@oconnor1998w]. His method of choosing a convergent subsequence, the Bolzano-Weierstrass theorem of Chapter 3, is the tool in the proofs of the extreme value theorem and of the Heine-Cantor theorem.

The idea of uniform continuity appeared first in lectures of Lejeune Dirichlet in 1854, which proved that a continuous function on a closed bounded interval is uniformly continuous; the lectures were published only in 1904. Eduard Heine published the definition and the theorem in 1872 [@oconnor2006h]. The theorem now carries his name together with that of Georg Cantor.

The chord theorem of @prop:int-half-chord and @exr:int-universal-chord is the universal chord theorem. Paul Lévy proved in 1934 that the lengths $1/n$ are exactly the lengths that every such graph has [@levy1934]. Boas gives a short account [@boas1996].

## Where it goes

Chapter 8 proves Rolle's theorem with @thm:extreme-value: a function with $f(a) = f(b)$ has a maximum or a minimum inside $(a, b)$, and the derivative is zero there. The mean value theorem follows, and with it the method of @pit:int-evt-location for finding extremes. Chapter 10 uses @thm:heine-cantor to prove that each continuous function on $[a, b]$ has a Riemann integral. Chapter 13 compares bisection with faster methods for equations, such as Newton's method, which gains about twice as many digits in each step but needs a derivative and a good start. Chapter 16 applies @thm:continuous-inverse to $\exp$, $\sin$ and $\tan$, which gives the continuity of $\ln$, $\arcsin$ and $\arctan$.

## Other books

Spivak [@spivak2008, Chapters 7 and 8] states the intermediate value theorem, the boundedness lemma and the extreme value theorem first, uses them, and proves them after the least upper bound property. Abbott [@abbott2015, Sections 4.4 and 4.5] proves the same theorems for compact sets, a notion that contains the closed bounded intervals, and Rudin [@rudin1976, Chapter 4] does this in metric spaces. Boas [@boas1996] collects many examples of functions with the intermediate value property that are not continuous.
