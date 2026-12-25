---
title: Solutions
---

## Check yourself

::: answer chk:wchf-opening
1. $\dim L(4, 0) = \tfrac12 \cdot 5 \cdot 1 \cdot 6 = 15$ and $\dim L(1, 4) = \tfrac12 \cdot 2 \cdot 5 \cdot 7 = 35$.
2. Each root has multiplicity $1$, so $0$ has multiplicity $8 - 6 = 2$.
3. $(x - x^{-1})(x^3 + x + x^{-1} + x^{-3}) = x^4 - x^{-4}$, since all other terms cancel.
:::

::: answer chk:wchf-characters
1. $(x^2 + 1 + x^{-2})^2 = x^4 + 2x^2 + 3 + 2x^{-2} + x^{-4}$. Subtract $\operatorname{ch} V(4) = x^4 + x^2 + 1 + x^{-2} + x^{-4}$. The rest $x^2 + 2 + x^{-2}$ is $\operatorname{ch} V(2) + \operatorname{ch} V(0)$. So $V(2) \otimes V(2) \cong V(4) \oplus V(2) \oplus V(0)$.
2. No. A character is fixed by $W$, and $s_1\omega_1 = \omega_1 - \alpha_1 \neq \omega_1$.
3. Yes. The two modules have the same character, so they are isomorphic by @prop:wchf-character-determines.
:::

::: answer chk:wchf-denominator
1. The positive roots are the sums $\alpha_i + \dots + \alpha_j$ with $1 \leq i \leq j \leq 3$. The root $\alpha_1$ occurs in three of them, $\alpha_2$ in four and $\alpha_3$ in three. So $\rho = \tfrac12(3\alpha_1 + 4\alpha_2 + 3\alpha_3)$.
2. $A_{\omega_1} = 0$, because $\langle\omega_1, \alpha_2\rangle = 0$. The reflection $s_2$ fixes $\omega_1$, so the terms cancel in pairs.
3. Both sides become $0$. On the left every factor is $1 - 1$. On the right there are as many elements $w$ with $\varepsilon(w) = 1$ as with $\varepsilon(w) = -1$.
:::

::: answer chk:wchf-infinitesimal
1. Only for $\lambda = -1$, the solution of $\lambda = -\lambda - 2$.
2. By Harish-Chandra's theorem they are the weights $w\rho - \rho$. The stabilizer of $\rho$ in $W$ is $\{1\}$, so there are six. They are the six weights of @ex:hwm-six.
:::

::: answer chk:wchf-freudenthal
1. The adjoint module is $L(\theta)$. So $(\theta, \theta + 2\rho) = 1$ for the form that comes from the Killing form.
2. Take $(\alpha, \alpha) = 2$, and let $\mu$ have the $h$-eigenvalue $m - 2j$ with $1 \leq j \leq m$. The norm of the weight with eigenvalue $a$ is $\tfrac12a^2$. So the factor is $\tfrac12\bigl((m + 1)^2 - (m - 2j + 1)^2\bigr) = 2j(m + 1 - j)$. If all higher multiplicities are $1$, then the right side is $2\sum_{k=1}^{j} (m - 2j + 2k) = 2j(m + 1 - j)$. So the multiplicity at $\mu$ is $1$.
3. $\alpha_1$, $\alpha_2$ and $\alpha_1 + \alpha_2$. The doubled roots are not weights.
:::

::: answer chk:wchf-character-formula
1. The homomorphism $\mathbb{Z}[\Lambda] \to \mathbb{Z}$ with $e^\mu \mapsto 1$ sends $D$ to $0$. An invertible element cannot go to $0$.
2. It says that $\operatorname{ch} L(0) = 1$, since numerator and denominator are equal.
3. These are the $\mu$ in $-Q^+$ with $\lvert\mu + \rho\rvert = \lvert\rho\rvert$. The vectors $\mu + \rho$ are in $Q$ and have the length of $\rho = \alpha_1 + \alpha_2$, so they are the six roots. So $S$ consists of $0$, $-\alpha_1$, $-\alpha_2$, $-2\alpha_1 - \alpha_2$, $-\alpha_1 - 2\alpha_2$ and $-2\alpha_1 - 2\alpha_2$.
:::

::: answer chk:wchf-dimension
1. $A = 4$ and $B = 1$ in @eq:wchf-g2-dimension give $\tfrac1{120} \cdot 4 \cdot 1 \cdot 5 \cdot 6 \cdot 7 \cdot 11 = 77$.
2. The theorem gives $\dim V(m) = m + 1$. With $(\alpha, \alpha) = 2$, @eq:wchf-principal is $\sum_{i=0}^{m} e^{t(m - 2i)/2} = (e^{t(m + 1)/2} - e^{-t(m + 1)/2})/(e^{t/2} - e^{-t/2})$.
3. $\dim L(k\rho) = (k + 1)^N$ with $N = \lvert\Phi^+\rvert$, since each factor is $(k + 1)(\rho, \alpha)/(\rho, \alpha)$.
:::

