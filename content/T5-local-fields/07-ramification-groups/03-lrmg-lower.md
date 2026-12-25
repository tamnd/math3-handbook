---
title: The ramification groups
---

In the rest of this chapter $L/K$ is a finite Galois extension of complete fields with a discrete valuation, $G$ is its group, and the residue extension $\ell/k$ is separable. We write $e = e(L/K)$ and $f = f(L/K)$. The valuations $v_K$ and $v_L$ are normalized, so each has the value group $\mathbb{Z}$, and $\Pi$ is a uniformizer of $L$. Each $\sigma \in G$ satisfies $v_L(\sigma(y)) = v_L(y)$, by @cor:lext-conjugates.

::: definition def:lrmg-group (Ramification groups)
For $\sigma \in G$ let
$$ i_G(\sigma) = \min_{y \in \mathcal{O}_L} v_L(\sigma(y) - y) , $$ {#eq:lrmg-i}
with $i_G(1) = \infty$. For a real number $u \geq -1$ the **ramification group** with the number $u$ is
$$ G_u = \{\sigma \in G : i_G(\sigma) \geq u + 1\} . $$ {#eq:lrmg-group}
:::

::: lean def:lrmg-group
:::

If $i \geq -1$ is a whole number, then $G_i$ consists of the $\sigma$ with $\sigma(y) \equiv y \pmod{\Pi^{i + 1}}$ for all $y \in \mathcal{O}_L$. These are the automorphisms that act as the identity on $\mathcal{O}_L/\Pi^{i + 1}\mathcal{O}_L$. The numbers $i_G(\sigma)$ are whole, so $G_u = G_i$ for $i - 1 < u \leq i$. The real numbers $u$ give no new groups, but they are useful from @sec:lrmg-herbrand on.

::: proposition prop:lrmg-lower (First properties) {lean="none: this library has only the chain of the ramification groups"}
1. If $\mathcal{O}_L = \mathcal{O}_K[x]$, then $i_G(\sigma) = v_L(\sigma(x) - x)$ for each $\sigma \in G$.
2. For $\sigma, \tau \in G$ we have $i_G(\sigma\tau) \geq \min(i_G(\sigma), i_G(\tau))$ and $i_G(\tau\sigma\tau^{-1}) = i_G(\sigma)$.
3. The $G_i$ are normal subgroups of $G$ with $G = G_{-1} \supseteq G_0 \supseteq G_1 \supseteq \cdots$, and $G_i = 1$ for all large $i$.
4. The group $G_0$ is the kernel of the action of $G$ on $\ell$. The extension $\ell/k$ is Galois with $G/G_0 \cong \operatorname{Gal}(\ell/k)$, and $G_0 = \operatorname{Gal}(L/L_0)$ with the largest unramified extension $L_0$ of $K$ in $L$. So $\lvert G_0 \rvert = e$.
5. Let $H$ be a subgroup of $G$ with the fixed field $M$. Then $H = \operatorname{Gal}(L/M)$ has the ramification groups $H_i = H \cap G_i$.
6. Let $\sigma \in G_0$ and $i \geq 0$. Then $\sigma \in G_i$ if and only if $\frac{\sigma(\Pi)}\Pi \in U_L^{(i)}$.
:::

::: proof
*Part 1* is @lem:lrmg-one-element.

*Part 2.* We have $\sigma\tau(y) - y = (\sigma(\tau(y)) - \tau(y)) + (\tau(y) - y)$, and $\tau(y) \in \mathcal{O}_L$. This gives the first claim. For the second write $y = \tau(z)$. Then $\tau\sigma\tau^{-1}(y) - y = \tau(\sigma(z) - z)$, and $\tau$ keeps the valuation. As $y$ runs through $\mathcal{O}_L$, so does $z$.

*Part 3.* By part 2 each $G_i$ is closed under products and under conjugation. It is finite, so it is a normal subgroup. Only finitely many $\sigma \neq 1$ exist, and each has a finite $i_G(\sigma)$.

*Part 4.* $\sigma \in G_0$ means that $\sigma(y) \equiv y \pmod \Pi$ for all $y$. So $G_0$ is the kernel of the action on $\ell$. Now let $L_0$ be the field of @cor:lunr-inertia-field. It is the largest unramified extension of $K$ in $L$, so each $\sigma \in G$ maps it to itself. Hence $L_0/K$ is Galois. Its residue field is $\ell$. By @cor:lunr-galois $\ell/k$ is Galois, and $\operatorname{Gal}(L_0/K) \to \operatorname{Gal}(\ell/k)$ is an isomorphism. So $\sigma$ is the identity on $\ell$ exactly if it is the identity on $L_0$. The order of $\operatorname{Gal}(L/L_0)$ is $[L : L_0] = e$.

*Part 5.* The number $i_H(\sigma)$ is defined with the same field $L$ and the same ring $\mathcal{O}_L$. So $i_H(\sigma) = i_G(\sigma)$ for $\sigma \in H$. The residue extension of $L/M$ is separable, because $\ell$ is separable over $k$.

*Part 6.* By part 5 we can replace $K$ by $L_0$. Then $\mathcal{O}_L = \mathcal{O}_{L_0}[\Pi]$ by @thm:lunr-eisenstein, and part 1 gives
$$ i_G(\sigma) = v_L(\sigma(\Pi) - \Pi) = 1 + v_L\Bigl( \frac{\sigma(\Pi)}\Pi - 1 \Bigr) . $$ {#eq:lrmg-i-uniformizer}
So $i_G(\sigma) \geq i + 1$ means that $\frac{\sigma(\Pi)}\Pi - 1$ has a valuation of at least $i$.
:::

The group $G_0$ is the *inertia group* of $L/K$. For number fields T2 defined the [[inertia-group-prime|inertia group]] of a prime $\mathfrak{P}$, and by @thm:lext-decomposition the two groups are equal for the completion at $\mathfrak{P}$, because the completion has the same residue fields. The next group also has a name.

::: definition def:lrmg-wild (Wild inertia group and breaks)
The group $G_1$ is the **wild inertia group** of $L/K$. A real number $t \geq -1$ is a **ramification break** of $L/K$ in the lower numbering if $G_t \neq G_{t + \varepsilon}$ for all $\varepsilon > 0$.
:::

::: lean def:lrmg-wild
:::

So the breaks in the lower numbering are the whole numbers $i_G(\sigma) - 1$ with $\sigma \neq 1$. A break is the last place at which a group of the chain still has its elements. The word *jump* is also in use.

@fig:lrmg-chain at the start of the chapter is a map of the chain. The next section proves what it says about the quotients. First we look at examples.

::: example ex:lrmg-zeta-eight (Eighth roots of unity)
Let $L = \mathbb{Q}_2(\zeta_8)$. In the opening we found $i_G(\sigma_3) = i_G(\sigma_7) = 2$ and $i_G(\sigma_5) = 4$. So
$$ G = G_0 = G_1 , \qquad G_2 = G_3 = \{1, \sigma_5\} , \qquad G_4 = 1 . $$
The breaks are $1$ and $3$. The fixed field of $\sigma_5$ is $\mathbb{Q}_2(\zeta^2) = \mathbb{Q}_2(i)$. By part 5 the extension $L/\mathbb{Q}_2(i)$ has only the break $3$.
:::

::: example ex:lrmg-zeta-nine (Ninth roots of unity)
Let $L = \mathbb{Q}_3(\zeta)$ with $\zeta$ of order $9$ and $\Pi = \zeta - 1$. The group is $(\mathbb{Z}/9)^\times$, with $6$ elements. We have $\sigma_a(\Pi) - \Pi = \zeta(\zeta^{a - 1} - 1)$. For $a = 4$ and $a = 7$ the number $\zeta^{a - 1}$ has the order $3$. By @thm:lunr-cyclotomic $\zeta^{a - 1} - 1$ is then a uniformizer of $\mathbb{Q}_3(\zeta_3)$, and $e(L/\mathbb{Q}_3(\zeta_3)) = 3$. So $i_G(\sigma_4) = i_G(\sigma_7) = 3$. For $a = 2, 5, 8$ the exponent $a - 1$ is prime to $3$, so $i_G(\sigma_a) = 1$. The orders of $G_0, G_1, G_2, G_3$ are $6, 3, 3, 1$, and the breaks are $0$ and $2$.
:::

::: example ex:lrmg-quadratic-two (The quadratic extensions of $\mathbb{Q}_2$)
Each of the seven extensions $\mathbb{Q}_2(\sqrt d)$ has one break. The nontrivial automorphism maps $\sqrt d$ to $-\sqrt d$.

- For $d = 5$ the extension is unramified. So $G_0 = 1$, and the break is $-1$.
- For $d = 3$ and $d = 7$ the number $\Pi = \sqrt d - 1$ has the norm $1 - d$, that is $-2$ or $-6$. So $\Pi$ is a uniformizer. Then $\sigma(\Pi) - \Pi = -2\sqrt d$ has the valuation $v_L(2) = 2$, and the break is $1$.
- For $d = 2, 6, 10, 14$ the number $\Pi = \sqrt d$ is a uniformizer. Then $\sigma(\Pi) - \Pi = -2\sqrt d$ has the valuation $3$, and the break is $2$.

So the break sees more than $e$ and $f$. Compare it with the number $d(L)$ in @fig:lunr-opening. It is $0$, $2$ and $3$, one more than the break. Chapter 8 explains this.
:::

::: example ex:lrmg-s3 (Two fields with the group $S_3$)
Let $\alpha = \sqrt[3]3$, let $\zeta$ be a root of unity of order $3$, and $M = \mathbb{Q}_3(\alpha, \zeta)$. With the valuation $v$ that has $v(3) = 1$ we have $v(\alpha) = \frac13$ and $v(\zeta - 1) = \frac12$. So $\Pi = \frac{\zeta - 1}\alpha$ has the valuation $\frac16$. The degree of $M$ is $6$. So $M$ is totally ramified, $\Pi$ is a uniformizer, and $v_M = 6v$. The group is $S_3$. Let $\sigma(\alpha) = \zeta\alpha$ and $\sigma(\zeta) = \zeta$. Then
$$ \frac{\sigma(\Pi)}\Pi - 1 = \zeta^{-1} - 1 , \qquad v_M(\zeta^{-1} - 1) = 3 . $$
So $\sigma \in G_3$ and $\sigma \notin G_4$. For the $\tau$ with $\tau(\alpha) = \alpha$ and $\tau(\zeta) = \zeta^{-1}$ we have $\frac{\tau(\Pi)}\Pi = \frac{\zeta^{-1} - 1}{\zeta - 1} = -\zeta^{-1}$, in the class $-1$. So $\tau \notin G_1$, and the normal subgroup $G_1$ is not $S_3$. Hence
$$ G_0 = S_3 , \qquad G_1 = G_2 = G_3 = A_3 , \qquad G_4 = 1 . $$

Now replace $3$ by $2$: let $\alpha = \sqrt[3]2$. By @ex:lunr-splitting $\beta = \alpha - 2$ has the valuation $\frac13$, and $\Pi = \frac{\zeta - 1}\beta$ is a uniformizer. With the same $\sigma$ we get
$$ \frac{\sigma(\Pi)}\Pi - 1 = \frac\beta{\sigma(\beta)} - 1 = \frac{\alpha(1 - \zeta)}{\sigma(\beta)} . $$
Its valuation is $v_M = 6(\frac12 - \frac13) = 1$, because $\alpha$ is now a unit. For $\tau$ we have again $\frac{\tau(\Pi)}\Pi = -\zeta^{-1}$, so $\tau \notin G_1$. So $G_1 = A_3$ and $G_2 = 1$. The two fields have the same degree, the same $e$ and $f$, and the same group. The breaks are $0, 3$ and $0, 1$.
:::

@fig:lrmg-orders compares the chains of three examples.

::: figure fig:lrmg-orders {fig=t5-lrmg-orders width=0.95}
The order of $G_u$ as a function of $u$ for three fields: $\mathbb{Q}_2(\zeta_8)$, $\mathbb{Q}_3(\zeta_9)$ and the splitting field of $x^3 - 3$ over $\mathbb{Q}_3$. Each function is constant between the breaks, and at a break it still has the larger value.
:::

::: check chk:lrmg-lower
1. Find the chain $G_i$ for $\mathbb{Q}_2(\sqrt5, \sqrt3)$. Use that $\sqrt3 - 1$ is a uniformizer of this field.
2. Let $L/K$ be totally ramified of degree $2$ with a uniformizer $\Pi$ and $\Pi + \sigma(\Pi) = a$. Show that the break is $v_L(a - 2\Pi) - 1$.
3. Why does part 6 of @prop:lrmg-lower need $\sigma \in G_0$? Give a $\sigma \notin G_0$ with $\sigma(\Pi) = \Pi$.
:::
