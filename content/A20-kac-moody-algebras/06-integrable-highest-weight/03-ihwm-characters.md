---
title: Characters
---

The character of a module in $\mathcal{O}$ is a formal sum over its weights. We compute it for $M(\Lambda)$, and we count how often each $L(\mu)$ occurs in a module, down to a fixed weight.

## Formal sums

Let $\mathcal{E}$ be the set of formal sums $c = \sum_{\lambda \in \mathfrak{h}^*} c_\lambda e^\lambda$ with integers $c_\lambda$ whose support $\{\lambda : c_\lambda \ne 0\}$ lies in a finite union of cones $D(\lambda_1) \cup \dots \cup D(\lambda_s)$. Here $e^\lambda$ is a symbol, one for each $\lambda$, with $e^\lambda e^\mu = e^{\lambda + \mu}$ and $e^0 = 1$. The product is
$$ \Big(\sum_\lambda a_\lambda e^\lambda\Big)\Big(\sum_\mu b_\mu e^\mu\Big) = \sum_\nu \Big(\sum_{\lambda + \mu = \nu} a_\lambda b_\mu\Big) e^\nu . $$
The inner sum is finite: if $\lambda \le \lambda_j$ and $\mu \le \mu_k$, then $\lambda_j - \lambda$ and $\mu_k - \mu$ lie in $Q_+$ with the fixed sum $\lambda_j + \mu_k - \nu$. The product has its support in the cones $D(\lambda_j + \mu_k)$, so $\mathcal{E}$ is a commutative ring.

The elements of $\mathcal{E}$ are not functions, and we do not evaluate them. Chapter 10 turns some of them into functions where the sums converge.

::: definition def:ihwm-character (Character of a module in $\mathcal{O}$) {lean="none: planned for Math3/A20/Ch06Integrable.lean, which is not written yet"}
The [[formal-character|formal character]] of a module $V$ in $\mathcal{O}$ is
$$ \operatorname{ch} V = \sum_{\lambda} (\dim V_\lambda)\, e^\lambda \in \mathcal{E} . $$
:::

For a module of finite dimension over a semisimple algebra this is the character of @def:wchf-formal-character. If $U \subseteq V$ is a submodule, then $\dim V_\lambda = \dim U_\lambda + \dim (V/U)_\lambda$ for each $\lambda$ by @lem:kmal-weight-parts, so $\operatorname{ch} V = \operatorname{ch} U + \operatorname{ch} V/U$.

*Infinite products.* Let $x_t = 1 + y_t$ ($t \in T$) with each $y_t$ supported in $-(Q_+ \setminus \{0\})$, and assume that for each $\gamma \in Q_+$ only finitely many $y_t$ have a term $e^{-\beta}$ with $\beta \le \gamma$. Then $\prod_t x_t$ is defined: its coefficient of $e^{-\gamma}$ is the one of the finite product of these $x_t$, since the other factors do not change it.

For $\alpha \in Q_+ \setminus \{0\}$, $1 - e^{-\alpha}$ has the inverse $\sum_{k \ge 0} e^{-k\alpha}$, and only finitely many positive roots are $\le \gamma$. So the product in the next statement is defined. Its exponent $\operatorname{mult}\alpha = \dim \mathfrak{g}_\alpha$ is $1$ for a real root (@prop:rirt-real), but for an imaginary root it can be larger.

Write $K(\beta)$ for the number of ways to write $\beta \in Q_+$ as a sum of positive roots, without order, where each root $\alpha$ comes in $\operatorname{mult}\alpha$ kinds. It is the [[kostant-partition-function|Kostant partition function]] of A9, with multiplicities.

