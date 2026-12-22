---
title: Notes
---

## History

Hermann Grassmann calculated with products of vectors in spaces of any dimension in his book of 1844 [@grassmann1844]. Julius Plücker described a line in space by six coordinates with one quadratic equation, and he built a geometry whose elements are lines [@plucker1865]. Felix Klein, his student, studied in 1870 the families of lines that are given by equations of degree one and two in these coordinates [@klein1870]. Hermann Schubert's book of 1879 calculates with geometric conditions by sums and products [@schubert1879].

The theorem of Steven Kleiman in part 1 of @thm:grsm-schubert is from 1974 [@kleiman1974]. It needs characteristic $0$. Ravi Vakil proved a replacement for Schubert varieties in positive characteristic [@vakil2006].

## Where it goes

Chapter 11 starts from @thm:grsm-lines-surfaces: it takes one line of a smooth cubic surface and finds the others. Over the real numbers the Grassmannian is a smooth manifold, and G4 constructs it with the same charts (@def:smf-grassmannian). A11 uses Grassmannians and flag varieties to study algebraic groups. A30 has a chapter on total positivity and Grassmannians, and G38 starts with Schubert calculus on all Grassmannians.

For schemes one defines a Grassmannian by the families of subspaces over every base, and the point $W$ is a family over one point. The union of all $W$ over $\mathrm{Gr}(r, n)$ is then a vector bundle, the tautological bundle.

In Mathlib [@mathlib2026] the wedge $w_1 \wedge \dots \wedge w_r$ is `exteriorPower.ιMulti`. The structure `Module.Grassmannian` has another convention. For a field $K$, its elements for a number $m$ and a vector space $V$ are the subspaces $W \subseteq V$ for which the *quotient* $V/W$ has dimension $m$. So our set $\mathrm{Gr}(r, n)$ is its Grassmannian for $V = K^n$ and $m = n - r$. The file has no charts and no Plücker embedding yet. We found no form of @thm:grsm-four-lines in Mathlib.

## Other books

Harris treats Grassmannians in Lecture 6 and the dimension of varieties of linear subspaces in Lecture 12 [@harris1992]. Shafarevich has the Grassmannian in Chapter I, Section 4, and the lines on surfaces in Section 6 [@shafarevich2013]. The article of Kleiman and Laksov is a short introduction to Schubert calculus in all Grassmannians [@kleimanlaksov1972]. Eisenbud and Harris begin with the lines of $\mathbb{P}^3$ in Chapter 3, and they prove the rules of the calculation with intersection theory [@eisenbudharris2016].
