---
title: "Monotone operators and proximal maps"
---

Let $A(x_1, x_2) = (-x_2, x_1)$ be the rotation of the plane by a right angle. Its only zero is $0$. The explicit step $x \mapsto x - \lambda A x$ moves each point away from $0$, and the implicit step, which solves $y + \lambda A y = x$, moves it toward $0$ (@fig:mxmn-spiral). The map $A$ is not a gradient, and no convex function is in sight. So the second step works for another reason.

::: figure fig:mxmn-spiral {fig=c17-mxmn-spiral width=0.7}
Ten explicit steps $x_k = x_{k-1} - \lambda A x_{k-1}$ (coloured) and ten implicit steps $x_k + \lambda A x_k = x_{k-1}$ (black) for the rotation $A$, with $\lambda = 0.5$ and $x_0 = (1, 0)$. The first sequence spirals out to the norm $1.25^5 = 3.05$, and the second spirals in to the norm $1.25^{-5} = 0.33$.
:::

The reason is monotonicity: $\langle A x - A y, x - y \rangle \ge 0$. This chapter studies monotone operators on a [[hilbert-space|Hilbert space]]. Those with no room for a larger monotone graph are the maximally monotone ones, and for them the implicit step is defined everywhere and never increases distances. The [[subdifferential|subdifferentials]] of the functions in $\Gamma_0(H)$ are examples, and their implicit steps are the [[proximal-operator|proximal maps]] of C4. We prove that sums are maximal under a condition on the domains, and solve nonlinear boundary problems on a reflexive space. Then we prove weak convergence for the methods of proximal points, of forward and backward steps and of Douglas and Rachford. The chapter ends with the flow $u' + A u \ni 0$, the limit of the implicit steps as the step size tends to $0$.

The programs are in `examples/C17/splitting/`.

## Goals

After this chapter you can:

- decide whether an operator is monotone or maximally monotone, and use the Fitzpatrick function and Minty's theorem;
- compute resolvents and Yosida approximations, and use the correspondence with firmly nonexpansive maps;
- prove that $\partial f$ is maximally monotone for $f \in \Gamma_0(H)$, and recover $f$ from $\partial f$;
- decide when a sum of maximally monotone operators is maximal, and solve variational inequalities;
- solve equations $A u = h$ for monotone and coercive $A$ on a reflexive space;
- prove weak convergence of fixed point iterations and of splitting methods with Fejér monotonicity and Opial's lemma;
- build the flow of a maximally monotone operator, and bound the decrease of $f$ along the flow of $\partial f$.

## Prerequisites

From Chapter 2 you need the class $\Gamma_0(X)$ (@def:lcvf-gamma-zero), affine minorants (@thm:lcvf-affine), continuity on a Banach space (@thm:lcvf-core), weak lower semicontinuity (@prop:lcvf-weak-lsc) and the existence of minimizers (@cor:lcvf-minimizer). From Chapter 3 you need subdifferentials (@def:cvsd-subdifferential) and dense subgradients (@cor:cvsd-dense-domain). From Chapter 4 you need the Fenchel-Rockafellar theorem (@thm:frdl-fenchel-rockafellar). From N7 you need the theorem of Riesz and Fréchet (@thm:hilb-riesz-frechet), orthonormal bases (@thm:hilb-separable), weak convergence (@prop:wtop-bounded, @thm:wtop-mazur, @thm:wtop-reflexive-ball) and Brouwer's theorem (@lem:fred-brouwer-convex). From N6 you need the fundamental theorem of calculus for the Lebesgue integral (@thm:ldiff-ftc). C4 treats proximal maps in $\mathbb{R}^n$ (@def:prox-operator, @def:prox-firmly-nonexpansive, @def:prox-moreau-envelope).

All vector spaces are real. In this chapter $H$ is a real Hilbert space with the inner product $\langle \cdot, \cdot \rangle$ and the norm $\lVert \cdot \rVert$. It need not be separable. We write $x_n \rightharpoonup x$ for weak convergence, and $P_C$ for the projection onto a nonempty closed convex set $C$ (@thm:lsp-projection). A Hilbert space is reflexive (@sec:refl-reflexive), so bounded sequences in $H$ have weakly convergent subsequences by @thm:wtop-reflexive-ball.
