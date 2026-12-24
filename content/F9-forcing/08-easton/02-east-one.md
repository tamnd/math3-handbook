---
title: One cardinal at a time
---

We begin with one regular cardinal $\kappa$. @thm:pcar-add-subsets says that $\operatorname{Fn}(\lambda \times \kappa, 2, \kappa)$ makes $2^\kappa = \lambda$ and keeps all cardinals. What happens to $2^\mu$ for the other cardinals $\mu$? Below $\kappa$ nothing changes. Above $\kappa$ something must change. If $2^{\aleph_1} = \aleph_5$, then the law of order gives $2^{\aleph_2} \ge \aleph_5$, so GCH fails at $\aleph_2$ too.

::: theorem thm:east-one (One value)
Let GCH be true in $M$. In $M$ let $\kappa$ be an infinite regular cardinal, and let $\lambda > \kappa$ be a cardinal with $\operatorname{cf}(\lambda) > \kappa$. Let $\mathbb{P} = \operatorname{Fn}(\lambda \times \kappa, 2, \kappa)^M$, and let $G$ be generic on $\mathbb{P}$ over $M$. Then $M$ and $M[G]$ have the same cardinals and the same cofinalities. For each infinite cardinal $\mu$ the following is true in $M[G]$.

1. If $\mu < \kappa$, then $2^\mu = \mu^+$, and $\mu$ has the same subsets as in $M$.
2. If $\kappa \le \mu < \lambda$ and $\operatorname{cf}(\lambda) > \mu$, then $2^\mu = \lambda$. In particular $2^\kappa = \lambda$.
3. If $\kappa \le \mu < \lambda$ and $\operatorname{cf}(\lambda) \le \mu$, then $2^\mu = \lambda^+$.
4. If $\mu \ge \lambda$, then $2^\mu = \mu^+$.
:::

::: proof
In $M$ we have $2^{<\kappa} = \kappa$ by GCH. So @thm:pcar-add-subsets gives the claims about cardinals and cofinalities, the claim about the subsets of $\mu < \kappa$, and $2^\kappa \ge \lambda$ in $M[G]$.

*Part 1.* A bijection in $M$ from $\mu^+$ to $\mathcal{P}(\mu)$ is still one in $M[G]$, since $\mathcal{P}(\mu)$ is the same set. The cardinal $\mu^+$ is also the same.