::: proposition prop:ihwm-verma-character (Character of a Verma module) {lean="none: planned for Math3/A20/Ch06Integrable.lean, which is not written yet"}
For each $\Lambda \in \mathfrak{h}^*$,
$$ \operatorname{ch} M(\Lambda) = e^\Lambda \prod_{\alpha \in \Delta_+} (1 - e^{-\alpha})^{-\operatorname{mult}\alpha} = \sum_{\beta \in Q_+} K(\beta)\, e^{\Lambda - \beta} . $$ {#eq:ihwm-verma-character}
:::

::: proof
Order a basis of $\mathfrak{n}_-$ made of bases of the $\mathfrak{g}_{-\alpha}$. By @thm:pbw-theorem and part 1 of @prop:ihwm-verma, the vectors $y_1^{k_1} \cdots y_r^{k_r} v_\Lambda$ form a basis of $M(\Lambda)$, and for $y_j \in \mathfrak{g}_{-\beta_j}$ this vector has the weight $\Lambda - \sum_j k_j \beta_j$. So $\dim M(\Lambda)_{\Lambda - \beta}$ counts the choices of $k_j \ge 0$ with $\sum_j k_j \beta_j = \beta$. This is $K(\beta)$, since $\alpha$ has $\operatorname{mult}\alpha$ basis vectors.

The coefficient of $e^{-\beta}$ in $\prod_\alpha \prod_{s=1}^{\operatorname{mult}\alpha} \big(\sum_{k \ge 0} e^{-k\alpha}\big)$ counts the same choices: one number $k$ for each pair $(\alpha, s)$. So both sides of @eq:ihwm-verma-character agree.
:::

::: example ex:ihwm-kostant-affine (The function $K$ for $\widehat{\mathfrak{sl}}_2$)
For $\widehat{\mathfrak{sl}}_2$ the positive roots of height at most $6$ are the $\alpha_1 + n\delta$, $-\alpha_1 + (n + 1)\delta$ and $(n + 1)\delta$ ($n \ge 0$) of height at most $6$, each of multiplicity $1$, as the program of @sec:kmal-examples finds. The table gives $K(a, b)$ for $\beta = a\alpha_0 + b\alpha_1$. For example $\alpha_0 + 3\alpha_1$ is $\alpha_0 + 3 \cdot \alpha_1$, $\delta + 2 \cdot \alpha_1$ or $(\alpha_1 + \delta) + \alpha_1$, so $K(1, 3) = 3$.

| $K(a, b)$ | $b = 0$ | $b = 1$ | $b = 2$ | $b = 3$ |
| --- | --- | --- | --- | --- |
| $a = 0$ | 1 | 1 | 1 | 1 |
| $a = 1$ | 1 | 2 | 3 | 3 |
| $a = 2$ | 1 | 3 | 6 | 8 |
| $a = 3$ | 1 | 3 | 8 | 14 |
:::

## Factors down to a weight

A module in $\mathcal{O}$ need not have a composition series (@exr:ihwm-no-composition), but down to a fixed weight it has a good filtration.

::: lemma lem:ihwm-local-series (Local composition series) {lean="none: planned for Math3/A20/Ch06Integrable.lean, which is not written yet"}
Let $V$ be in $\mathcal{O}$ and $\lambda \in \mathfrak{h}^*$.

1. There are submodules $0 = V_0 \subseteq V_1 \subseteq \dots \subseteq V_t = V$ and a set $J \subseteq \{1, \dots, t\}$ such that $V_j / V_{j-1} \cong L(\mu_j)$ with $\mu_j \ge \lambda$ for $j \in J$, and $(V_j / V_{j-1})_\mu = 0$ for all $\mu \ge \lambda$ when $j \notin J$.
2. For $\mu \ge \lambda$, the number of $j \in J$ with $\mu_j = \mu$ depends only on $V$ and $\mu$, not on the filtration and not on $\lambda$. We call it the *multiplicity* $[V : L(\mu)]$.
3. $\dim V_\nu = \sum_\mu [V : L(\mu)] \dim L(\mu)_\nu$ for each $\nu$, with finitely many nonzero terms. So $\operatorname{ch} V = \sum_\mu [V : L(\mu)] \operatorname{ch} L(\mu)$, a sum that is finite in each coefficient.
4. If $U \subseteq V$ is a submodule, then $[V : L(\mu)] = [U : L(\mu)] + [V/U : L(\mu)]$ for each $\mu$.
:::

::: proof
*Part 1.* Let $a(V) = \sum_{\mu \ge \lambda} \dim V_\mu$. This is finite, since finitely many weights are $\ge \lambda$, as in the proof of part 3 of @prop:ihwm-verma. We use induction on $a(V)$. If $a(V) = 0$, take $t = 1$ and $J = \emptyset$.

Let $a(V) > 0$. Choose a maximal weight $\mu \ge \lambda$ of $V$ for the order, and $u \ne 0$ in $V_\mu$; as there, $u$ is a highest weight vector. Let $U = U(\mathfrak{g})u$, with the largest proper submodule $U'$, so $U/U' \cong L(\mu)$ by @prop:ihwm-verma. Since $U'_\mu = 0$ and $U_\mu = \mathbb{C}u$, we have $a(U') < a(U) \le a(V)$ and $a(V/U) = a(V) - a(U) < a(V)$. By induction $U'$ and $V/U$ have such filtrations. Put the one of $U'$ first, then $U$, then the preimage of the one of $V/U$, and add the index of $U/U'$ to $J$.

