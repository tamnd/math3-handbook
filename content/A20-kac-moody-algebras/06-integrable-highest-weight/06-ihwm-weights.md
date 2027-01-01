---
title: The weights
---

For an affine matrix and $\Lambda \in P_+$ of positive level, the weights of $L(\Lambda)$ are the Weyl images of the dominant weights below $\Lambda$. They lie under a paraboloid.

In this section $A$ is indecomposable of affine type with the indices $0, \dots, \ell$, with $\delta = \sum_i a_i \alpha_i$ and $K = \sum_i a_i^\vee \alpha_i^\vee$ as in @def:ivbf-normalized; the marks and comarks are positive integers (@def:gcmx-marks). The *level* of $\lambda$ is $\langle \lambda, K \rangle$ (@def:afla-level).

Let $\Lambda \in P_+$ with $m_i = \langle \Lambda, \alpha_i^\vee \rangle$, and let $P(\Lambda)$ be the set of weights of $L(\Lambda)$. The level of $\Lambda$ is $k = \sum_i a_i^\vee m_i \ge 0$. Roots have level $0$, so all of $P(\Lambda)$ has level $k$. Since $\langle \delta, \alpha_i^\vee \rangle = 0$, $W$ fixes $\delta$.

## Level zero

If $k = 0$, then all $m_i = 0$, so each $f_i$ kills $v$ by @thm:ihwm-integrable, and $L(\Lambda) = \mathbb{C}v$. Also $\Lambda = (\langle \Lambda, d \rangle / a_0)\delta$. So at level $0$ the integrable $L(\Lambda)$ have dimension $1$. From now on $k > 0$.

## The support lemma

::: lemma lem:ihwm-support (A positive value on the support) {lean="none: planned for Math3/A20/Ch06Integrable.lean, which is not written yet"}
Let $\lambda \in P_+$ have level $k > 0$, and let $\beta = \sum_j b_j \alpha_j \in Q_+$ with $\beta \ne 0$. Then there is an index $j$ with $b_j > 0$ and $\langle \lambda + \beta, \alpha_j^\vee \rangle > 0$.
:::

::: proof
Let $S$ be the set of $j$ with $b_j > 0$, and assume that $\langle \lambda + \beta, \alpha_j^\vee \rangle \le 0$ for all $j \in S$. Since $\langle \lambda, \alpha_j^\vee \rangle \ge 0$, this gives $\langle \beta, \alpha_j^\vee \rangle = \sum_i a_{ji} b_i \le 0$ for $j \in S$.

*Case $S \ne \{0, \dots, \ell\}$.* Let $C$ be a connected part of the diagram of $A_S$, and let $b_C$ be the vector of the $b_i$ with $i \in C$. For $j \in C$ and $i \in S \setminus C$ we have $a_{ji} = 0$, and $b_i = 0$ outside $S$. So $(A_C b_C)_j = \sum_i a_{ji} b_i \le 0$ for $j \in C$, that is, $A_C(-b_C) \ge 0$. By @prop:gcmx-affine-submatrix, $A_C$ is of finite type, so @def:gcmx-types gives $-b_C > 0$ or $b_C = 0$. Both are false, since all entries of $b_C$ are positive.

*Case $S = \{0, \dots, \ell\}$.* Now $A(-b) \ge 0$, and @def:gcmx-types for the affine type gives $Ab = 0$. So $\langle \lambda, \alpha_j^\vee \rangle = \langle \lambda + \beta, \alpha_j^\vee \rangle \le 0$ for all $j$. Hence $\lambda$ vanishes on all $\alpha_j^\vee$, and its level is $0$. This is false.
:::

## All weights

::: proposition prop:ihwm-weights (Weights of $L(\Lambda)$ in the affine case) {lean="none: planned for Math3/A20/Ch06Integrable.lean, which is not written yet"}
Let $A$ be an indecomposable matrix of affine type, and let $\Lambda \in P_+$ have level $k > 0$.

