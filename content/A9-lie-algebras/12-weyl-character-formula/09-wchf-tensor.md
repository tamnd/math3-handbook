---
title: Tensor products
---

By Weyl's theorem $L(\lambda) \otimes L(\mu)$ is a direct sum of modules $L(\tau)$. Which $\tau$ occur, and how often? For $\mathfrak{sl}_2$ the Clebsch-Gordan formula @eq:sltw-clebsch-gordan answers this. We now treat the general case with characters.

## Reading off the summands

Let $V$ be a module of finite dimension, and let $n_\tau$ be the number of the summands $L(\tau)$ in a decomposition of $V$. By the character formula
$$ A_\rho \cdot \operatorname{ch} V = \sum_{\tau \in \Lambda^+} n_\tau A_{\tau + \rho} . $$ {#eq:wchf-decompose}
Each $A_{\tau + \rho}$ contains exactly one strictly dominant weight, $\tau + \rho$. So $n_\tau$ is the coefficient of $e^{\tau + \rho}$ in $A_\rho \cdot \operatorname{ch} V$. For a tensor product we can say more.

::: lemma lem:wchf-tensor (A character times an alternating sum) {lean="none: needs the Weyl character formula and alternating sums, which Mathlib does not have"}
Let $V$ be a module of finite dimension and $\mu \in \Lambda^+$. Then
$$ \operatorname{ch} V \cdot A_{\mu + \rho} = \sum_{\nu} (\dim V_\nu)\, A_{\mu + \rho + \nu} , $$
where the sum is over the weights $\nu$ of $V$.
:::

::: proof
For each $w \in W$ we have $\operatorname{ch} V = \sum_\nu (\dim V_\nu)e^{w\nu}$, because $w$ fixes $\operatorname{ch} V$. So the left side is $\sum_w \varepsilon(w)\sum_\nu (\dim V_\nu)e^{w\nu}e^{w(\mu + \rho)}$. Exchange the two sums.
:::

Take $V = L(\lambda)$. By @thm:wchf-character-formula the left side is $A_\rho \cdot \operatorname{ch}(L(\lambda) \otimes L(\mu))$. So the summands of the tensor product come from the points $\mu + \rho + \nu$, where $\nu$ runs through the weights of $L(\lambda)$ with multiplicity:

- If the point lies on a mirror, that is, $(\mu + \rho + \nu, \alpha) = 0$ for a root $\alpha$, then $A_{\mu + \rho + \nu} = 0$, and it gives nothing.
- Otherwise there is one $w \in W$ such that $w(\mu + \rho + \nu)$ is strictly dominant. The point adds $\varepsilon(w)$ to the count of $L(w(\mu + \rho + \nu) - \rho)$.

If all points $\mu + \nu$ are dominant, then no correction is needed, and the summands are the $L(\mu + \nu)$.

::: example ex:wchf-clebsch-gordan (The Clebsch-Gordan formula)
For $\mathfrak{sl}_2$ let $m \geq n \geq 0$. The weights of $V(n)$ are $\nu = n, n - 2, \dots, -n$. All $m + \nu$ are $\geq 0$. So $V(n) \otimes V(m) \cong V(m + n) \oplus V(m + n - 2) \oplus \dots \oplus V(m - n)$. This is @thm:sltw-clebsch-gordan again.
:::

## Small products for $\mathfrak{sl}_3$

::: proposition prop:wchf-tensor-sl3 (Two tensor products) {lean="none: a computation of characters of modules of sl3; needs the Weyl character formula, which Mathlib does not have"}
For $\mathfrak{sl}_3$,
$$ \mathbb{C}^3 \otimes \mathbb{C}^3 \cong L(2, 0) \oplus L(0, 1), \qquad \mathbb{C}^3 \otimes (\mathbb{C}^3)^* \cong L(1, 1) \oplus L(0, 0) . $$
The dimensions are $9 = 6 + 3$ and $9 = 8 + 1$.
:::

::: proof
The weights of $\mathbb{C}^3 = L(1, 0)$ are $(1, 0)$, $(-1, 1)$ and $(0, -1)$, each once. Here $(\mathbb{C}^3)^* = L(0, 1)$ and $\rho = (1, 1)$.

For $\mu = (1, 0)$ the points $\mu + \rho + \nu$ are $(3, 1)$, $(1, 2)$ and $(2, 0)$. The last one lies on a mirror. The first two are strictly dominant, and minus $\rho$ they are $(2, 0)$ and $(0, 1)$.

For $\mu = (0, 1)$ the points are $(2, 2)$, $(0, 3)$ and $(1, 1)$. The second one lies on a mirror. The others give $(1, 1)$ and $(0, 0)$.
:::

The first decomposition is the splitting of the tensors into symmetric and skew ones, $\mathbb{C}^3 \otimes \mathbb{C}^3 \cong S^2\mathbb{C}^3 \oplus \Lambda^2\mathbb{C}^3$ (@fig:wchf-tensor-sl3). The second one is the splitting of the $3 \times 3$ matrices into those of trace $0$ and the multiples of the identity.

::: figure fig:wchf-tensor-sl3 {fig=a9-wchf-tensor-sl3 width=0.98}
The weights of $\mathbb{C}^3 \otimes \mathbb{C}^3$ on the left, with the multiplicities $1$ and $2$. They split into the six weights of the symmetric square $L(2, 0)$ and the three weights of the exterior square $L(0, 1)$.
:::

::: example ex:wchf-tensor-adjoint (A product with a correction)
Let $\lambda = (1, 1)$ and $\mu = (1, 0)$. The weights of $L(1, 1)$ are the six roots $\pm(2, -1)$, $\pm(-1, 2)$, $\pm(1, 1)$ once, and $0$ twice. We add them to $\mu + \rho = (2, 1)$.

- The roots $(1, 1)$ and $(-1, 2)$ give the strictly dominant points $(3, 2)$ and $(1, 3)$, that is, $L(2, 1)$ and $L(0, 2)$.
- The roots $(2, -1)$, $(-2, 1)$ and $(-1, -1)$ give $(4, 0)$, $(0, 2)$ and $(1, 0)$, which lie on mirrors.
- The weight $0$ gives $(2, 1)$ twice, that is, $L(1, 0)$ twice.
- The root $(1, -2)$ gives $(3, -1)$. The reflection $s_2$ sends it to $(2, 1)$. So it adds $-1$ to the count of $L(1, 0)$.

So $L(1, 1) \otimes L(1, 0) \cong L(2, 1) \oplus L(0, 2) \oplus L(1, 0)$, and $8 \cdot 3 = 15 + 6 + 3$.
:::

The function `Decompose` of `examples/A9/characters` uses @eq:wchf-decompose. It gives, for example, $L(1, 1) \otimes L(1, 1) \cong L(2, 2) \oplus L(3, 0) \oplus L(0, 3) \oplus 2L(1, 1) \oplus L(0, 0)$ for $\mathfrak{sl}_3$, where $2L(1, 1)$ means two copies. For $G_2$ it gives $L(1, 0) \otimes L(1, 0) \cong L(2, 0) \oplus L(0, 1) \oplus L(1, 0) \oplus L(0, 0)$, with $49 = 27 + 14 + 7 + 1$.

::: check chk:wchf-tensor
1. Decompose $L(2, 0) \otimes L(1, 0)$ for $\mathfrak{sl}_3$ with the weights of $L(1, 0)$.
2. Let $\lambda, \mu \in \Lambda^+$. How often does $L(\lambda + \mu)$ occur in $L(\lambda) \otimes L(\mu)$?
:::
