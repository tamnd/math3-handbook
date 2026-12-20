---
title: Notes
---

## History

The problem of Pfaff asks how to write a $1$-form, or a system of them, with as few functions as possible, and when an equation $\theta = 0$ has integral manifolds of a given dimension. Jacobi and Clebsch studied it through systems of linear partial differential equations of the first order. Clebsch called such a system complete when the brackets of its operators are combinations of them, and in 1866 he showed how to integrate complete systems [@clebsch1866]. Deahna had already proved in 1840 that a system of total equations has integral manifolds under the condition of involutivity [@deahna1840] (@exr:frb-deahna1840).

Frobenius gave a complete treatment in 1877 [@frobenius1877], with the bilinear covariant of a $1$-form, which became $d\theta$. He proved the theorem now named after him and the normal forms of $1$-forms (@exr:frb-frobenius1877). Hawkins traces this work and its influence on Cartan's calculus of exterior forms [@hawkins2005]. Cartan began the theory of exterior differential systems in his papers on Pfaff systems [@cartan1899; @cartan1901], and built it on the version @eq:frb-differential-ideal. His book of 1945 collects it [@cartan1945].

Reeb founded the study of foliations in his thesis under Ehresmann, defended in 1948 and published in 1952 [@reeb1952]. It contains the foliation of $S^3$ of @sec:frb-foliations and the stability theorem of @exr:frb-reeb1952. Rashevsky in 1938 [@rashevsky1938] and Chow in 1939 [@chow1939] proved independently that brackets which span let curves tangent to a distribution join any two points.

## Where it goes

Chapter 12 uses the Frobenius theorem to find the connected subgroup of a Lie group with a given Lie algebra. The left-invariant fields with values in a subalgebra span an involutive distribution, and the leaf through the identity is the subgroup. G8 puts connections on vector bundles. A connection defines a distribution of horizontal planes, and its curvature measures the failure of these planes to be involutive. Contact structures, of which $\ker(dz - y \, dx)$ is the local model, are the subject of contact geometry in G16. The car of @sec:frb-holonomy is a first example of the control theory of C24, where Chow's theorem is the basic test of controllability.

## Other books

[@lee2013, Chapter 19] is the closest source. It proves the local Frobenius theorem with commuting frames, and the global theorem with the leaves. [@arnold1989, Appendix 4] treats contact structures and the problem of Pfaff with the geometry of mechanics in view. Mathlib has the Lie bracket of vector fields on a normed space as `VectorField.lieBracket`, with its Leibniz identity (@exr:frb-lean), and the bracket on manifolds as `VectorField.mlieBracket` [@mathlib2026]. It does not yet have distributions, foliations or the Frobenius theorem.