1. $P(\Lambda)$ is the set of $w\lambda$ with $w \in W$, $\lambda \in P_+$ and $\lambda \le \Lambda$.
2. If $\lambda \in P(\Lambda)$, then $\lambda - \delta \in P(\Lambda)$, and $\lambda + n\delta \notin P(\Lambda)$ for all large $n$.
3. Choose a standard invariant form (@def:ivbf-standard); it exists, since $A$ is symmetrizable by @thm:gcmx-form. Then $|\lambda|^2 \le |\Lambda|^2$ for each $\lambda \in P(\Lambda)$, with equality exactly when $\lambda \in W\Lambda$.
:::

::: proof
*Part 1.* Let $\lambda \in P(\Lambda)$. By @cor:ihwm-dominant-orbit there is a $w$ with $w\lambda \in P_+$, and $w\lambda \in P(\Lambda)$, so $w\lambda \le \Lambda$. Then $\lambda = w^{-1}(w\lambda)$ has the stated form.

Conversely, $P(\Lambda)$ is $W$-stable by @cor:ihwm-dominant-orbit, so it is enough to show $\lambda \in P(\Lambda)$ for $\lambda \in P_+$ with $\lambda \le \Lambda$. Such a $\lambda$ has level $k$. Among the $\mu \in P(\Lambda)$ with $\mu \ge \lambda$, choose one with the least height of $\beta = \mu - \lambda$; there is one, since $\Lambda$ is such a $\mu$. Assume $\beta \ne 0$. By @lem:ihwm-support there is a $j$ with $b_j > 0$ and $\langle \mu, \alpha_j^\vee \rangle = \langle \lambda + \beta, \alpha_j^\vee \rangle > 0$. Part 3 of @prop:ihwm-weyl-invariance gives $\mu - \alpha_j \in P(\Lambda)$. Since $b_j > 0$, also $\mu - \alpha_j \ge \lambda$, with a smaller height of the difference. This is false, so $\beta = 0$ and $\lambda = \mu \in P(\Lambda)$.

*Part 2.* Let $w\lambda = \mu \in P_+$ as above. Then $\langle \mu - \delta, \alpha_j^\vee \rangle = \langle \mu, \alpha_j^\vee \rangle \ge 0$, so $\mu - \delta \in P_+$, and $\Lambda - (\mu - \delta) = (\Lambda - \mu) + \delta \in Q_+$. By part 1, $\mu - \delta \in P(\Lambda)$, and so $\lambda - \delta = w^{-1}(\mu - \delta) \in P(\Lambda)$. For the second claim, $\lambda + n\delta \le \Lambda$ fails when $n \operatorname{ht}\delta > \operatorname{ht}(\Lambda - \lambda)$.

*Part 3.* The form on $\mathfrak{h}^*$ is $W$-invariant by part 5 of @prop:rirt-real. With $\mu = w\lambda \in P_+$ as above, $|\lambda|^2 = |\mu|^2$. Let $\beta = \Lambda - \mu = \sum_j b_j \alpha_j \in Q_+$. Then
$$ |\Lambda|^2 - |\mu|^2 = (\Lambda - \mu \mid \Lambda + \mu) = \sum_j b_j \frac{\langle \Lambda + \mu, \alpha_j^\vee \rangle}{\varepsilon_j} , $$
since $(\alpha_j \mid \nu) = \langle \nu, \alpha_j^\vee \rangle / \varepsilon_j$ for the standard form (@def:ivbf-standard). Each term is $\ge 0$, so $|\lambda|^2 \le |\Lambda|^2$. Assume equality and $\beta \ne 0$. Then $\langle \Lambda, \alpha_j^\vee \rangle = 0$ for each $j$ with $b_j > 0$. But @lem:ihwm-support for $\mu$ and $\beta$ gives a $j$ with $b_j > 0$ and $\langle \mu + \beta, \alpha_j^\vee \rangle = \langle \Lambda, \alpha_j^\vee \rangle > 0$. So equality gives $\beta = 0$ and $\lambda = w^{-1}\Lambda$. Conversely $|w\Lambda|^2 = |\Lambda|^2$.
:::

Part 1 fails at level $0$, where $\Lambda - \delta \in P_+$ but $P(\Lambda) = \{\Lambda\}$.

## Strings and maximal weights

By part 2, each weight lies on a string $\mu, \mu - \delta, \mu - 2\delta, \dots$ in $P(\Lambda)$ that goes down without end, with $\mu + \delta \notin P(\Lambda)$.