::: answer chk:wchf-kostant
1. Let $\lambda$ and $\mu$ have the eigenvalues $m$ and $a$. If $m - a$ is odd, both terms are $0$. Otherwise $m_\lambda(\mu) = p(\tfrac{m - a}2\alpha) - p(\tfrac{-m - a - 2}2\alpha)$, and $p(k\alpha) = 1$ for $k \geq 0$ and $0$ for $k < 0$. For $a > m$ this is $0 - 0$. For $-m \leq a \leq m$ it is $1 - 0$. For $a \leq -m - 2$ it is $1 - 1$.
2. For $w = 1$ the term is $p(k\rho) = k + 1$. For $w \neq 1$ the root $w\rho$ is one of $\alpha_1$, $\alpha_2$ or a negative root. Then $(k + 1)w\rho - \rho$ has a negative coefficient. So $m_\lambda(0) = k + 1$.
:::

::: answer chk:wchf-tensor
1. Here $\mu + \rho = (3, 1)$. The three weights give $(4, 1)$, $(2, 2)$ and $(3, 0)$. The last one lies on a mirror. So $L(2, 0) \otimes L(1, 0) \cong L(3, 0) \oplus L(1, 1)$, and $18 = 10 + 8$.
2. Once. All weights of the tensor product are $\leq \lambda + \mu$, and $\lambda + \mu$ has multiplicity $1$.
:::

::: answer chk:wchf-link-a8
1. The weights are those of the products $e_ie_j$ with $i \leq j$. So the value is $t_1^2 + t_2^2 + t_3^2 + t_1t_2 + t_1t_3 + t_2t_3 = 3 - 1 - 1 + 1 = 2$.
2. With $x = e^{iu}$, @eq:wchf-sl2-character gives $\sin((m + 1)u)/\sin u$ when $u$ is not a multiple of $\pi$.
:::

## Exercises

::: solution exr:wchf-dims-sl3
1. $1$ at $(0, 0)$. $3$ at $(1, 0)$ and $(0, 1)$. $6$, $8$, $6$ at $(2, 0)$, $(1, 1)$, $(0, 2)$. $10$, $15$, $15$, $10$ at $(3, 0)$, $(2, 1)$, $(1, 2)$, $(0, 3)$.
2. If $a + 1$ and $b + 1$ are both odd, then their sum $a + b + 2$ is even. So one of the three factors is even.
:::

::: solution exr:wchf-product-sl2
1. $(x^2 + 1 + x^{-2})(x + x^{-1}) = x^3 + 2x + 2x^{-1} + x^{-3}$.
2. This is $(x^3 + x + x^{-1} + x^{-3}) + (x + x^{-1})$. So $V(2) \otimes V(1) \cong V(3) \oplus V(1)$ by @prop:wchf-character-determines.
:::

::: solution exr:wchf-rho-g2
The positive roots are $\alpha_1$, $\alpha_2$, $\alpha_1 + \alpha_2$, $2\alpha_1 + \alpha_2$, $3\alpha_1 + \alpha_2$ and $3\alpha_1 + 2\alpha_2$. The coefficients of $\alpha_1$ add up to $1 + 0 + 1 + 2 + 3 + 3 = 10$, and those of $\alpha_2$ to $0 + 1 + 1 + 1 + 1 + 2 = 6$. So $\rho = 5\alpha_1 + 3\alpha_2$. Then $\langle\rho, \alpha_1\rangle = 5 \cdot 2 + 3 \cdot (-3) = 1$ and $\langle\rho, \alpha_2\rangle = 5 \cdot (-1) + 3 \cdot 2 = 1$.
:::

::: solution exr:wchf-tensor-other-side
We have $(1, 1) + \rho = (2, 2)$. The weights $(1, 0)$, $(-1, 1)$ and $(0, -1)$ give $(3, 2)$, $(1, 3)$ and $(2, 1)$. All three are strictly dominant. Minus $\rho$ they are $(2, 1)$, $(0, 2)$ and $(1, 0)$. So $L(1, 1) \otimes L(1, 0) \cong L(2, 1) \oplus L(0, 2) \oplus L(1, 0)$. In the example there were eight terms, three on mirrors and one with the sign $-$. It is easier to take the weights of the smaller module.
:::

::: solution exr:wchf-rho-pairs
1. By @lem:wgrp-simple-permutes, $s_i$ permutes the set $P$ of the positive roots other than $\alpha_i$. For $\beta \in P$ we have $\langle s_i\beta, \alpha_i\rangle = \langle\beta, s_i\alpha_i\rangle = -\langle\beta, \alpha_i\rangle$, because $s_i$ keeps the form. So the sum over $P$ is equal to its own negative, and it is $0$.
2. The remaining positive root is $\alpha_i$, with $\langle\alpha_i, \alpha_i\rangle = 2$. So $\langle2\rho, \alpha_i\rangle = 2$. The map $v \mapsto (\langle v, \alpha_i\rangle)_i$ is injective on $E$, because the $\alpha_i$ span $E$. Both $\rho$ and $\omega_1 + \dots + \omega_\ell$ have the image $(1, \dots, 1)$, so they are equal.
:::

