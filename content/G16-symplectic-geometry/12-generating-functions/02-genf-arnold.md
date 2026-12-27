---
title: Arnold's conjecture
---

A function on a closed manifold has critical points for topological reasons. A Hamiltonian map comes from functions. Arnold asked in 1965 if it inherits their critical points as fixed points [@arnold1965]. This section states the conjecture in its strong and weak forms and says what is known.

## Which fixed points we count

Let $(M, \omega)$ be a closed connected symplectic manifold and $\varphi = \varphi_H \in \operatorname{Ham}(M)$. If $H$ does not depend on $t$, then each critical point of $H$ is a constant orbit, so it is fixed by $\varphi$. Its orbit is a loop that is a single point. The conjecture concerns the fixed points whose orbits resemble these.

::: definition def:genf-nondegenerate (Contractible and nondegenerate fixed points) {lean="none: Mathlib has no Hamiltonian flows on manifolds"}
Let $\varphi = \varphi_H$, and let $z$ be a fixed point of $\varphi$.

1. The point $z$ is *contractible* for $H$ if the loop $t \mapsto \varphi_H^t(z)$, $0 \le t \le 1$, is contractible in $M$.
2. The point $z$ is a **nondegenerate fixed point** if the linear map $d\varphi_z - 1$ of $T_zM$ is invertible, that is, if $1$ is not an eigenvalue of $d\varphi_z$. The map $\varphi$ is *nondegenerate* if all its contractible fixed points are.
:::

A nondegenerate fixed point is isolated, by the inverse function theorem for $w \mapsto \varphi(w) - w$ in a chart. So a nondegenerate map of a closed manifold has finitely many contractible fixed points. (The limit of a sequence of them would be a contractible fixed point that is not isolated.) On $T^{2n}$ the word contractible does not depend on $H$, by @prop:genf-lift below.

For the flow of a small function that does not depend on $t$, a fixed point $z$ is a critical point of $H$. The flow has the linear part $d\varphi_z = e^{A}$, where $A$ is the derivative of the field $X_H$ at $z$. In canonical coordinates $A$ is an invertible matrix times the matrix of the second derivatives of $H$. If $A$ is small, then $e^A - 1$ is invertible exactly if $A$ is. So $z$ is nondegenerate as a fixed point exactly if it is nondegenerate as a critical point.

## Two strong forms

Let $\operatorname{crit}(M)$ be the least number of critical points of a smooth function on $M$. A *Morse function* is a function with only nondegenerate critical points, that is, with invertible matrices of second derivatives. Let $\operatorname{crit}^*(M)$ be the least number of critical points of a Morse function on $M$. The **Arnold conjecture** has two strong forms:

- (A) each $\varphi \in \operatorname{Ham}(M)$ has at least $\operatorname{crit}(M)$ fixed points;
- (B) each nondegenerate $\varphi \in \operatorname{Ham}(M)$ has at least $\operatorname{crit}^*(M)$ fixed points.

Form (A) is what Arnold's note asks. For a small motion both are true by @thm:lagr-small-fixed-points. The question is what remains for a large one.

The numbers $\operatorname{crit}(M)$ and $\operatorname{crit}^*(M)$ are hard to compute. Cohomology gives lower bounds for them, and these bounds lead to two weaker forms. We fix a field $F$ of coefficients.

::: definition def:genf-cup-length (Cup length) {lean="none: Mathlib has no cup product in singular cohomology"}
Let $X$ be a nonempty space. The **cup length** $\operatorname{cl}(X; F)$ is the largest number $l$ for which there are classes $\alpha_1, \dots, \alpha_l$ of positive degree in $H^*(X; F)$ with $\alpha_1 \smile \dots \smile \alpha_l \ne 0$. It is $0$ if there is no class of positive degree except zero, and $\infty$ if there is no largest number.
:::

The number depends on the field. For the real projective plane it is $2$ over $\mathbb{F}_2$ and $0$ over $\mathbb{Q}$. Some authors count one more, so that the number of a point is $1$. Then the bound below has no added $1$.

