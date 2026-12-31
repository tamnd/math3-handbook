---
title: What is still missing
---

Let $A, B \in H_n$ and $C = A + B$, and write $\alpha = \lambda(A)$, $\beta = \lambda(B)$ and $\gamma = \lambda(C)$. Which lists $\gamma$ can occur when $\alpha$ and $\beta$ are given? Take $n = 2$, $\alpha = (1, 0)$ and $\beta = (1, 0)$. Then $\gamma_1 + \gamma_2 = 2$ by the trace, and @cor:shor-lidskii-bounds gives $1 \le \gamma_1 \le 2$. The next proposition shows that each such $\gamma$ occurs. For larger $n$ the question is harder, and this section shows where Lidskii's theorem stops.

## Three forms of Lidskii's theorem

Each of the three matrices is a sum or a difference of the other two: $C = A + B$, $A = C - B$ and $B = C - A$. Lidskii's theorem for the pairs $(C, A)$, $(C, B)$ and $(A, -B)$ gives
$$ \gamma - \alpha \prec \beta , \qquad \gamma - \beta \prec \alpha , \qquad \alpha + \beta^\uparrow \prec \gamma . $$ {#eq:shor-three}
The third form is the left half of @cor:shor-lidskii-bounds. The first form also gives the right half, since the sum over $J = \{1, \dots, k\}$ in @eq:shor-lidskii is $\sum_{i \le k} (\gamma_i - \alpha_i) \le \sum_{i \le k} \beta_i$. Other pairs give nothing new, since $x \prec y$ holds if and only if $-x \prec -y$.

::: proposition prop:shor-two (The case $n = 2$) {lean="none: Mathlib has no eigenvalues of a sum of matrices as a set"}
Let $\alpha_1 \ge \alpha_2$, $\beta_1 \ge \beta_2$ and $\gamma_1 \ge \gamma_2$ be real numbers. There are $A, B \in H_2$ with $\lambda(A) = \alpha$, $\lambda(B) = \beta$ and $\lambda(A + B) = \gamma$ if and only if
$$ \gamma_1 + \gamma_2 = \alpha_1 + \alpha_2 + \beta_1 + \beta_2 \quad \text{and} \quad \max(\alpha_1 + \beta_2, \alpha_2 + \beta_1) \le \gamma_1 \le \alpha_1 + \beta_1 . $$
If these conditions hold, then $A$ and $B$ can be chosen real symmetric.
:::

::: proof
Suppose that $A$ and $B$ exist. The traces give the equation. By @cor:shor-lidskii-bounds, $\gamma \prec \alpha + \beta$, and the case $k = 1$ is $\gamma_1 \le \alpha_1 + \beta_1$. Also $(\alpha_1 + \beta_2, \alpha_2 + \beta_1) \prec \gamma$, and the case $k = 1$ is $\max(\alpha_1 + \beta_2, \alpha_2 + \beta_1) \le \gamma_1$.

Conversely, suppose that the conditions hold. Put $A = \operatorname{diag}(\alpha_1, \alpha_2)$ and, for $0 \le \theta \le \pi/2$,
$$ B(\theta) = R(\theta)\operatorname{diag}(\beta_1, \beta_2)R(\theta)^T , \qquad R(\theta) = \begin{pmatrix} \cos\theta & -\sin\theta \\ \sin\theta & \cos\theta \end{pmatrix} . $$
Each $B(\theta)$ is real symmetric with the eigenvalues $\beta_1, \beta_2$. Write $A + B(\theta) = \begin{pmatrix} p & q \\ q & r \end{pmatrix}$, where $p, q, r$ are continuous functions of $\theta$. The larger eigenvalue of this matrix is
$$ g(\theta) = \frac{p + r}2 + \sqrt{\Big(\frac{p - r}2\Big)^2 + q^2} , $$
and $g$ is continuous. At $\theta = 0$ we have $B(0) = \operatorname{diag}(\beta_1, \beta_2)$, so $g(0) = \alpha_1 + \beta_1$. At $\theta = \pi/2$ we have $B(\pi/2) = \operatorname{diag}(\beta_2, \beta_1)$, so $g(\pi/2) = \max(\alpha_1 + \beta_2, \alpha_2 + \beta_1)$. By @thm:intermediate-value there is a $\theta$ with $g(\theta) = \gamma_1$. For this $\theta$ the smaller eigenvalue of $A + B(\theta)$ is $\operatorname{tr} A + \operatorname{tr} B - \gamma_1 = \gamma_2$.
:::

For $n = 2$ the three forms of @eq:shor-three and the trace give exactly the conditions of the proposition. For $n = 3$ the same holds: the three forms and the trace describe all possible $\gamma$. We state this without proof, and Chapter 10 proves it. @fig:shor-region draws the region for one pair $\alpha$, $\beta$.

::: figure fig:shor-region {fig=a17-shor-region width=0.95}
The possible spectra $\gamma$ of $A + B$ for $\alpha = (4, 1, 0)$ and $\beta = (3, 2, 0)$, drawn by $\gamma_1$ and $\gamma_3$, with $\gamma_2 = 10 - \gamma_1 - \gamma_3$. The shaded hexagon is computed only from the inequalities of @eq:shor-three and from $\gamma_1 \ge \gamma_2 \ge \gamma_3$. The numbers at an edge name the forms of @eq:shor-three that give the edge, and the dashed edge is the boundary $\gamma_2 = \gamma_3$. The dots are the spectra of $3000$ random sums $\operatorname{diag}(\alpha) + U\operatorname{diag}(\beta)U^*$, and all of them lie in the hexagon. Chapter 10 proves that the hexagon is exactly the set of the spectra.
:::

## The case $n = 4$

For $n = 4$ the three forms are not enough. Take
$$ \alpha = (3, 1, 0, 0) , \qquad \beta = (2, 2, 0, 0) , \qquad \gamma = (3, 3, 1, 1) . $$
The traces agree, since $4 + 4 = 8$. The three forms of @eq:shor-three hold:
$$ \begin{aligned} \gamma - \alpha &= (0, 2, 1, 1) \prec (2, 2, 0, 0) = \beta , \\ \gamma - \beta &= (1, 1, 1, 1) \prec (3, 1, 0, 0) = \alpha , \\ \alpha + \beta^\uparrow &= (3, 1, 2, 2) \prec (3, 3, 1, 1) = \gamma . \end{aligned} $$
For the first one, the sorted list $(2, 1, 1, 0)$ has the partial sums $2, 3, 4, 4$, and those of $\beta$ are $2, 4, 4, 4$. The other two are checked in the same way. All inequalities of @thm:wmin-weyl hold too. For example, $\gamma_2 = 3 \le \alpha_2 + \beta_1 = 3$ and $\gamma_4 = 1 \le \alpha_2 + \beta_3 = 1$.

But $\gamma$ is not the spectrum of a sum. Each $A, B \in H_4$ satisfy
$$ \gamma_2 + \gamma_4 \le \alpha_2 + \alpha_3 + \beta_1 + \beta_3 . $$ {#eq:shor-horn-four}
We state @eq:shor-horn-four without proof, and Chapter 10 proves it. Here the left side is $3 + 1 = 4$, and the right side is $1 + 0 + 2 + 0 = 3$. So no $A$ and $B$ have these spectra.

So @eq:shor-horn-four does not follow from Lidskii's theorem, since $\gamma$ satisfies all three forms of @eq:shor-three and fails @eq:shor-horn-four. The shape shows the difference too. In each form, written out as in @eq:shor-lidskii, one of the three lists enters with the indices $1, \dots, k$. In @eq:shor-horn-four the index sets are $\{2, 4\}$, $\{2, 3\}$ and $\{1, 3\}$. Inequalities of this new kind are the subject of Chapter 10.

::: check chk:shor-missing
1. For $\alpha = (2, 0)$ and $\beta = (1, -1)$, find all possible $\gamma$, and find $\theta$ in the proof that gives $\gamma = (2, 0)$.
2. Check the second and the third form of @eq:shor-three for the example with $n = 4$.
3. Show that the first form of @eq:shor-three for $\alpha$, $\beta$ and $\gamma$ is the second form with the roles of $A$ and $B$ exchanged.
:::