*Part 2.* Fix a filtration for $\lambda$, and let $n_\mu$ be the number of $j \in J$ with $\mu_j = \mu$. For each weight $\nu \ge \lambda$ the dimensions add up along the filtration, and the factors with $j \notin J$ give $0$. So
$$ \dim V_\nu = \sum_{\mu \ge \nu} n_\mu \dim L(\mu)_\nu \qquad (\nu \ge \lambda) . $$
Since $\dim L(\mu)_\mu = 1$, the equation for $\nu$ gives $n_\nu = \dim V_\nu - \sum_{\mu > \nu} n_\mu \dim L(\mu)_\nu$. Going down from the weights that are maximal for the order, this fixes all $n_\mu$ by the dimensions of the $V_\nu$.

If $\lambda' \le \lambda$, a filtration for $\lambda'$ is one for $\lambda$ after we remove from $J$ each $j$ with $\mu_j \not\ge \lambda$. So $\lambda$ and $\lambda'$ give the same $n_\mu$. Two weights $\lambda_1, \lambda_2 \le \mu$ have the common lower bound $\lambda_1 + \lambda_2 - \mu$, so they give the same $n_\mu$ too.

*Part 3.* Take $\lambda = \nu$ in the formula of part 2. A term with $[V : L(\mu)] \ne 0$ has $V_\mu \ne 0$ and $\mu \ge \nu$, so there are finitely many.

*Part 4.* Take $\lambda = \mu$. A filtration of $U$ as in part 1, followed by the preimages in $V$ of the terms of such a filtration of $V/U$, is one of $V$. Its factors are those of $U$ and those of $V/U$, so the numbers add up by part 2.
:::

::: example ex:ihwm-local-affine (The first factors of $M(\Lambda_0)$)
Take $V = M(\Lambda_0)$ for $\widehat{\mathfrak{sl}}_2$ and $\lambda = \Lambda_0 - 2\delta$, the degree $(2, 2)$. Our program finds three factors, $L(\Lambda_0)$, $L(\Lambda_0 - \alpha_1)$ and $L(\Lambda_0 - 2\alpha_0)$, each once, from the vectors of @ex:ihwm-verma-affine. In the degree $(2, 2)$ they have the dimensions $2$, $3$ and $1$, with the sum $6 = K(2, 2)$. @fig:ihwm-local-series shows the three tops.
:::

::: figure fig:ihwm-local-series {fig=a20-ihwm-local-series width=0.8}
The degrees $(a, b)$ with $a, b \le 2$ of $M(\Lambda_0)$ for $\widehat{\mathfrak{sl}}_2$, with the numbers $K(a, b) = \dim M(\Lambda_0)_{\Lambda_0 - (a, b)}$. The three squares mark the tops of the factors $L(\Lambda_0)$, $L(\Lambda_0 - \alpha_1)$ and $L(\Lambda_0 - 2\alpha_0)$ of @lem:ihwm-local-series. Each number is the sum of the dimensions of the three factors in that degree.
:::

::: pitfall pit:ihwm-multiplicity (Two meanings of multiplicity)
The multiplicity $\dim V_\mu$ of a weight and the multiplicity $[V : L(\mu)]$ of a factor are different numbers. In @ex:ihwm-local-affine the weight $\Lambda_0 - 2\delta$ has multiplicity $6$ in $M(\Lambda_0)$, but $[M(\Lambda_0) : L(\Lambda_0 - 2\delta)] = 0$.
:::

::: check chk:ihwm-characters

1. Compute $(1 - e^{-\alpha_1})^{-1}(1 - e^{-\alpha_0})^{-1}$ up to the terms $e^{-\beta}$ with $\operatorname{ht}\beta \le 2$, and compare with the table of @ex:ihwm-kostant-affine.
2. Why is $\prod_{n \ge 1} (1 + e^{-\alpha_1 + n\delta})$ not an element of $\mathcal{E}$?
:::
