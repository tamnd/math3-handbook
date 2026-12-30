---
title: Characters
---

The character of a module in $\mathcal{O}$ is a formal sum over its weights. We compute it for $M(\Lambda)$, and we count how often each $L(\mu)$ occurs in a module, down to a fixed weight.

## Formal sums

Let $\mathcal{E}$ be the set of formal sums $c = \sum_{\lambda \in \mathfrak{h}^*} c_\lambda e^\lambda$ with integers $c_\lambda$ whose support $\{\lambda : c_\lambda \ne 0\}$ lies in a finite union of cones $D(\lambda_1) \cup \dots \cup D(\lambda_s)$. Here $e^\lambda$ is a symbol, one for each $\lambda$, with $e^\lambda e^\mu = e^{\lambda + \mu}$ and $e^0 = 1$. The product is
$$ \Big(\sum_\lambda a_\lambda e^\lambda\Big)\Big(\sum_\mu b_\mu e^\mu\Big) = \sum_\nu \Big(\sum_{\lambda + \mu = \nu} a_\lambda b_\mu\Big) e^\nu . $$
The inner sum is finite. Indeed, if $\lambda \le \lambda_j$ and $\mu \le \mu_k$, then $\lambda_j - \lambda$ and $\mu_k - \mu$ are elements of $Q_+$ with the fixed sum $\lambda_j + \mu_k - \nu$, and $Q_+$ has finitely many such pairs. The support of the product lies in the union of the cones $D(\lambda_j + \mu_k)$. So $\mathcal{E}$ is a commutative ring.

The elements of $\mathcal{E}$ are not functions. We add and multiply them, but we do not evaluate them. Chapter 10 turns some of them into functions on a domain where the sums converge.

::: definition def:ihwm-character (Character of a module in $\mathcal{O}$) {lean="none: planned for Math3/A20/Ch06Integrable.lean, which is not written yet"}
The [[formal-character|formal character]] of a module $V$ in $\mathcal{O}$ is
$$ \operatorname{ch} V = \sum_{\lambda} (\dim V_\lambda)\, e^\lambda \in \mathcal{E} . $$
:::

For a module of finite dimension over a semisimple algebra this is the character of @def:wchf-formal-character. If $U \subseteq V$ is a submodule, then $\dim V_\lambda = \dim U_\lambda + \dim (V/U)_\lambda$ for each $\lambda$ by @lem:kmal-weight-parts, so $\operatorname{ch} V = \operatorname{ch} U + \operatorname{ch} V/U$.

