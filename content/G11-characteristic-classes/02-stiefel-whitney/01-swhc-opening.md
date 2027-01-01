---
title: Can the Möbius band be a sum?
---

Take a real line bundle $L$ over a space $X$, with a metric, and a loop $\omega \colon S^1 \to X$. Pick a unit vector in the fibre over the start of the loop, and carry it along the loop in a continuous way. At the end the vector is back in the first fibre, so it is either the vector of the start or its negative. In the second case the line *turns over* along the loop. @fig:swhc-turning shows this for the Möbius band.

::: figure fig:swhc-turning {fig=g11-swhc-turning width=0.9}
A loop $\omega$ in a surface and a line bundle along it. A unit vector $v$ at the start is carried once round the loop. It comes back as $-v$, so the line turns over along $\omega$. Along the loop the bundle is a Möbius band.
:::

The answer does not depend on the choices. A homotopy of loops does not change it, and it adds up along products of loops. So it is a homomorphism $\pi_1(X, x_0) \to \mathbb{Z}/2$ for a path-connected $X$, and by @prop:coh-h1-hom it is a class in $H^1(X; \mathbb{Z}/2)$. This class is the first *Stiefel-Whitney class* of $L$. Section 2.7 proves that it determines the line bundle.

Now ask a question that looks simple. The Möbius band $M$ over $S^1$ has a nonzero class. Is $M$ a sum of two bundles, or a summand of a trivial bundle? It is a summand, since $M \oplus M$ is trivial. Section 2.5 shows this: $T\mathbb{R}P^1 \oplus \varepsilon^1 \cong \gamma \oplus \gamma$, and $T\mathbb{R}P^1$ is trivial. So the class of a sum must be a sum or a product of classes in some way, and two nonzero classes can cancel.

A bundle of rank $2$ over $\mathbb{R}P^2$ can have more. Its first class lives in $H^1(\mathbb{R}P^2; \mathbb{Z}/2) = \mathbb{Z}/2$, and a second class can live in $H^2(\mathbb{R}P^2; \mathbb{Z}/2) = \mathbb{Z}/2$. The tangent bundle has a second class that is not $0$, and this is the reason that each vector field on $\mathbb{R}P^2$ has a zero. The chapter builds one class $w_i(E) \in H^i(X; \mathbb{Z}/2)$ in each degree for each real bundle $E$. They are the *Stiefel-Whitney classes*. Their sum $w(E) = 1 + w_1(E) + w_2(E) + \cdots$ obeys the rule $w(E \oplus F) = w(E) \, w(F)$.

The rule answers questions on manifolds. For $\mathbb{R}P^n$ the classes are polynomials in one class $a$ of degree $1$, and Section 2.5 proves that $w(T\mathbb{R}P^n) = (1 + a)^{n+1}$. The binomial coefficients modulo $2$ then decide whether $\mathbb{R}P^n$ is parallelizable, whether it immerses in a given $\mathbb{R}^{N}$, and whether it is the boundary of a compact manifold. The answers are as follows. It is parallelizable only if $n + 1$ is a power of $2$. It does not immerse in $\mathbb{R}^{2n-2}$ when $n$ is a power of $2$. It is not a boundary when $n$ is even.

In this chapter, $H^*(X)$ means the singular cohomology $H^*(X; \mathbb{Z}/2)$, unless the text names another ring. All bundles are real bundles. We write $\operatorname{Gr}_k$ for $\operatorname{Gr}_k(\mathbb{R}^\infty)$ with the universal bundle $\gamma_k$, and $\gamma = \gamma_1$ for the tautological line bundle over $\mathbb{R}P^\infty = \operatorname{Gr}_1$. Section 2.3 proves that $H^*(\mathbb{R}P^\infty) = \mathbb{Z}/2[a]$ with $a$ of degree $1$.

::: check chk:swhc-opening

1. Let $L$ be the trivial line bundle over $X$. Along which loops does $L$ turn over?
2. The loop $\omega$ goes twice round the circle of the Möbius band. Does the band turn over along $\omega$?
3. Over $S^1$, let $u = w_1(M) \neq 0$. Use the rule $w(E \oplus F) = w(E) \, w(F)$ and $H^2(S^1) = 0$ to compute $w(M \oplus M)$. Does the answer agree with the fact that $M \oplus M$ is trivial?
:::
