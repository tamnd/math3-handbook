---
title: "A view: characteristic p from the p-adic numbers"
---

$W$ leads from characteristic $p$ to characteristic $0$. There is also a way back. Let $\mathcal{O}$ be the valuation ring of $\mathbb{C}_p$ (@def:lext-complex), with $\lvert p \rvert = \frac1p$. The field $\mathbb{C}_p$ is algebraically closed (@thm:lext-complex), so each element of $\mathcal{O}$ has $p$-th roots in $\mathcal{O}$. Let $R$ be the set of all sequences
$$ x = (x^{(0)}, x^{(1)}, x^{(2)}, \ldots) , \qquad x^{(m)} \in \mathcal{O} , \quad (x^{(m + 1)})^p = x^{(m)} . $$ {#eq:lwit-tilt}
So $x$ is an element $x^{(0)}$ with a choice of a $p$-th root, a $p$-th root of this root, and so on.

::: proposition prop:lwit-tilt (A perfect ring from $\mathbb{C}_p$) {lean="none: Mathlib has the tilt of a ring with its valuation, but not its identification with the ring of the book for the complex p-adic numbers"}
With the operations
$$ (xy)^{(m)} = x^{(m)}y^{(m)} , \qquad (x + y)^{(m)} = \lim_{j \to \infty} (x^{(m + j)} + y^{(m + j)})^{p^j} $$ {#eq:lwit-tilt-sum}
$R$ is an integral domain and a perfect ring of characteristic $p$. The function $\lvert x \rvert = \lvert x^{(0)} \rvert$ satisfies $\lvert xy \rvert = \lvert x \rvert\lvert y \rvert$ and $\lvert x + y \rvert \leq \max(\lvert x \rvert, \lvert y \rvert)$. The map $R \to \mathcal{O}/p\mathcal{O}$, $x \mapsto x^{(0)} + p\mathcal{O}$, is a surjective ring homomorphism.
:::

::: proof
Let $R'$ be the set of sequences $(z_0, z_1, \ldots)$ in $\mathcal{O}/p\mathcal{O}$ with $z_{m + 1}^p = z_m$. The Frobenius map of $\mathcal{O}/p\mathcal{O}$ is a ring homomorphism, so $R'$ is a ring with the operations in each place, and $pR' = 0$. The $p$-th power maps $(z_0, z_1, \ldots)$ to $(z_0^p, z_0, z_1, \ldots)$. This is bijective, so $R'$ is perfect.

The reduction modulo $p$ is a map $R \to R'$, and we show that it is bijective. Let $(z_m) \in R'$, and let $b_m \in \mathcal{O}$ be any lift of $z_m$. Then $b_{m + 1}^p \equiv b_m$ modulo $p$. By @lem:lwit-congruence the sequence $b_{m + j}^{p^j}$, $j = 0, 1, \ldots$, is a Cauchy sequence, and its limit $x^{(m)}$ does not depend on the lifts. We have $(x^{(m + 1)})^p = x^{(m)}$ and $x^{(m)} \equiv b_m$ modulo $p$. So $x \in R$ is a preimage. It is the only one: if $x'$ is another, take $b_m = x'^{(m)}$, and the sequence is constant.

We carry the ring structure of $R'$ to $R$. For the sum of $x$ and $y$ the elements $x^{(m)} + y^{(m)}$ are lifts, and this gives @eq:lwit-tilt-sum. For the product the lifts $x^{(m)}y^{(m)}$ already form an element of $R$. The rules for $\lvert x \rvert$ follow from those in $\mathbb{C}_p$, since $\lvert x^{(j)} + y^{(j)} \rvert^{p^j} \leq \max(\lvert x \rvert, \lvert y \rvert)$. If $xy = 0$, then $x^{(0)} = 0$ or $y^{(0)} = 0$, and then all terms of that sequence are $0$. The last map is the projection to $z_0$, and it is onto because $p$-th roots exist.
:::

::: example ex:lwit-tilt-elements (Two elements of R)
Choose roots and put $p^\flat = (p, p^{1/p}, p^{1/p^2}, \ldots)$. This element of the ring $R$ of characteristic $p$ has the absolute value $\frac1p$. So $p^\flat$ is a variable that takes the place of the number $p$.

Choose roots of unity and put $\varepsilon = (1, \zeta_p, \zeta_{p^2}, \ldots)$. In $\mathbb{C}_p$ the first term is $1$, but $\varepsilon \neq 1$ in $R$. Let $p$ be odd. By @eq:lwit-tilt-sum $(\varepsilon - 1)^{(0)}$ is the limit of $(\zeta_{p^j} - 1)^{p^j}$. We have $\lvert \zeta_{p^j} - 1 \rvert = p^{-1/(p^{j - 1}(p - 1))}$, so $\lvert \varepsilon - 1 \rvert = p^{-p/(p - 1)}$.
:::

Now both ways meet. The ring $R$ is perfect, so we can form $W(R)$. In @thm:lwit-universal take $A = R$, $B = \mathcal{O}$, $J = p\mathcal{O}$ and the map $h: R \to \mathcal{O}/p\mathcal{O}$ of the proposition. The map $\tau$ is $x \mapsto x^{(0)}$, because this is multiplicative and lifts $h$. So there is exactly one ring homomorphism $\theta$ over $h$, and
$$ \theta: W(R) \to \mathcal{O} , \qquad \theta\Big( \sum_{i \geq 0} [x_i]\,p^i \Big) = \sum_{i \geq 0} x_i^{(0)}p^i . $$ {#eq:lwit-theta}
This is the *map $\theta$ of Fontaine*. It is surjective, since $h$ is surjective and we can correct one power of $p$ after the other. The element $[p^\flat] - p$ lies in the kernel. It generates the kernel [@fontaine1982; @farguesfontaine2018]. We do not prove this. In $W(R)$ the letter $p$ and the variable $[p^\flat]$ are different, and $\theta$ makes them equal.

The construction does not need all of $\mathbb{C}_p$. Let $K$ be a field of characteristic $0$ that is complete for a nonarchimedean absolute value with $\lvert p \rvert < 1$. It is a *perfectoid field* if the absolute value is not discrete and the $p$-th power map is onto on $\mathcal{O}_K/p\mathcal{O}_K$. The same sequences, now with terms in $K$, give a perfect complete field $K^\flat$ of characteristic $p$, the *tilt* of $K$. Two facts show its use, and we state them without proof [@scholze2012]. The finite extensions of $K$ and of $K^\flat$ correspond to each other, with the same degrees. In particular the field $\mathbb{Q}_p(p, p^{1/p}, p^{1/p^2}, \ldots)$ and the field $\mathbb{F}_p((t))$ have isomorphic absolute Galois groups. The second fact is a theorem of Fontaine and Wintenberger. No finite extension of $\mathbb{Q}_p$ is perfectoid, because its absolute value is discrete. In $\mathbb{Z}_p$ the first terms of the sequences @eq:lwit-tilt are only the Teichmüller representatives, so these sequences form the small field $\mathbb{F}_p$. The theory of these fields and rings is in T14.

::: check chk:lwit-view
1. Compute $(1 + 1)^{(0)}$ in $R$. Is $x \mapsto x^{(0)}$ additive?
2. Which element of $R$ is the $p$-th root of $p^\flat$?
3. Is $\theta$ injective?
:::