A function on a closed connected manifold has at least $\operatorname{cl}(M; F) + 1$ critical points. This is a theorem of Lusternik and Schnirelmann, and @rem:genf-compact proves it for $F = \mathbb{F}_2$. A Morse function has at least $\sum_i \dim H^i(M; F)$ critical points, by the inequalities of Morse. The proof for $T^m$ is in @sec:genf-morse. So the weaker forms of the conjecture ask for

- (a) at least $\operatorname{cl}(M; F) + 1$ fixed points for each $\varphi$;
- (b) at least $\sum_i \dim H^i(M; F)$ fixed points for each nondegenerate $\varphi$.

::: example ex:genf-four-numbers (The numbers of the torus and of the sphere)
For $T^{2n}$ the product of the $2n$ classes of degree $1$ is not zero (@prop:cup-tn), and there is no class of degree larger than $2n$. So $\operatorname{cl}(T^{2n}; F) = 2n$. The dimensions of the cohomology groups are the numbers $\binom{2n}{i}$, and their sum is $4^n$. So (a) asks for $2n + 1$ points and (b) for $4^n$ points. The function $\sum_j(\cos 2\pi x_j + \cos 2\pi y_j)$ is a Morse function with $4^n$ critical points. Hence $\operatorname{crit}^*(T^{2n}) = 4^n$, and the forms (B) and (b) agree.

For $S^2$ the cup length is $1$ and the sum of the dimensions is $2$. The height function has two critical points. So all four forms ask for two fixed points on $S^2$. A rotation has exactly two.
:::

## What is known

This chapter proves (a) and (b) for the torus. For other manifolds the best general theorem is the form (b) over $\mathbb{Q}$.

::: theorem thm:genf-arnold-betti (The bound by rational Betti numbers) {lean="none: Mathlib has no symplectic manifolds"}
Let $(M, \omega)$ be a closed symplectic manifold, and let $\varphi \in \operatorname{Ham}(M)$ be such that all contractible fixed points of $\varphi$ are nondegenerate. Then their number is at least $\sum_i \dim H^i(M; \mathbb{Q})$.
:::

We state this theorem and do not prove it. Fukaya and Ono [@fukayaono1999] and Liu and Tian [@liutian1998] proved it by counting holomorphic curves in a generalized sense. Both parts of the hypothesis matter. For degenerate maps the theorem says nothing, and the rational numbers do not see torsion in the cohomology.

For the forms that concern all maps, less is known. The form (a) with $F = \mathbb{F}_2$ is a theorem of Floer if $\pi_2(M) = 0$ [@floer1989b]. In the same case Rudyak and Oprea completed the proof of the strong form (A) [@rudyakoprea1999]. The torus belongs to this case.

The strong forms in general are another matter. As of December 2026, several preprints claim counterexamples, and none of them has been refereed.

| Preprint | The claim |
| --- | --- |
| OpenAI, September 23, 2026 [@openai2026ce] | a nondegenerate map of a closed manifold of dimension $12$ with fewer than $\operatorname{crit}^*(M)$ fixed points, against (B) |
| OpenAI, September 23, 2026 [@openai2026cf] | a map of the complex quadric of dimension $3$ with exactly three fixed points, where $\operatorname{crit}(M) = 4$ and $\operatorname{cl}(M; \mathbb{Q}) = 3$, against (A) and (a) |
| Jiao, September 27, 2026 [@jiao2026] | a map of $S^2 \times S^2$ with two fixed points, where the cup length is $2$, against (A) and (a) |
| Blakey and Krutowski, November 6, 2026 [@blakeykrutowski2026] | degenerate maps of flag varieties with fewer than $\operatorname{crit}(M)$ fixed points, against (A) |

The table reports claims and not theorems. None of them touches @thm:genf-arnold-betti, and none of them touches the torus. For manifolds with $\pi_2(M) = 0$ the form (A) is a theorem, and $S^2 \times S^2$, the quadric and the flag varieties contain many spheres.

::: check chk:genf-arnold
1. Compute the cup length and the sum of the Betti numbers of $S^2 \times T^2$ over $\mathbb{Q}$. Which numbers of fixed points do (a) and (b) ask for?
2. The identity of $M$ is in $\operatorname{Ham}(M)$. Is it nondegenerate? Why does @thm:genf-arnold-betti not apply to it?
3. Give a map of $T^2$ in $\operatorname{Ham}(T^2)$ with a fixed point that is not contractible.
:::
