---
title: The logarithmic embedding
---

As in @def:geon-embedding let $\sigma_1, \dots, \sigma_{r_1}$ be the real embeddings of $K$, and let $\sigma_{r_1+1}, \dots, \sigma_{r_1+r_2}$ be complex embeddings, one from each pair. By @eq:geon-norm the norm of $\alpha$ is, up to sign, the product of the $\lvert\sigma_i(\alpha)\rvert$, where the absolute value of a complex embedding occurs twice. We build this factor $2$ into the definition.

::: definition def:unth-log (Logarithmic embedding) {lean="none: Mathlib has the logarithmic map only on units, with one coordinate left out"}
The **logarithmic embedding** of $K$ is the map $\operatorname{Log}_K \colon K^{\times} \to \mathbb{R}^{r_1+r_2}$ with
$$ \operatorname{Log}_K(\alpha) = \bigl( e_1\log\lvert\sigma_1(\alpha)\rvert, \dots, e_{r_1+r_2}\log\lvert\sigma_{r_1+r_2}(\alpha)\rvert \bigr) , $$
where $e_i = 1$ for a real embedding $\sigma_i$ and $e_i = 2$ for a complex one.
:::

The map turns products into sums: $\operatorname{Log}_K(\alpha\beta) = \operatorname{Log}_K(\alpha) + \operatorname{Log}_K(\beta)$. It does not depend on the choice in each pair, because $\lvert\bar z\rvert = \lvert z\rvert$. The name "embedding" is traditional, but the map is not injective: $\alpha$ and $-\alpha$ have the same image. By @eq:geon-norm the sum of the coordinates of $\operatorname{Log}_K(\alpha)$ is $\log\lvert\operatorname{N}(\alpha)\rvert$. For a unit this is $0$. So the units go into
$$ H = \{ (x_1, \dots, x_{r_1+r_2}) \in \mathbb{R}^{r_1+r_2} : x_1 + \dots + x_{r_1+r_2} = 0 \} , $$ {#eq:unth-hyperplane}
a real vector space of dimension $r = r_1 + r_2 - 1$. This is the reason for the number $r$.

::: pitfall pit:unth-factor (The factor 2)
Some books take $\log\lvert\sigma_i(\alpha)\rvert$ without the factor $2$ at a complex embedding. Then the units go into another subspace, where the coordinates are added with the weights $e_i$. A minor as in @sec:unth-regulator would then depend by a factor $2$ on the kind of the column that is left out. In this book the factor is always there.
:::

::: example ex:unth-log-cubic (The unit $\sqrt[3]2 - 1$)
Let $\theta = \sqrt[3]2$ and $\varepsilon = 1 + \theta + \theta^2 = 3.847\ldots$ in $K = \mathbb{Q}(\theta)$, which has the signature $(1, 1)$. The coordinate at the real embedding is $\log\varepsilon = 1.347\ldots$. The other coordinate must be $-1.347\ldots$, because the sum is $0$. So $\lvert\sigma_2(\varepsilon)\rvert^2 = 1/\varepsilon$, and we did not need the complex number $\sigma_2(\varepsilon)$. For $\theta - 1 = 1/\varepsilon$ both signs change.
:::

What does the image of the units look like? Two units can be near each other in $\mathbb{R}$: the powers of $\sqrt2 - 1$ come as near to $0$ as we like. But near $0$ the other embedding is large. When all coordinates of $\operatorname{Log}_K$ are bounded, all conjugates are bounded, and Chapter 1 says that there are only finitely many such integers.

::: proposition prop:unth-discrete (The image of the units is discrete)
Let $\Lambda_K = \operatorname{Log}_K(\mathcal{O}_K^{\times})$.

1. For $B \geq 0$ only finitely many units $u$ have a vector $\operatorname{Log}_K(u)$ whose coordinates all have absolute value at most $B$.
2. The units $u$ with $\operatorname{Log}_K(u) = 0$ are the roots of unity of $K$, the elements of $\mu_K$.
3. $\Lambda_K$ is a discrete subgroup of $H$. So $\Lambda_K = \mathbb{Z}v_1 + \dots + \mathbb{Z}v_s$ with linearly independent vectors $v_1, \dots, v_s$ of $H$, and $s \leq r$.
:::

::: proof
1. If the coordinates of $\operatorname{Log}_K(u)$ are at most $B$, then $\lvert\sigma(u)\rvert \leq e^B$ for every embedding $\sigma$ of $K$. The conjugates of $u$ are among the $\sigma(u)$. By @thm:nfld-bounded there are only finitely many such $u$.
2. A root of unity has absolute value $1$ at each embedding, so its image is $0$. If $\operatorname{Log}_K(u) = 0$, then all conjugates of $u$ have absolute value $1$, and $u$ is a root of unity by Kronecker's theorem (@thm:nfld-kronecker).
3. $\operatorname{Log}_K$ is a homomorphism on $\mathcal{O}_K^{\times}$, and its values are in $H$. So $\Lambda_K$ is a subgroup of $H$. By part 1 every bounded set contains finitely many of its elements, so it is discrete. @thm:geon-discrete gives the vectors $v_1, \dots, v_s$ of $\Lambda_K \subseteq H$. They are linearly independent, so $s \leq \dim H = r$.
:::

::: lean prop:unth-discrete
:::

The group $\Lambda_K$ is the **unit lattice** of $K$. At this point the name is a promise. We know that $\Lambda_K$ has at most $r$ independent directions, but it could have fewer.

We already get the shape of the unit group. Choose units $\varepsilon_1, \dots, \varepsilon_s$ with $\operatorname{Log}_K(\varepsilon_i) = v_i$. For a unit $u$ there are unique integers $k_i$ with $\operatorname{Log}_K(u) = \sum_i k_iv_i$, and then $u\varepsilon_1^{-k_1}\cdots\varepsilon_s^{-k_s}$ is in the kernel $\mu_K$. So
$$ u = \zeta\,\varepsilon_1^{k_1}\cdots\varepsilon_s^{k_s}, \qquad \zeta \in \mu_K, \ k_1, \dots, k_s \in \mathbb{Z} , $$ {#eq:unth-form}
with unique $\zeta$ and $k_i$. As Chapter 1 announced, $\mu_K$ is the finite part of the answer.

For $r = 0$ the proposition is the whole story. Then $H = \{0\}$ and every unit is a root of unity. The condition $r_1 + r_2 = 1$ holds for $\mathbb{Q}$, with the units $\pm1$, and for the imaginary quadratic fields. By @eq:nfld-w-quadratic an imaginary quadratic field has $2$ units, except $\mathbb{Q}(i)$ with $4$ and $\mathbb{Q}(\sqrt{-3})$ with $6$.

::: check chk:unth-log
1. Compute $\operatorname{Log}_K(\eta)$ for $K = \mathbb{Q}(\sqrt2)$ and $\eta = 1 + \sqrt2$. Draw $H$ and $\Lambda_K$ in the plane.
2. Find $\operatorname{Log}_K(1 + i)$ for $K = \mathbb{Q}(i)$. Why is the image of $K^{\times}$ not in $H$?
3. Is $\operatorname{Log}_K(\mathcal{O}_K \setminus \{0\})$ a group? Is $\operatorname{Log}_K(K^{\times})$ a discrete set for $K = \mathbb{Q}$?
:::