*An upper bound for the other parts.* We work in $M$ and compute with @prop:cof-gch-powers. Since $\kappa < \operatorname{cf}(\lambda)$, we have $\lambda^\kappa = \lambda$. A nonempty condition is the range of a function from $\kappa$ to $(\lambda \times \kappa) \times 2$, so $|\mathbb{P}| \le \lambda^\kappa = \lambda$. By @cor:pcar-fn the poset has the $(2^{<\kappa})^+$-chain condition, which is the $\kappa^+$-chain condition. Let $\mu \ge \kappa$. Then $\mathbb{P}$ also has the $\mu^+$-chain condition. By @prop:pcar-power-bound, $2^\mu$ in $M[G]$ is at most the cardinal $\lambda^\mu$ of $M$. This cardinal is
$$ (\lambda^\mu)^M = \begin{cases} \lambda & \text{if } \mu < \operatorname{cf}(\lambda), \\ \lambda^+ & \text{if } \operatorname{cf}(\lambda) \le \mu < \lambda, \\ \mu^+ & \text{if } \lambda \le \mu . \end{cases} $$ {#eq:east-power}

*Lower bounds.* We work in $M[G]$. If $\kappa \le \mu < \lambda$, then the law of order gives $2^\mu \ge 2^\kappa \ge \lambda$. In part 2 the upper bound is $\lambda$, and we have equality. In part 3 we have $\operatorname{cf}(\lambda) \le \mu < \operatorname{cf}(2^\mu)$ by the law of cofinality. So $2^\mu \ne \lambda$, and hence $2^\mu \ge \lambda^+$. This is the upper bound. In part 4 the theorem of Cantor gives $2^\mu \ge \mu^+$.
:::

In words: from $\kappa$ on, $2^\mu$ is the least cardinal that the two laws allow, if they know that $2^\kappa = \lambda$. At $\mu$ the law of order asks for a value of at least $\lambda$, and the law of cofinality asks for a cofinality above $\mu$. The value stays at $\lambda$ as long as this is possible. If $\lambda$ is singular, then the value has to step up to $\lambda^+$ when $\mu$ reaches the cofinality of $\lambda$. From $\lambda$ on, GCH is true again.

The hypothesis $\operatorname{cf}(\lambda) > \kappa$ cannot be weakened, since the law of cofinality for $2^\kappa = \lambda$ is this hypothesis.

::: example ex:east-values (Three choices for the power of ℵ₁)
Let $\kappa = \aleph_1$. We take three values for $\lambda$. For each of them the theorem gives the powers in the table. The program of Section 8.9 gives the same rows.

| $\lambda$ | $2^{\aleph_0}$ | $2^{\aleph_1}$ | $2^{\aleph_2}$ | $2^{\aleph_3}$ | $2^{\aleph_4}$ | $2^{\aleph_\omega}$ |
|---|---|---|---|---|---|---|
| $\aleph_4$ | $\aleph_1$ | $\aleph_4$ | $\aleph_4$ | $\aleph_4$ | $\aleph_5$ | $\aleph_{\omega + 1}$ |
| $\aleph_{\omega + 1}$ | $\aleph_1$ | $\aleph_{\omega + 1}$ | $\aleph_{\omega + 1}$ | $\aleph_{\omega + 1}$ | $\aleph_{\omega + 1}$ | $\aleph_{\omega + 1}$ |
| $\aleph_{\omega_2}$ | $\aleph_1$ | $\aleph_{\omega_2}$ | $\aleph_{\omega_2 + 1}$ | $\aleph_{\omega_2 + 1}$ | $\aleph_{\omega_2 + 1}$ | $\aleph_{\omega_2 + 1}$ |

*First row.* The cardinal $\lambda = \aleph_4$ is regular. So $2^\mu = \aleph_4$ for $\mu = \aleph_1, \aleph_2, \aleph_3$, and GCH is true from $\aleph_4$ on.

*Second row.* The cardinal $\aleph_{\omega + 1}$ is regular too. All $\mu$ from $\aleph_1$ to $\aleph_\omega$ are below it, so they all have the power $\aleph_{\omega + 1}$. For $\mu = \aleph_\omega$ this is the value of GCH again.

*Third row.* Here $\operatorname{cf}(\lambda) = \aleph_2$. This is greater than $\aleph_1$, so $2^{\aleph_1} = \lambda$ is possible. At $\mu = \aleph_2$ the law of cofinality forbids the value $\lambda$, and the power is $\lambda^+$. It stays there until $\mu = \lambda$.
:::

So one step changes the values at infinitely many cardinals, but only in the way that the laws demand. Can we now take $M[G]$ as the new ground model, and change the value at a second cardinal? In $M[G]$ GCH is false, so @thm:east-one does not apply again. @thm:pcar-add-subsets needs only $2^{<\kappa} = \kappa$ at the second cardinal. The next section shows that this decides everything.

::: check chk:east-one
1. Let $\kappa = \aleph_0$ and $\lambda = \aleph_{\omega_1}$. Find $2^{\aleph_0}$, $2^{\aleph_1}$ and $2^{\aleph_{\omega_1}}$ in $M[G]$.
2. The proof uses the $\mu^+$-chain condition for $\mu > \kappa$. Why does $\mathbb{P}$ have it?
3. Let $\kappa = \aleph_1$ and $\lambda = \aleph_\omega$, against the hypothesis of the theorem. Show that $2^{\aleph_1} = \aleph_{\omega + 1}$ in $M[G]$.
:::