::: definition def:ihwm-maximal (Maximal weight) {lean="none: planned for Math3/A20/Ch06Integrable.lean, which is not written yet"}
A weight $\lambda \in P(\Lambda)$ is a **maximal weight** of $L(\Lambda)$ if $\lambda + \delta \notin P(\Lambda)$.
:::

So $P(\Lambda)$ is the disjoint union of the strings $\lambda - n\delta$ ($n \ge 0$) under the maximal weights $\lambda$. Since $W$ fixes $\delta$, it permutes the maximal weights, so each is in the orbit of a dominant one.

There are finitely many dominant maximal weights. For one of them, $\lambda$, the integers $\langle \lambda, \alpha_j^\vee \rangle \ge 0$ have $\sum_j a_j^\vee \langle \lambda, \alpha_j^\vee \rangle = k$, so they form one of finitely many tuples. If $\lambda'$ has the same tuple, then $\lambda - \lambda' = \sum_j c_j \alpha_j$ with $c \in \mathbb{Z}^{\ell + 1}$, since both lie in $\Lambda - Q_+$, and $Ac = 0$. The marks span the kernel of $A$ and have greatest common divisor $1$, so $\lambda - \lambda' \in \mathbb{Z}\delta$, and $\lambda = \lambda'$ since both are tops of strings. For untwisted $A$ this fits part 3 of @prop:afla-weights.

::: example ex:ihwm-weights-affine (Weights of three modules of $\widehat{\mathfrak{sl}}_2$)
Take $(2, -2; -2, 2)$ with the indices $0, 1$, so $\delta = \alpha_0 + \alpha_1$, and the normalized form. By @eq:ivbf-light-cone, $|\Lambda_0 + m\alpha_1 - n\delta|^2 = 2m^2 - 2n$.

For $\lambda = \Lambda_0 - a\alpha_0 - b\alpha_1$ we get $\langle \lambda, \alpha_1^\vee \rangle = 2(a - b)$ and $\langle \lambda, \alpha_0^\vee \rangle = 1 - 2(a - b)$, both $\ge 0$ only for $a = b$. So the dominant weights below $\Lambda_0$ are the $\Lambda_0 - n\delta$, and
$$ P(\Lambda_0) = \{\Lambda_0 + m\alpha_1 - n\delta : n \ge m^2\} . $$ {#eq:ihwm-weights-l0}
The boundary $n = m^2$ is the orbit $W\Lambda_0$, where $|\lambda|^2 = |\Lambda_0|^2 = 0$ (@fig:ihwm-parabola).

For $2\Lambda_0$ the same computation allows $a - b \in \{0, 1\}$. With $\Lambda_1 = \Lambda_0 + \tfrac12\alpha_1$, the dominant maximal weights are $2\Lambda_0$ and $2\Lambda_1 - \delta$. For $\Lambda_0 + \Lambda_1$ the values are $1 \pm 2(a - b)$, and the only one is $\Lambda_0 + \Lambda_1$.
:::

::: figure fig:ihwm-parabola {fig=a20-ihwm-parabola width=0.95}
The weights $\Lambda_0 + m\alpha_1 - n\delta$ of $L(\Lambda_0)$ for $\widehat{\mathfrak{sl}}_2$ with $n \le 8$, at the points $(m, -n)$. They fill the region $n \ge m^2$ under the parabola $-n = -m^2$. The points on the parabola form the orbit $W\Lambda_0$, and each column is a string $\lambda - n\delta$ under a maximal weight.
:::

::: pitfall pit:ihwm-maximal-not-dominant (Maximal does not mean dominant)
The maximal weights of $L(\Lambda_0)$ are the $\Lambda_0 + m\alpha_1 - m^2\delta$, $m \in \mathbb{Z}$, and only $\Lambda_0$ among them is dominant. Conversely $\Lambda_0 - \delta$ is dominant but not maximal.
:::

::: check chk:ihwm-weights

1. Is $\Lambda_0 + 2\alpha_1 - 3\delta$ a weight of $L(\Lambda_0)$? Is $\Lambda_0 + 2\alpha_1 - 5\delta$? Use @eq:ihwm-weights-l0.
2. For $\widehat{\mathfrak{sl}}_2$ and $\Lambda = 3\Lambda_0$, list the dominant maximal weights.
:::