*Infinite products.* Let $(x_t)_{t \in T}$ be a family in $\mathcal{E}$ with $x_t = 1 + y_t$, where each $y_t$ has its support in $-(Q_+ \setminus \{0\})$. Assume that for each $\gamma \in Q_+$ only finitely many $y_t$ have a term $e^{-\beta}$ with $\beta \le \gamma$. Then $\prod_t x_t$ is defined: its coefficient of $e^{-\gamma}$ is the one of the finite product of these $x_t$. Another factor changes no coefficient of an $e^{-\gamma'}$ with $\gamma' \le \gamma$, since its terms $e^{-\beta}$ have $\beta \not\le \gamma$.

For $\alpha \in Q_+ \setminus \{0\}$, the element $1 - e^{-\alpha}$ has the inverse $\sum_{k \ge 0} e^{-k\alpha}$ in $\mathcal{E}$. Only finitely many positive roots $\alpha$ have $\alpha \le \gamma$. So the product in the next statement is defined. Its exponent $\operatorname{mult}\alpha = \dim \mathfrak{g}_\alpha$ is $1$ for a real root (@prop:rirt-real), but for an imaginary root it can be larger.

Write $K(\beta)$ for the number of ways to write $\beta \in Q_+$ as a sum of positive roots, without order, where each root $\alpha$ comes in $\operatorname{mult}\alpha$ kinds. It is the [[kostant-partition-function|Kostant partition function]] of A9, with multiplicities.

::: proposition prop:ihwm-verma-character (Character of a Verma module) {lean="none: planned for Math3/A20/Ch06Integrable.lean, which is not written yet"}
For each $\Lambda \in \mathfrak{h}^*$,
$$ \operatorname{ch} M(\Lambda) = e^\Lambda \prod_{\alpha \in \Delta_+} (1 - e^{-\alpha})^{-\operatorname{mult}\alpha} = \sum_{\beta \in Q_+} K(\beta)\, e^{\Lambda - \beta} . $$ {#eq:ihwm-verma-character}
:::

::: proof
Choose a basis of each $\mathfrak{g}_{-\alpha}$ with $\alpha \in \Delta_+$, and order the union, a basis of $\mathfrak{n}_-$. By @thm:pbw-theorem the ordered monomials $y_1^{k_1} \cdots y_r^{k_r}$ in these basis vectors form a basis of $U(\mathfrak{n}_-)$. If $y_j \in \mathfrak{g}_{-\beta_j}$, the monomial maps $v_\Lambda$ into the weight $\Lambda - \sum_j k_j \beta_j$. By part 1 of @prop:ihwm-verma these images form a basis of $M(\Lambda)$. So $\dim M(\Lambda)_{\Lambda - \beta}$ is the number of ways to choose numbers $k_j \ge 0$, one for each basis vector, with $\sum_j k_j \beta_j = \beta$. This is $K(\beta)$, since the root $\alpha$ has $\operatorname{mult}\alpha$ basis vectors.

The coefficient of $e^{-\beta}$ in $\prod_\alpha \prod_{s=1}^{\operatorname{mult}\alpha} \big(\sum_{k \ge 0} e^{-k\alpha}\big)$ counts the same choices: one number $k$ for each pair $(\alpha, s)$. So both sides of @eq:ihwm-verma-character agree.
:::

::: example ex:ihwm-kostant-affine (The function $K$ for $\widehat{\mathfrak{sl}}_2$)
For $\widehat{\mathfrak{sl}}_2$ the positive roots of height at most $6$ are $\alpha_1 + n\delta$, $-\alpha_1 + (n + 1)\delta$ and $(n + 1)\delta$ with $n \ge 0$, each of multiplicity $1$, as the program of @sec:kmal-examples finds. The values of $K(a, b)$ for $a, b \le 3$ are in the table. For example $(1, 1)$ is $\alpha_0 + \alpha_1$ or $\delta$, so $K(1, 1) = 2$, and $(1, 3)$ is $\alpha_0 + 3\alpha_1$, $\delta + 2\alpha_1$ or $(\alpha_1 + \delta) + \alpha_1$, so $K(1, 3) = 3$.

| $K(a, b)$ | $b = 0$ | $b = 1$ | $b = 2$ | $b = 3$ |
| --- | --- | --- | --- | --- |
| $a = 0$ | 1 | 1 | 1 | 1 |
| $a = 1$ | 1 | 2 | 3 | 3 |
| $a = 2$ | 1 | 3 | 6 | 8 |
| $a = 3$ | 1 | 3 | 8 | 14 |
:::

## Factors down to a weight

A module in $\mathcal{O}$ need not have a composition series (@exr:ihwm-no-composition). But down to a fixed weight it has a filtration that serves as well.

::: lemma lem:ihwm-local-series (Local composition series) {lean="none: planned for Math3/A20/Ch06Integrable.lean, which is not written yet"}
Let $V$ be in $\mathcal{O}$ and $\lambda \in \mathfrak{h}^*$.

1. There are submodules $0 = V_0 \subseteq V_1 \subseteq \dots \subseteq V_t = V$ and a set $J \subseteq \{1, \dots, t\}$ such that $V_j / V_{j-1} \cong L(\mu_j)$ with $\mu_j \ge \lambda$ for $j \in J$, and $(V_j / V_{j-1})_\mu = 0$ for all $\mu \ge \lambda$ when $j \notin J$.
2. For $\mu \ge \lambda$, the number of $j \in J$ with $\mu_j = \mu$ depends only on $V$ and $\mu$, not on the filtration and not on $\lambda$. We call it the *multiplicity* $[V : L(\mu)]$.
3. $\dim V_\nu = \sum_\mu [V : L(\mu)] \dim L(\mu)_\nu$ for each $\nu$, with finitely many nonzero terms. So $\operatorname{ch} V = \sum_\mu [V : L(\mu)] \operatorname{ch} L(\mu)$, a sum that is finite in each coefficient.
:::

::: proof
*Part 1.* Let $a(V) = \sum_{\mu \ge \lambda} \dim V_\mu$. This is finite, since finitely many weights are $\ge \lambda$, as in the proof of part 3 of @prop:ihwm-verma. We use induction on $a(V)$. If $a(V) = 0$, take $t = 1$ and $J = \emptyset$.

Let $a(V) > 0$. Among the finitely many weights $\ge \lambda$, choose a maximal one, $\mu$, and $u \ne 0$ in $V_\mu$. As there, $u$ is a highest weight vector. Let $U = U(\mathfrak{g})u$ and let $U'$ be its largest proper submodule. Then $U/U' \cong L(\mu)$ by part 2 of @prop:ihwm-verma. Since $U'_\mu = 0$ and $U_\mu = \mathbb{C}u$, we have $a(U') < a(U) \le a(V)$ and $a(V/U) = a(V) - a(U) < a(V)$. By induction, $U'$ has such a filtration, and so has $V/U$; its submodules are the images of the submodules of $V$ that contain $U$. Put the filtration of $U'$ first, then $U$, then the one from $V/U$, and add the index of $U/U'$ to $J$.

*Part 2.* Fix a filtration for $\lambda$, and let $n_\mu$ be the number of $j \in J$ with $\mu_j = \mu$. For each weight $\nu \ge \lambda$ the dimensions add up along the filtration, and the factors with $j \notin J$ give $0$. So
$$ \dim V_\nu = \sum_{\mu \ge \nu} n_\mu \dim L(\mu)_\nu \qquad (\nu \ge \lambda) . $$
Here $\dim L(\mu)_\mu = 1$, and $L(\mu)_\nu = 0$ unless $\nu \le \mu$. Let $\nu$ run through the finitely many weights $\ge \lambda$ of $V$, from the maximal ones down. Then the equation for $\nu$ gives $n_\nu = \dim V_\nu - \sum_{\mu > \nu} n_\mu \dim L(\mu)_\nu$, which is known from the steps before. So $n_\mu$ depends only on the dimensions of the $V_\nu$.

Now let $\lambda' \le \lambda$. A filtration for $\lambda'$ is also one for $\lambda$: move out of $J$ each $j$ with $\mu_j \not\ge \lambda$, since then $L(\mu_j)$ has no weight $\ge \lambda$. So $\lambda$ and $\lambda'$ give the same $n_\mu$ for $\mu \ge \lambda$. Two weights $\lambda_1, \lambda_2 \le \mu$ have the common lower bound $\lambda' = \lambda_1 + \lambda_2 - \mu$, since $\lambda_1 - \lambda' = \mu - \lambda_2 \in Q_+$, and $\lambda_2 - \lambda' \in Q_+$ in the same way. So they give the same $n_\mu$ too.

*Part 3.* Take $\lambda = \nu$ in the formula of part 2. A term with $[V : L(\mu)] \ne 0$ has $V_\mu \ne 0$ and $\mu \ge \nu$, so there are finitely many.
:::

::: example ex:ihwm-local-affine (The first factors of $M(\Lambda_0)$)
Take $V = M(\Lambda_0)$ for $\widehat{\mathfrak{sl}}_2$ and $\lambda = \Lambda_0 - 2\delta$, the degree $(2, 2)$. Our program finds three factors: $L(\Lambda_0)$, $L(\Lambda_0 - \alpha_1)$ and $L(\Lambda_0 - 2\alpha_0)$, each once. They come from the vectors of @ex:ihwm-verma-affine. In the degree $(2, 2)$ they have the dimensions $2$, $3$ and $1$, and $2 + 3 + 1 = 6 = K(2, 2)$. @fig:ihwm-local-series shows the three tops.
:::

::: figure fig:ihwm-local-series {fig=a20-ihwm-local-series width=0.8}
The degrees $(a, b)$ with $a, b \le 2$ of $M(\Lambda_0)$ for $\widehat{\mathfrak{sl}}_2$, with the numbers $K(a, b) = \dim M(\Lambda_0)_{\Lambda_0 - (a, b)}$. The three squares mark the tops of the factors $L(\Lambda_0)$, $L(\Lambda_0 - \alpha_1)$ and $L(\Lambda_0 - 2\alpha_0)$ of @lem:ihwm-local-series. Each number is the sum of the dimensions of the three factors in that degree.
:::

::: pitfall pit:ihwm-multiplicity (Two meanings of multiplicity)
The multiplicity $\dim V_\mu$ of a weight and the multiplicity $[V : L(\mu)]$ of a factor are different numbers. In @ex:ihwm-local-affine the weight $\Lambda_0 - 2\delta$ has multiplicity $6$ in $M(\Lambda_0)$, but $[M(\Lambda_0) : L(\Lambda_0 - 2\delta)] = 0$.
:::

::: check chk:ihwm-characters

1. Compute $(1 - e^{-\alpha_1})^{-1}(1 - e^{-\alpha_0})^{-1}$ up to the terms $e^{-\beta}$ with $\operatorname{ht}\beta \le 2$, and compare with the table of @ex:ihwm-kostant-affine.
2. Why is $\prod_{n \ge 0} (1 + e^{\alpha_1 - n\delta})$ not an element of $\mathcal{E}$ in the sense above?
:::
