---
title: Notes
---

## History

Dumas used the polygon of a polynomial for a prime $p$ in 1906 to prove that polynomials are irreducible [@dumas1906]. The name refers to Newton, who used such a diagram to solve $g(x, y) = 0$ by series. Ore added the residual polynomials in 1928 and found with them the primes over $p$ in a number field [@ore1928]. The method of Guàrdia, Montes and Nart completes this work with polygons of higher order [@guardia2012].

Kürschák defined absolute values on arbitrary fields in 1913, and he constructed the completion [@kurschak1913]. Ostrowski answered questions of this paper in the same year [@ostrowski1913]. His long paper of 1935 has the general theory for all valuations, with the defect [@ostrowski1935]. The lemma of @sec:lext-krasner carries the name of Krasner, who studied the extensions of a complete field in a series of notes that began in 1946 [@krasner1946].

## Where it goes

Chapter 6 separates an extension in an unramified part with $e = 1$ and a totally ramified part with $f = 1$. It uses Krasner's lemma to show that a local field of characteristic $0$ has only finitely many extensions of each degree. Chapter 7 studies the group $\operatorname{Gal}(L_w/K_v)$ with its filtration, and Chapter 8 computes the different and the discriminant from the basis in @thm:lext-ef. In Chapter 12 a quadratic form over $\mathbb{Q}$ is studied over all completions of $\mathbb{Q}$.

The field $\mathbb{C}_p$ with the action of the Galois group of $\mathbb{Q}_p$ is the starting point of $p$-adic Hodge theory. T14 begins there.

## Other books

[@neukirch1999, Chapter II, Sections 4, 6, 8 and 9] has the extension of absolute values, Newton polygons and the Galois theory of places. [@serre1979, Chapter II] treats complete fields with a discrete valuation by modules. [@cassels1986, Chapters 6 to 9] has many computations with polygons and with factors over $\mathbb{Q}_p$. [@koblitz1984, Chapters III and IV] constructs $\mathbb{C}_p$ and uses Newton polygons for power series.

Mathlib has the extension of the absolute value as the spectral norm, Krasner's lemma, and the field $\mathbb{C}_p$ with the proof that it is algebraically closed [@mathlib2026]. The Newton polygon of a polynomial over a valued field is an open task for the Lean text of this handbook.