::: solution exr:wchf-casimir-lowest
1. The element $w_0$ sends $\Phi^+$ to $-\Phi^+$ (@prop:wgrp-longest). So $w_0\lambda - \alpha = w_0(\lambda - w_0\alpha)$ for $\alpha \in \Phi^+$, and $-w_0\alpha$ is a positive root. The vector $\lambda - w_0\alpha$ is not $\leq \lambda$, so it is not a weight, and neither is $w_0\lambda - \alpha$. So $y_\alpha u = 0$. In @eq:wchf-casimir we have $x_\alpha y_\alpha + y_\alpha x_\alpha = 2x_\alpha y_\alpha - t_\alpha$, and this acts on $u$ as $-(w_0\lambda, \alpha)$. So the value is $(w_0\lambda, w_0\lambda) - (w_0\lambda, 2\rho)$. Since $w_0\rho = -\rho$ and $w_0$ keeps the form, this is $(\lambda, \lambda) + (w_0\lambda, 2w_0\rho) = (\lambda, \lambda + 2\rho)$.
2. For $i \neq j$ the matrices $E_{ij}$ and $E_{ji}$ are dual for the form $\operatorname{tr}(xy)$. The sum $\sum_{i \neq j} E_{ij}E_{ji}e_1$ has the terms with $i = 1$ and $j = 2, 3$, so it is $2e_1$. The part from $H$ gives $(\varepsilon_1, \varepsilon_1)$. The element $t = E_{11} - \tfrac13I$ of $H$ satisfies $\operatorname{tr}(th) = \varepsilon_1(h)$ for $h \in H$, so this is $\operatorname{tr}(t^2) = \tfrac49 + \tfrac19 + \tfrac19 = \tfrac23$. The value is $\tfrac83$. @eq:wchf-casimir-sl3 gives $\tfrac23 + 2 = \tfrac83$ at $(1, 0)$.
:::

::: solution exr:wchf-zero-weight
Take $(\alpha, \alpha) = 2$. Here $\lambda = \rho = \alpha_1 + \alpha_2$. The factor at $\mu = 0$ is $\lvert2\rho\rvert^2 - \lvert\rho\rvert^2 = 8 - 2 = 6$. The nonzero dominant weights $\leq \rho$ are only $\rho$, so all nonzero weights are in the orbit of $\rho$. They are the six roots, with multiplicity $1$, and $k\alpha$ with $k \geq 2$ is not a weight. The right side is $2 \cdot 3 \cdot (\alpha, \alpha) = 12$. So $6m(0) = 12$ and $m(0) = 2$.
:::

::: solution exr:wchf-a2-denominator
The product is $(a - a^{-1})(b - b^{-1})(ab - a^{-1}b^{-1})$. The first two factors give $ab - ab^{-1} - a^{-1}b + a^{-1}b^{-1}$. Multiply by $ab$ and by $-a^{-1}b^{-1}$:
$$ (a^2b^2 - a^2 - b^2 + 1) + (-1 + b^{-2} + a^{-2} - a^{-2}b^{-2}) . $$
The terms $1$ and $-1$ cancel. With $a^2 = e^{\alpha_1}$, $b^2 = e^{\alpha_2}$ and $\rho = \alpha_1 + \alpha_2$ this is
$$ e^\rho - e^{\alpha_1} - e^{\alpha_2} + e^{-\alpha_1} + e^{-\alpha_2} - e^{-\rho} . $$
Now $s_1\rho = \rho - \alpha_1 = \alpha_2$ and $s_2\rho = \alpha_1$, both with the sign $-$. Then $s_1s_2\rho = s_1\alpha_1 = -\alpha_1$ and $s_2s_1\rho = -\alpha_2$, with the sign $+$. The last element $s_1s_2s_1$ sends $\rho$ to $s_1(-\alpha_2) = -\alpha_1 - \alpha_2 = -\rho$, with the sign $-$. So the sum is $A_\rho$.
:::

::: solution exr:wchf-g2-dims
With $(\alpha_1, \alpha_1) = 2$ and $(\alpha_2, \alpha_2) = 6$ we have $d_1 = 1$ and $d_2 = 3$. For $A = a + 1$ and $B = b + 1$, @eq:wchf-pairing gives the columns.

| $\lambda$ | $A$ | $3B$ | $A + 3B$ | $2A + 3B$ | $3A + 3B$ | $3A + 6B$ | product |
| --- | --- | --- | --- | --- | --- | --- | --- |
| $0$ | $1$ | $3$ | $4$ | $5$ | $6$ | $9$ | $3240$ |
| $(1, 0)$ | $2$ | $3$ | $5$ | $7$ | $9$ | $12$ | $22680$ |
| $(0, 1)$ | $1$ | $6$ | $7$ | $8$ | $9$ | $15$ | $45360$ |
| $(2, 0)$ | $3$ | $3$ | $6$ | $9$ | $12$ | $15$ | $87480$ |
| $(1, 1)$ | $2$ | $6$ | $8$ | $10$ | $12$ | $18$ | $207360$ |

Divide by $3240$ to get $7$, $14$, $27$ and $64$.
:::

