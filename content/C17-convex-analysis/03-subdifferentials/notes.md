---
title: Notes
---

## History

Brøndsted and Rockafellar published in 1965 a paper with the title "On the subdifferentiability of convex functions" [@brondstedrockafellar1965]. Rockafellar says in 1966 that the approximate subgradients $\partial_\varepsilon f(x)$ come from that paper [@rockafellar1966]. He restates its lemma on a Banach space: from $x^* \in \partial_\varepsilon f(x)$ and $\lambda > 0$ it gives a pair $(\bar x, \bar x^*)$ with $\bar x^* \in \partial f(\bar x)$, $\|x - \bar x\| \le \lambda$ and $\|x^* - \bar x^*\| \le \varepsilon/\lambda$. With $\lambda = \sqrt{\varepsilon}$ this is @thm:cvsd-brondsted-rockafellar.

In the same paper of 1966 Rockafellar characterizes subdifferentials [@rockafellar1966]. A relation lies in the subdifferential of a proper convex function if and only if it is cyclically monotone. On a Banach space, the subdifferentials of the lower semicontinuous proper convex functions are exactly the maximal cyclically monotone relations. The subdifferential determines the function up to an additive constant. For these two statements the proof of 1966 had a gap, and Rockafellar gave a complete proof in 1970 [@rockafellar1970b]. He remarks that in one dimension each monotone relation is cyclically monotone, and that this fails in $\mathbb{R}^n$ for $n > 1$.

Asplund opened his paper of 1968 with the fact that a continuous convex function of one real variable is differentiable outside a countable set [@asplund1968]. He called a Banach space a strong differentiability space when each continuous convex function has a Fréchet derivative on a dense $G_\delta$ subset of its domain of continuity. With the Gâteaux derivative in place of the Fréchet derivative, he called it a weak differentiability space. The first class now carries his name, as in @def:cvsd-asplund-space. His Theorem 1 says that each Banach space with a separable dual is a strong differentiability space. Asplund calls the smoothness theorem of Mazur the first result of this kind [@mazur1933], and he reads it as the statement that each separable Banach space is a weak differentiability space. By his account, Phelps showed that $\ell^1$ is not a strong differentiability space. @ex:cvsd-ell-one shows this with the norm.

Ekeland published in 1974 a paper of 30 pages with the title "On the variational principle" [@ekeland1974]. Hiriart-Urruty and Phelps published in 1993 a paper with the title "Subdifferential calculus using $\epsilon$-subdifferentials" [@hiriarturrutyphelps1993].

## Where it goes

Chapter 4 finds dual solutions as subgradients of a value function, and it writes the optimal pairs of Fenchel-Rockafellar duality with subdifferentials. Chapter 5 proves on a Hilbert space that $\partial f$ is maximally monotone. There, the proximal operator is the resolvent of $\partial f$. Chapter 6 defines subdifferentials for functions that are not convex, with a sum rule and an extremal principle. In $\mathbb{R}^n$, C4 defines subgradients in @def:cvxf-subgradient, and its Chapter 10 builds proximal methods on them.

## Other books

Yost's paper of 19 pages is a first introduction to Asplund spaces, and its Theorem 6 lists seven equivalent conditions [@yost1993]. Phelps's lecture notes treat convex functions, monotone operators and differentiability on Banach spaces [@phelps1993]. Zălinescu treats convex analysis in general vector spaces [@zalinescu2002]. Borwein and Vanderwerff collect constructions, characterizations and counterexamples for convex functions, with many examples in Banach spaces [@borweinvanderwerff2010].
