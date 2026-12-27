---
title: The theorem of zeros
---

Which germs vanish on the common zeros of $f_1, \dots, f_m$? All combinations $\sum g_if_i$ do. If a power $f^N$ is such a combination, then $f$ vanishes there too. For real functions there are others. The polynomial $x^2 + y^2$ has only the real zero $0$, and $x$ vanishes there, but no power of $x$ is a multiple of $x^2 + y^2$. Over the complex numbers there are no others.

::: theorem thm:aset-nullstellensatz (Rückert's Nullstellensatz) {lean="none: the version for polynomials is MvPolynomial.vanishingIdeal_zeroLocus_eq_radical in Mathlib"}
For each ideal $I \subseteq \mathcal{O}_n$ we have $\mathcal{I}(\mathcal{V}(I)) = \sqrt{I}$.
:::

This is **Rückert's Nullstellensatz**. The German word means theorem of zeros. For a prime ideal the work is done in the last section.

::: proof
*Prime ideals.* Let $I = \mathfrak{p}$ be prime and $d = \dim \mathcal{O}_n/\mathfrak{p}$. The statement does not depend on linear coordinates. For $d = n$ we have $\mathfrak{p} = 0$, and a germ that vanishes near $0$ is $0$. Let $d < n$, and take the coordinates of @lem:aset-coordinates. Let $f$ vanish on $\mathcal{V}(\mathfrak{p})$. There is a polynomial $G \in \mathcal{O}_d[t]$ of degree less than $k$ with $\delta f - G(z_{d + 1}) \in \mathfrak{p}$. For $z'$ near $0$ with $\delta(z') \ne 0$ the set has $k$ points over $z'$ by @thm:aset-parametrization, and their coordinates $z_{d + 1}$ are different. The polynomial $G(z', \cdot)$ vanishes at these $k$ numbers, so it is $0$. Hence $G = 0$ and $\delta f \in \mathfrak{p}$. Since $\delta \notin \mathfrak{p}$, we get $f \in \mathfrak{p}$.

*All ideals.* For $I = \mathcal{O}_n$ the germ $\mathcal{V}(I)$ is empty, and both sides are $\mathcal{O}_n$. Let $I \ne \mathcal{O}_n$. The ring is Noetherian, so by @prop:pdec-minimal-exists $I$ is a finite intersection of primary ideals. The radicals of these are prime, so $\sqrt{I} = \mathfrak{p}_1 \cap \dots \cap \mathfrak{p}_r$ with prime ideals $\mathfrak{p}_i$. By @lem:aset-dictionary
$$ \mathcal{I}(\mathcal{V}(I)) = \mathcal{I} \Bigl( \bigcup_i \mathcal{V}(\mathfrak{p}_i) \Bigr) = \bigcap_i \mathcal{I}(\mathcal{V}(\mathfrak{p}_i)) = \bigcap_i \mathfrak{p}_i = \sqrt{I} . $$
:::

::: corollary cor:aset-primes (Germs and radical ideals) {lean="none: rests on thm:aset-nullstellensatz"}
1. The maps $A_x \mapsto \mathcal{I}(A_x)$ and $I \mapsto \mathcal{V}(I)$ are inverse bijections between the germs of analytic sets at $x$ and the ideals $I$ of $\mathcal{O}_{n, x}$ with $I = \sqrt{I}$. Irreducible germs belong to prime ideals.
2. Let $f_1, \dots, f_m$ and $f$ be holomorphic near $0$, and let $f$ vanish at each common zero of the $f_i$ near $0$. Then $f^N = \sum_i g_if_i$ near $0$ for some $N$ and some holomorphic $g_i$.
3. Let $f_1, \dots, f_m \in \mathfrak{m}_n$. Their only common zero near $0$ is $0$ exactly if the ideal $I = (f_1, \dots, f_m)$ contains a power of $\mathfrak{m}_n$, that is, exactly if $\dim_{\mathbb{C}} \mathcal{O}_n/I < \infty$.
:::

::: proof
1. This follows from @thm:aset-nullstellensatz, @lem:aset-dictionary and @prop:aset-components.
2. This is the theorem for $I = (f_1, \dots, f_m)$, written for functions.
3. If $\mathcal{V}(I) = \{0\}$, then a power $z_j^N$ of each coordinate is in $I$. So $I$ contains each monomial of degree at least $nN$, and $\mathfrak{m}_n^{nN} \subseteq I$. Then the finitely many other monomials span $\mathcal{O}_n/I$. Conversely let $\dim_{\mathbb{C}} \mathcal{O}_n/I$ be finite. The powers of $z_j$ have a linear relation modulo $I$. We divide by its lowest power, times a unit, and get $z_j^N \in I$ for some $N$. So all coordinates vanish on $\mathcal{V}(I)$.
:::

By part 1 the results of @sec:aset-parametrization hold for each irreducible germ $A_x$, with $\mathfrak{p} = \mathcal{I}(A_x)$. From now on we use @thm:aset-parametrization in this form, with the point $x$ in the place of $0$.

::: example ex:aset-power (Which power?)
Let $I = (w^2 - z^3, zw) \subseteq \mathcal{O}_2$. For a common zero $z = 0$ or $w = 0$, and then both are $0$. So powers of $z$ and $w$ are in $I$. We find
$$ z^4 = w \cdot zw - z(w^2 - z^3) , \qquad w^3 = w(w^2 - z^3) + z^2 \cdot zw . $$ {#eq:aset-power}
Modulo $I$ each germ is a combination of $1, z, z^2, z^3, w$, since $w^2 = z^3$. So the dimension of $\mathcal{O}_2/I$ is at most 5. It is 5. An element of $I$ is $a(w^2 - z^3) + b \, zw$. Its coefficients of $1$, $z$, $z^2$ and $w$ are $0$, and the sum of those of $w^2$ and $z^3$ is $0$. If a combination $c_0 + c_1z + c_2z^2 + c_3z^3 + c_4w$ is in $I$, then all $c_i$ are $0$. In particular $z^3 \notin I$, so $N = 4$ is the least exponent for $z$.

The number 5 has a meaning for the curves. The line $z = 0$ meets the cusp $(t^2, t^3)$ with the order 2, the line $w = 0$ meets it with the order 3, and $2 + 3 = 5$.
:::

::: check chk:aset-nullstellensatz
1. Let $I = (z^2, zw)$. Find $\mathcal{V}(I)$ and $\sqrt{I}$. Is there $N$ with $\mathfrak{m}_2^N \subseteq I$?
2. Let $f \in \mathcal{O}_n$ vanish on the zeros of an irreducible germ $p$. Which $N$ is enough in part 2 of @cor:aset-primes?
:::