::: solution exr:wchf-linked
1. $s_i(\tau + \rho) = \tau + \rho - \langle\tau + \rho, \alpha_i\rangle\alpha_i$.
2. Since $\langle\rho, \alpha_i\rangle = 1$, $k = \langle\tau, \alpha_i\rangle + 1$ is an integer. If $k = 0$, then $\tau' = \tau$. Let $k \geq 1$. Then $\langle\tau, \alpha_i\rangle = k - 1 \geq 0$, and by @lem:hwm-simple-step $M(\tau)$ has a highest weight vector of weight $\tau - k\alpha_i = \tau'$. An element $z \in Z(\mathfrak{g})$ acts on this vector as $\chi_{\tau'}(z)$, and on all of $M(\tau)$ as $\chi_\tau(z)$. So the numbers are equal. If $k < 0$, then $\langle\tau' + \rho, \alpha_i\rangle = -k \geq 1$ and $s_i(\tau' + \rho) - \rho = \tau$. So the case before applies with $\tau$ and $\tau'$ exchanged.
3. The elements $s_i$ generate $W$. Apply part 2 several times to get the claim for $\tau \in \Lambda$ and all $w$. Now fix $z \in Z(\mathfrak{g})$. By the PBW theorem $z$ is a combination of products $y^ah^bx^c$, with a monomial $h^b$ in the basis $h_{\alpha_1}, \dots, h_{\alpha_\ell}$ of $H$. On $v_\tau$ the products with $c \neq 0$ give $0$. Those with $c = 0$ and $a \neq 0$ give vectors of lower weights. Those with $a = c = 0$ give $\prod_i \tau(h_{\alpha_i})^{b_i}v_\tau$. So $\chi_\tau(z)$ is a polynomial in the numbers $\tau(h_{\alpha_i})$. For fixed $w$ the function $\tau \mapsto \chi_\tau(z) - \chi_{w(\tau + \rho) - \rho}(z)$ is a polynomial too. It is $0$ when all $\tau(h_{\alpha_i})$ are integers. A polynomial that is $0$ on $\mathbb{Z}^\ell$ is $0$, by induction on the number of variables. So the claim holds for all $\tau \in H^*$.
:::

::: solution exr:wchf-strings
1. In the basis of @eq:sltw-action we have $fv_i = (i + 1)v_{i+1}$ for $i < m$, $fv_m = 0$ and $ev_{i+1} = (m - i)v_i$. So $efv_i = (i + 1)(m - i)v_i$, also for $i = m$. The eigenvalues of $h$ on $v_0, \dots, v_i$ are $m, m - 2, \dots, m - 2i$. They have the mean $m - i$, so their sum is $(i + 1)(m - i)$.
2. The sum $X = \bigoplus_k V_{\mu + k\alpha}$ is fixed by $e$, $h$, $f$, and $h$ has the eigenvalue $n + 2k$ on $V_{\mu + k\alpha}$, where $n = \langle\mu, \alpha\rangle$. These eigenvalues are different for different $k$. So in a decomposition of $X$ into irreducible summands each weight space of $X$ is the sum of the weight spaces of the summands. Let $Y \cong V(m)$ be a summand. We show that $Y$ gives the same number to both sides of
$$ \operatorname{tr}_{V_\mu}(ef) = \sum_{k \geq 0} \langle\mu + k\alpha, \alpha\rangle\, m(\mu + k\alpha) . $$
If $n$ is an eigenvalue of $h$ on $Y$, this is part 1. Otherwise $Y$ gives $0$ to the left side. All eigenvalues on $Y$ have the parity of $n$, so $m < \lvert n\rvert$. If $n > m$, then no eigenvalue on $Y$ is $\geq n$, and $Y$ gives $0$ to the right side. If $n < -m$, then all eigenvalues on $Y$ are $> n$. Their sum is $m + (m - 2) + \dots + (-m) = 0$, so $Y$ gives $0$ again.
3. Choose $x_\alpha = e$. Then $y_\alpha = \tfrac12(\alpha, \alpha)f$, because $[e, f] = h_\alpha = 2t_\alpha/(\alpha, \alpha)$ and $[x_\alpha, y_\alpha] = t_\alpha$. Multiply the equation of part 2 by $\tfrac12(\alpha, \alpha)$. We get
$$ \operatorname{tr}_{V_\mu}(x_\alpha y_\alpha) = \sum_{k \geq 0} (\mu + k\alpha, \alpha)\, m(\mu + k\alpha) . $$
Also $x_\alpha y_\alpha + y_\alpha x_\alpha = 2x_\alpha y_\alpha - t_\alpha$. So by @eq:wchf-casimir the trace of the Casimir element on $V_\mu$ is
$$ (\mu, \mu)m(\mu) + \sum_{\alpha \in \Phi^+} \Bigl(2\sum_{k \geq 0} (\mu + k\alpha, \alpha)\, m(\mu + k\alpha) - (\mu, \alpha)m(\mu)\Bigr) . $$
The terms with $k = 0$ and the last terms give together $\sum_\alpha (\mu, \alpha)m(\mu) = (\mu, 2\rho)m(\mu)$. By @prop:wchf-casimir-value the trace is $(\lambda, \lambda + 2\rho)m(\mu)$. Subtract $(\mu, \mu + 2\rho)m(\mu)$, and use $(\nu, \nu + 2\rho) = \lvert\nu + \rho\rvert^2 - \lvert\rho\rvert^2$ for $\nu = \lambda$ and $\nu = \mu$. This is the formula.
:::

::: solution exr:wchf-laplacian
1. For $f = e^\mu$ and $g = e^\nu$ this is $(\mu + \nu, \mu + \nu) = (\mu, \mu) + 2(\mu, \nu) + (\nu, \nu)$. Both sides are bilinear in $f$ and $g$.
2. The coefficient of $e^\mu$ in $e^{-\alpha}G_\alpha$ is $g_\alpha(\mu + \alpha)$. The maps $x_\alpha : V_\mu \to V_{\mu + \alpha}$ and $y_\alpha$ back give $\operatorname{tr}_{V_\mu}(y_\alpha x_\alpha) = g_\alpha(\mu + \alpha)$. The bracket $[x_\alpha, y_\alpha] = t_\alpha$ is $(\mu, \alpha)$ on $V_\mu$. So $g_\alpha(\mu) - g_\alpha(\mu + \alpha) = (\mu, \alpha)m_\lambda(\mu)$, which is the first equation. The trace of the Casimir element on $V_\mu$ is $(\lambda, \lambda + 2\rho)m_\lambda(\mu)$, and by @eq:wchf-casimir it is $(\mu, \mu)m_\lambda(\mu) + \sum_\alpha (g_\alpha(\mu) + g_\alpha(\mu + \alpha))$. This is the second equation.
3. Let $D_\alpha$ be the product of the factors $e^{\beta/2} - e^{-\beta/2}$ over the positive roots $\beta \neq \alpha$. For fixed $g$ the map $f \mapsto B(f, g)$ satisfies the product rule. Also $B(e^{\pm\alpha/2}, \chi) = \pm\tfrac12e^{\pm\alpha/2}\nabla_\alpha(\chi)$. So
$$ 2B(D, \chi) = \sum_{\alpha \in \Phi^+} D_\alpha\,(e^{\alpha/2} + e^{-\alpha/2})\nabla_\alpha(\chi) . $$
On the other side $D = D_\alpha e^{\alpha/2}(1 - e^{-\alpha})$, so by part 2
$$ D(1 + e^{-\alpha})G_\alpha = D_\alpha e^{\alpha/2}(1 + e^{-\alpha})\nabla_\alpha(\chi) = D_\alpha(e^{\alpha/2} + e^{-\alpha/2})\nabla_\alpha(\chi) . $$
So $D\sum_\alpha (1 + e^{-\alpha})G_\alpha = 2B(D, \chi)$, and part 2 gives $2B(D, \chi) = (\lambda, \lambda + 2\rho)D\chi - D\mathcal{L}(\chi)$. By the denominator identity all terms of $D$ are $\pm e^{w\rho}$, so $\mathcal{L}(D) = \lvert\rho\rvert^2D$. By part 1
$$ \mathcal{L}(D\chi) = \lvert\rho\rvert^2D\chi + 2B(D, \chi) + D\mathcal{L}(\chi) = \bigl(\lvert\rho\rvert^2 + (\lambda, \lambda + 2\rho)\bigr)D\chi = \lvert\lambda + \rho\rvert^2D\chi . $$
4. By part 3 every $\nu$ with a nonzero coefficient in $D\chi$ satisfies $\lvert\nu\rvert = \lvert\lambda + \rho\rvert$. The weights of $D$ are $\leq \rho$ and those of $\chi$ are $\leq \lambda$, so $\nu \leq \lambda + \rho$. The coefficient at $\lambda + \rho$ is $1$. The product $D\chi$ is alternating, so by @lem:wchf-alternating it is a combination of the $A_\nu$ with strictly dominant $\nu$ of this kind. For such a $\nu$ write $\lambda + \rho - \nu = \sum k_i\alpha_i$ with $k_i \geq 0$. Then $0 = \lvert\lambda + \rho\rvert^2 - \lvert\nu\rvert^2 = \sum k_i(\lambda + \rho + \nu, \alpha_i)$. All the numbers $(\lambda + \rho + \nu, \alpha_i)$ are positive, so all $k_i$ are $0$. So $\nu = \lambda + \rho$ and $D\chi = A_{\lambda + \rho}$. Since $D = A_\rho$, this is the character formula.
:::

::: solution exr:wchf-q-dimension
1. The coroots $\alpha^\vee = 2\alpha/(\alpha, \alpha)$ form a root system in $E$ with the same reflections, so with the same group $W$. If $\gamma$ is a regular vector with $\Phi^+ = \{\alpha : (\gamma, \alpha) > 0\}$, then the $\alpha^\vee$ with $\alpha \in \Phi^+$ are a set of positive roots of $\Phi^\vee$. Let $\rho^\vee$ be half of their sum. An $\alpha_i^\vee$ is not a sum of two positive coroots: positive multiples of these coroots are positive roots $\beta$, $\beta'$, and $\alpha_i$ would be a combination of $\beta$ and $\beta'$ with positive coefficients. Then both would be multiples of $\alpha_i$, a contradiction. So the $\alpha_i^\vee$ are simple roots of $\Phi^\vee$. There are $\ell$ of them, so they are the base. By @prop:wchf-rho for $\Phi^\vee$ and @eq:rsys-dual-pairing we get
$$ (\alpha_i, \rho^\vee) = 2(\rho^\vee, \alpha_i^\vee)/(\alpha_i^\vee, \alpha_i^\vee) = 1 . $$
So a weight $\mu$ of depth $j$ satisfies $(\lambda - \mu, \rho^\vee) = j$.

   The denominator identity for $\Phi^\vee$ is $\sum_w \varepsilon(w)e^{w\rho^\vee} = \prod_{\alpha \in \Phi^+} (e^{\alpha^\vee/2} - e^{-\alpha^\vee/2})$. For $\nu \in \Lambda$ replace $e^\sigma$ by $q^{-(\sigma, \nu)}$. This respects products. Since $(\alpha^\vee, \nu) = \langle\nu, \alpha\rangle$, we get
$$ \sum_{w \in W} \varepsilon(w)q^{-(w\nu, \rho^\vee)} = \prod_{\alpha \in \Phi^+} \bigl(q^{-\langle\nu, \alpha\rangle/2} - q^{\langle\nu, \alpha\rangle/2}\bigr) = q^{-(\nu, \rho^\vee)}\prod_{\alpha \in \Phi^+} \bigl(1 - q^{\langle\nu, \alpha\rangle}\bigr) , $$
where we replaced $w$ by $w^{-1}$ on the left, and used $\sum_{\alpha} \tfrac12\langle\nu, \alpha\rangle = (\nu, \rho^\vee)$ on the right. The left side is the value of $A_\nu$ under $e^\mu \mapsto q^{-(\mu, \rho^\vee)}$. Apply this map to $A_\rho \cdot \operatorname{ch} L(\lambda) = A_{\lambda + \rho}$. For $q > 0$, $q \neq 1$ the value of $A_\rho$ is not $0$, because all $\langle\rho, \alpha\rangle$ are positive. So
$$ \sum_\mu m_\lambda(\mu)q^{-(\mu, \rho^\vee)} = q^{-(\lambda, \rho^\vee)}\prod_{\alpha \in \Phi^+} \frac{1 - q^{\langle\lambda + \rho, \alpha\rangle}}{1 - q^{\langle\rho, \alpha\rangle}} . $$
Multiply by $q^{(\lambda, \rho^\vee)}$.
2. For $q \to 1$ the left side tends to $\sum d_j = \dim L(\lambda)$. The quotient $(1 - q^r)/(1 - q)$ tends to $r$ for each real $r$. So the right side tends to $\prod \langle\lambda + \rho, \alpha\rangle/\langle\rho, \alpha\rangle$.
3. The numbers $\langle\lambda + \rho, \alpha\rangle$ are $3, 3, 6$, and the $\langle\rho, \alpha\rangle$ are $1, 1, 2$. So the sum is
$$ (1 + q + q^2)^2(1 + q^2 + q^4) = 1 + 2q + 4q^2 + 4q^3 + 5q^4 + 4q^5 + 4q^6 + 2q^7 + q^8 . $$
The numbers $d_0, \dots, d_8$ are $1, 2, 4, 4, 5, 4, 4, 2, 1$, with the sum $27$.
:::

::: solution exr:wchf-kostant-recursion
1. Compare the coefficients of $e^{\mu + \rho}$ in $A_\rho \cdot \operatorname{ch} L(\lambda) = A_{\lambda + \rho}$. On the left it is $\sum_w \varepsilon(w)m_\lambda(\mu + \rho - w\rho)$. On the right the points $u(\lambda + \rho)$ are different, because $\lambda + \rho$ is strictly dominant. So the coefficient is $\varepsilon(u)$ or $0$.
2. By @lem:wchf-verma-character with $\lambda = 0$ and by @eq:wchf-partition, $D \cdot \sum_\gamma p(\gamma)e^{-\gamma} = e^\rho$ in $\mathcal{E}$. Here $D = \sum_w \varepsilon(w)e^{w\rho}$. The coefficient of $e^{\rho - \gamma}$ on the left is the sum of $\varepsilon(w)p(\gamma')$ over the pairs with $w\rho - \gamma' = \rho - \gamma$, that is, $\gamma' = \gamma - (\rho - w\rho)$.
3. Let $K(\mu) = \sum_u \varepsilon(u)p(u(\lambda + \rho) - (\mu + \rho))$. Then
$$ \sum_{w \in W} \varepsilon(w)K(\mu + \rho - w\rho) = \sum_{u \in W} \varepsilon(u)\sum_{w \in W} \varepsilon(w)\,p\bigl(u(\lambda + \rho) - (\mu + \rho) - (\rho - w\rho)\bigr) . $$
If $u(\lambda + \rho) - (\mu + \rho)$ is in $Q$, then by part 2 the inner sum is $1$ for $u(\lambda + \rho) = \mu + \rho$ and $0$ otherwise. If it is not in $Q$, then all terms of the inner sum are $0$, since $\rho - w\rho \in Q$. So $K$ has the property of part 1.

   Let $\delta = m_\lambda - K$. Then $\sum_w \varepsilon(w)\delta(\mu + \rho - w\rho) = 0$, so
$$ \delta(\mu) = -\sum_{w \neq 1} \varepsilon(w)\,\delta(\mu + (\rho - w\rho)) . $$
Every $\rho - w\rho$ with $w \neq 1$ is a nonzero element of $Q^+$, because $\rho$ is strictly dominant. If $\mu \leq \lambda$ is false, then $\delta(\mu) = 0$. For $m_\lambda$ this follows from @thm:hwm-structure. For $K$ it follows from $u(\lambda + \rho) \leq \lambda + \rho$. For $\mu = \lambda - \sum k_i\alpha_i$ use induction on $\sum k_i \geq 0$. All terms on the right have a smaller sum or are not $\leq \lambda$, so they are $0$. So $\delta = 0$.
:::

::: solution exr:wchf-kostant-source
1. By @eq:wchf-kostant with $\nu = \lambda + \rho$ we must show that for $w \neq 1$ the vector $w\nu - \nu + \gamma$ is not in $Q^+$. The vector $w\nu$ is not dominant, because each orbit has only one dominant vector and $\nu$ has the stabilizer $\{1\}$. So there is an $i$ with $\langle w\nu, \alpha_i\rangle < 0$. Put $\beta = -w^{-1}\alpha_i$. Then $n = \langle\nu, \beta\rangle = -\langle w\nu, \alpha_i\rangle > 0$, and $\beta$ is a positive root because $\nu$ is dominant. The coroot of $\beta$ is a sum of simple coroots with integer coefficients $\geq 0$ that are not all $0$. So $n \geq \min_j \langle\nu, \alpha_j\rangle \geq k_i + 1$. Now
$$ \nu - w\nu = (\nu - s_iw\nu) + (s_iw\nu - w\nu) = (\nu - s_iw\nu) + n\alpha_i . $$
The first bracket is in $Q^+$, since $\nu$ is dominant. So the coefficient of $\alpha_i$ in $\gamma - (\nu - w\nu)$ is at most $k_i - n < 0$. Only $w = 1$ is left, with the term $p(\gamma)$.
2. Put $A = a + 1$ and $B = b + 1$. The vectors $\nu - w\nu$ are $0$, $A\alpha_1$ and $B\alpha_2$ for $w = 1, s_1, s_2$. For the other three $w$ they are $(A + B)\alpha_1 + B\alpha_2$, $A\alpha_1 + (A + B)\alpha_2$ and $(A + B)(\alpha_1 + \alpha_2)$. Since $\mu$ is dominant,
$$ a - 2k + l \geq 0, \qquad b - 2l + k \geq 0 . $$
Twice the first plus the second gives $3k \leq 2a + b$, so $k < A + B$. In the same way $l < A + B$. So the last three $w$ give $0$, and
$$ m_\lambda(\mu) = p(k\alpha_1 + l\alpha_2) - p((k - A)\alpha_1 + l\alpha_2) - p(k\alpha_1 + (l - B)\alpha_2) . $$
By @eq:hwm-partition-a2 the first term is $\min(k, l) + 1$. If $k \leq a$ and $l \leq b$, the other terms are $0$. Then $\min(k, l) \leq a$ and $\min(k, l) \leq b$, and the claim holds. Let $k > a$. The first inequality gives $l \geq k + (k - a) > k$. The second gives $b \geq l + (l - k) > l$. So the third term is $0$, and $m_\lambda(\mu) = (k + 1) - (k - A + 1) = A = a + 1$. Since $a < k < l < b$, this is $\min(k, l, a, b) + 1$. The case $l > b$ is the same with the two roots exchanged.
3. The weights $(2, 2)$, $(0, 3)$, $(3, 0)$, $(1, 1)$ and $(0, 0)$ have $(k, l) = (0, 0)$, $(1, 0)$, $(0, 1)$, $(1, 1)$ and $(2, 2)$. So the multiplicities are $1, 1, 1, 2, 3$, as in @ex:wchf-freudenthal-22.
:::

::: solution exr:wchf-adjoint-zero
1. The Casimir element of the Killing form acts on $\mathfrak{g} = L(\theta)$ as a number $s$. Its trace there is $\sum_i \operatorname{tr}(\operatorname{ad} x_i \operatorname{ad} y_i) = \sum_i \kappa(x_i, y_i) = \dim \mathfrak{g}$ for dual bases, so $s = 1$. In @eq:wchf-freudenthal with $\mu = 0$ the factor is $\lvert\theta + \rho\rvert^2 - \lvert\rho\rvert^2 = 1$. The nonzero weights are the roots, with multiplicity $1$. For a root $\alpha$ the vector $k\alpha$ with $k \geq 2$ is not a root. So $m(0) = 2\sum_{\alpha \in \Phi^+} (\alpha, \alpha) = \sum_{\alpha \in \Phi} (\alpha, \alpha)$. Here $m(0) = \dim H$.

   For the other proof let $u_1, \dots, u_\ell$ be an orthonormal basis of $E$. By @eq:rtsp-form-as-sum, $1 = (u_j, u_j) = \sum_{\alpha \in \Phi} (\alpha, u_j)^2$. The sum over $j$ is $\ell = \sum_{\alpha \in \Phi} (\alpha, \alpha)$.
2. The orbit of a short root contains a dominant vector, and this is a short root. Suppose that $\beta \neq \beta'$ are two dominant short roots. A dominant root $\beta = \sum k_i\alpha_i$ is positive, and all $k_i$ are positive. For let $k_i = 0$. Then $(\beta, \alpha_i) = \sum_j k_j(\alpha_j, \alpha_i) \leq 0$. So this is $0$, and $\alpha_i$ is orthogonal to all $\alpha_j$ with $k_j > 0$. Then the base splits into two orthogonal parts, against the irreducibility (@prop:rsys-irreducible-base). So $(\beta, \beta') = \sum k_i(\alpha_i, \beta') > 0$, since $\beta' \neq 0$ is dominant. Two different roots of the same length with a positive product satisfy $\langle\beta, \beta'\rangle = 1$. So $\beta - \beta' = s_{\beta'}\beta$ is a root. Exchange the names if it is negative, so that it is positive. Then $(\beta', \beta - \beta') \geq 0$, because $\beta'$ is dominant. But $(\beta', \beta) - (\beta', \beta') = -\tfrac12(\beta', \beta') < 0$, a contradiction.
3. Every weight $\mu$ of $L(\theta_s)$ satisfies $(\mu, \mu) \leq (\theta_s, \theta_s)$ by @eq:hwm-norm. The module is spanned by vectors that we get from a highest weight vector with the $f_i$ of the simple roots (@lem:hwm-generators). So every weight is reached from $\theta_s$ through weights, by subtracting one simple root at a time. We show that each step leads from a short root or $0$ to a short root or $0$.

   - Let $\nu$ be a short root, and let $\nu - \alpha_i$ be a weight. If $\nu = \alpha_i$, the result is $0$. Let $\nu \neq \alpha_i$. From $\lvert\nu - \alpha_i\rvert^2 \leq \lvert\nu\rvert^2$ we get $2(\nu, \alpha_i) \geq (\alpha_i, \alpha_i)$, so $\langle\nu, \alpha_i\rangle \geq 1$. Since $\nu$ is not longer than $\alpha_i$ and is not a multiple of it, $\langle\nu, \alpha_i\rangle < 2$ by the inequality of Cauchy and Schwarz. So $\nu - \alpha_i = s_i\nu$ is a short root.
   - Let $\nu = 0$, and let $-\alpha_i$ be a weight. Then $(\alpha_i, \alpha_i) \leq (\theta_s, \theta_s)$, so $-\alpha_i$ is a short root.

   By part 2 all short roots are in the orbit of $\theta_s$. So all are weights, with multiplicity $1$. Now take $\mu = 0$ in Freudenthal's formula. The weights $k\alpha$ with $k \geq 1$ and $\alpha \in \Phi^+$ are the positive short roots, with $k = 1$. So
$$ (\theta_s, \theta_s + 2\rho)\,m(0) = 2 \cdot \tfrac12N_s\,(\theta_s, \theta_s) . $$
Divide by $(\theta_s, \theta_s)$ and use $2(\rho, \theta_s)/(\theta_s, \theta_s) = \langle\rho, \theta_s\rangle$.
4. The dimension is $N_s + m(0)$.

   - $B_n$: the short roots are the $\pm\varepsilon_i$, so $N_s = 2n$ and $\theta_s = \varepsilon_1$. Here $\rho = (n - \tfrac12, \dots, \tfrac12)$, so $\langle\rho, \varepsilon_1\rangle = 2n - 1$ and $m(0) = 1$. The dimension is $2n + 1$.
   - $C_n$ with $n \geq 2$: the short roots are the $\pm\varepsilon_i \pm \varepsilon_j$ with $i < j$, so $N_s = 2n(n - 1)$ and $\theta_s = \varepsilon_1 + \varepsilon_2$. Here $\rho = (n, n - 1, \dots, 1)$, so $\langle\rho, \theta_s\rangle = 2n - 1$ and $m(0) = n - 1$. The dimension is $(n - 1)(2n + 1)$.
   - $F_4$: the short roots are the $8$ roots $\pm\varepsilon_i$ and the $16$ roots with halves, so $N_s = 24$. The dominant one is $\varepsilon_1$, because $(\varepsilon_1, \rho)$ is the largest product of a short root with $\rho$. Then $\langle\rho, \varepsilon_1\rangle = 11$ and $m(0) = 2$. The dimension is $26$.
   - $G_2$: $N_s = 6$ and $\theta_s = 2\alpha_1 + \alpha_2$. With $(\alpha_1, \alpha_1) = 2$ we have $(\rho, \theta_s) = 2 + 3 = 5$, so $\langle\rho, \theta_s\rangle = 5$ and $m(0) = 1$. The dimension is $7$.
:::

::: solution exr:wchf-compute
1. The functions `Freudenthal` and `Dimension` of `examples/A9/characters` give the following tables. The orbit of $(a, b)$ has $6$ elements if $a, b > 0$, it has $3$ if exactly one of them is $0$, and it has $1$ for $(0, 0)$.

   | $L(2, 2)$ | $(2, 2)$ | $(3, 0)$ | $(0, 3)$ | $(1, 1)$ | $(0, 0)$ |
   | --- | --- | --- | --- | --- | --- |
   | orbit | $6$ | $3$ | $3$ | $6$ | $1$ |
   | multiplicity | $1$ | $1$ | $1$ | $2$ | $3$ |

   The sum is $6 + 3 + 3 + 12 + 3 = 27$.

   | $L(3, 3)$ | $(3, 3)$ | $(4, 1)$ | $(1, 4)$ | $(2, 2)$ | $(3, 0)$ | $(0, 3)$ | $(1, 1)$ | $(0, 0)$ |
   | --- | --- | --- | --- | --- | --- | --- | --- | --- |
   | orbit | $6$ | $6$ | $6$ | $6$ | $3$ | $3$ | $6$ | $1$ |
   | multiplicity | $1$ | $1$ | $1$ | $2$ | $2$ | $2$ | $3$ | $4$ |

   The sum is $18 + 12 + 12 + 18 + 4 = 64$.
2. $\dim L(\omega_8) = 248$ and $\dim L(\omega_1) = 3875$.
:::

::: solution exr:wchf-lean
```lean
import Mathlib

example :
    ((2 + 1) / 1 * ((2 + 1) / 1) * ((2 + 2 + 2) / 2) : ℚ) = 27 ∧
      ((3 + 1) / 1 * ((3 + 1) / 1) * ((3 + 3 + 2) / 2) : ℚ) = 64 := by
  constructor <;> norm_num
```

The factors are $\langle\lambda + \rho, \alpha\rangle/\langle\rho, \alpha\rangle$ for $\alpha_1$, $\alpha_2$ and $\alpha_1 + \alpha_2$. The tactic `norm_num` computes both rational numbers.
:::
