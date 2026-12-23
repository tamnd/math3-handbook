---
title: Disjoint systems
---

Two systems always have at least one joining, the product (@def:orn-joining). For some pairs there is no other.

::: definition def:edc-disjoint (Disjoint systems)
Two systems $(X, \mathcal{B}, \mu, T)$ and $(Y, \mathcal{C}, \nu, S)$ are **disjoint systems** if $\mu \times \nu$ is their only joining.
:::

In this section $Y$ need not be a factor of $X$, the maps need not be invertible, and the spaces need not be standard.

::: theorem thm:edc-disjoint (Two cases of disjoint systems)
1. The identity of a probability space is disjoint from each ergodic system.
2. A system with discrete spectrum is disjoint from each weakly mixing system.
:::

::: proof
Let $\lambda$ be a joining. For $f \in L^2(\mu)$ the map $g \mapsto \int \overline{f(x)} \, g(y) \, d\lambda$ is a bounded linear functional on $L^2(\nu)$ with a norm of at most $\lVert f \rVert$, since the projections of $\lambda$ are $\mu$ and $\nu$. So there is one $Pf \in L^2(\nu)$ with
$$ \int f(x) \, \overline{g(y)} \, d\lambda(x, y) = \int (Pf) \, \overline{g} \, d\nu \qquad \text{for all } g \in L^2(\nu) . $$ {#eq:edc-coupling-operator}
The map $P$ is linear with $\lVert Pf \rVert \le \lVert f \rVert$, and $\int Pf \, d\nu = \int f \, d\mu$ by $g = 1$. Since $T \times S$ keeps $\lambda$, we have $\langle P U_T f, U_S g \rangle = \langle Pf, g \rangle$, that is, $U_S^* P U_T = P$.

*Eigenfunctions go to eigenfunctions.* Let $U_T f = af$ with $\lvert a \rvert = 1$. Then $a U_S^* Pf = Pf$. The operator $a U_S^*$ is the adjoint of the contraction $\overline{a} U_S$. By @lem:bkh-fixed also $\overline{a} U_S Pf = Pf$, so $U_S Pf = a Pf$.

*The function $Pf$ is constant.* In part 1 each $f \in L^2(\mu)$ has $U_T f = f$. So $Pf$ is invariant, and it is constant since $S$ is ergodic. In part 2 let $f$ be an eigenfunction of $T$. Then $Pf$ is $0$ or an eigenfunction of $S$. So it is constant by @thm:wmx-eigenfunctions. In both cases $Pf = \int f \, d\mu$. This equation is linear and continuous in $f$. The eigenfunctions span a dense subspace in part 2, so it holds for all $f \in L^2(\mu)$.

With $f = 1_A$ and $g = 1_C$ we get $\lambda(A \times C) = \mu(A) \nu(C)$ for all $A \in \mathcal{B}$ and $C \in \mathcal{C}$. So $\lambda = \mu \times \nu$.
:::

::: example ex:edc-rotation-joinings (All joinings of a rotation with itself)
Let $R$ be an irrational rotation of the circle, and let $\lambda$ be a joining of $R$ with itself. The map $(x, x') \mapsto (x, x' - x)$ carries $R \times R$ to $R \times \mathrm{id}$. It carries $\lambda$ to a joining of $R$ with the identity on $(\mathbb{T}, P)$, where $P$ is the law of $x' - x$. By part 1 of the theorem this is $m \times P$. So $\lambda = \int \lambda_c \, dP(c)$, where $\lambda_c$ is the law of $(x, x + c)$ for uniform $x$. The measure $\lambda_c$ lives on one line of slope $1$ (@fig:edc-disjoint). It is ergodic, since it is a copy of $R$. The product is the case $P = m$. It is not ergodic.
:::

::: figure fig:edc-disjoint {fig=n16-edc-disjoint width=0.95 panels=2}
Left: joinings of an irrational rotation with itself. Each line of slope $1$ carries an ergodic joining $\lambda_c$, and each joining is a mean of these. Right: a joining of the rotation with a weakly mixing map. There is only the product.
:::

Entropy gives a third case. A system of entropy $0$ is disjoint from each K-automorphism (@def:orn-k). For a proof see de la Rue [@delarue2006, Theorem 3.6]; @exr:edc-zero-entropy treats Bernoulli shifts. Two disjoint systems have no common factor except the point (@exr:edc-common-factor). The converse is false [@delarue2006, Proposition 3.4].

::: check chk:edc-joinings
1. Is an irrational rotation disjoint from the doubling map?
2. Are the cycles of the lengths $2$ and $3$, with equal weights, disjoint? Are the cycles of the lengths $2$ and $4$?
3. Where does the proof of part 2 fail for two copies of one irrational rotation?
:::
