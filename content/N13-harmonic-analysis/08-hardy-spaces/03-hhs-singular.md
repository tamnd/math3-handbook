---
title: Singular integrals again
---

A Calderón-Zygmund operator maps $L^1$ only to weak $L^1$. On $H^1$ the bound is strong.

::: theorem thm:hhs-singular ($H^1$ to $L^1$) {lean="none: new; Mathlib has no singular integrals and no Hardy spaces"}
Let $T$ be a linear operator on $L^2(\mathbb{R}^n)$ with $\lVert Tf \rVert_2 \le A \lVert f \rVert_2$, and with a kernel $K$ off the diagonal that satisfies Hörmander's condition with the same constant $A$. For $f \in H^1(\mathbb{R}^n)$ let $Tf$ be the value of the extension of $T$ to $L^1(\mathbb{R}^n)$ (@thm:hcz-weak). Then
$$ \lVert Tf \rVert_1 \le C_n \, A \, \lVert f \rVert_{H^1} , \qquad C_n = 1 + (2 \sqrt n)^{n/2} . $$ {#eq:hhs-singular}
:::

By @eq:hcz-kernel-hormander the theorem holds for each Calderón-Zygmund operator, in particular for $H$ and for the Riesz transforms $R_j$. For an atom we use the bound on $L^2$ near its cube, and $\int a = 0$ far from it. A second step goes from atoms to sums.

::: proof
*Atoms.* Let $a$ be an atom on the closed cube $Q$ with the center $z$. Then $\lVert a \rVert_2 \le |Q|^{-1/2}$. By the Cauchy-Schwarz inequality $\int_{Q^*} |Ta| \, dx \le |Q^*|^{1/2} \, A \, \lVert a \rVert_2 \le (2 \sqrt n)^{n/2} A$.

Let $x \notin Q^*$ and $y \in Q$. Then $|x - z| > \sqrt n \, \ell(Q) \ge 2 |y - z|$. For almost every such $x$ @eq:hcz-off-diagonal gives $Ta(x) = \int_Q K(x, y) a(y) \, dy$. As $\int a = 0$, we may subtract $K(x, z)$ from $K(x, y)$. So by Tonelli's theorem and @eq:hcz-hormander
$$ \int_{\mathbb{R}^n \setminus Q^*} |Ta| \, dx \le \int_Q |a(y)| \int_{|x - z| > 2|y - z|} |K(x, y) - K(x, z)| \, dx \, dy \le A \, \lVert a \rVert_1 \le A . $$
Together $\lVert Ta \rVert_1 \le C_n A$ for each atom.

*Sums.* Let $f = \sum_j c_j a_j$ be an atomic decomposition, and let $f_m$ be the sum of the first $m$ terms. Then $f_m \to f$ in $L^1$, so $Tf_m \to Tf$ in measure by @lem:hcz-extension. On the other hand $Tf_m = \sum_{j \le m} c_j Ta_j$, and this converges in $L^1$ to a function $g$ with $\lVert g \rVert_1 \le C_n A \sum_j |c_j|$. Limits in measure are unique, so $Tf = g$. Take the infimum over all decompositions.
:::

## Why a bound on atoms is not enough

Let $T$ be linear on the finite linear combinations of atoms, with $\lVert Ta \rVert_1 \le 1$ for all atoms $a$. If $f = \sum_j c_j a_j$ is a finite sum, then $\lVert Tf \rVert_1 \le \sum_j |c_j|$. But $\lVert f \rVert_{H^1}$ is an infimum over infinite sums too, and the infimum over the finite sums can be much larger. Bownik gave an example [@bownik2005]: a linear functional on a dense subspace of $H^1$ that is bounded on all atoms by one constant, but has no bounded extension to $H^1$. So one needs a second fact that gives $T \big( \sum_j c_j a_j \big) = \sum_j c_j T a_j$ for infinite sums. For singular integrals this fact is the weak bound on $L^1$. The bound on $L^2$ is not enough, because $f_m$ need not converge in $L^2$.

::: check chk:hhs-singular
1. Where does the proof use $\int a = 0$?
2. Apply @thm:hhs-singular to the identity. What does it say?
3. Let $f \in H^1(\mathbb{R})$. Why is $\int_{|x| > R} |Hf| \, dx$ small for large $R$, but not in general of the size $\frac1R$?
:::
