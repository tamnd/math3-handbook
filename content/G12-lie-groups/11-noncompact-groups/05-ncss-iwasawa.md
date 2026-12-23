---
title: The Iwasawa decomposition
---

The Gram-Schmidt process writes a matrix of $SL(n, \mathbb{R})$ as $kan$ with $k$ orthogonal, $a$ diagonal and positive, and $n$ upper triangular with ones on the diagonal (@lem:mahl-kan). The three groups have a meaning in each $G$. We keep the choice of $\theta$, $\mathfrak{a}$ and $\mathfrak{a}^+$ from Section 11.4, and let $A = \exp\mathfrak{a}$ and $N = \exp\mathfrak{n}$.

::: lemma lem:ncss-triangular (An adapted basis) {lean="none: the proof is long and is left to a later pass"}
There is a basis of $\mathfrak{g}$, orthonormal for $\kappa_\theta$, in which $\operatorname{ad} U$ is skew for $U \in \mathfrak{k}$, $\operatorname{ad} H$ is diagonal for $H \in \mathfrak{a}$, and $\operatorname{ad} X$ is strictly upper triangular for $X \in \mathfrak{n}$.
:::

::: proof
Fix $H_0 \in \mathfrak{a}^+$. Take orthonormal bases of the spaces $\mathfrak{g}_\beta$ with $\beta \in \Phi \cup \{0\}$, and order all vectors so that the numbers $\beta(H_0)$ do not increase. If $X \in \mathfrak{g}_\alpha$ with $\alpha \in \Phi^+$, then $\operatorname{ad} X$ takes $\mathfrak{g}_\beta$ to $\mathfrak{g}_{\alpha + \beta}$, and $(\alpha + \beta)(H_0) > \beta(H_0)$. So $\operatorname{ad} X$ takes each vector of the basis to a combination of earlier ones. The rest is @lem:ncss-brackets.
:::

::: theorem thm:ncss-iwasawa (Iwasawa decomposition) {lean="none: the proof needs the exponential map of a Lie group, which Mathlib does not have"}
Let $G$ be a connected Lie group with the semisimple Lie algebra $\mathfrak{g} \ne 0$.

1. $\mathfrak{g} = \mathfrak{k} \oplus \mathfrak{a} \oplus \mathfrak{n}$.
2. $A$, $N$ and $AN$ are closed and simply connected subgroups, and $aNa^{-1} = N$ for $a \in A$. The maps $\exp \colon \mathfrak{a} \to A$ and $\exp \colon \mathfrak{n} \to N$ are diffeomorphisms.
3. The map $K \times A \times N \to G$, $(k, a, n) \mapsto kan$, is a diffeomorphism.
:::

Part 3 is the **Iwasawa decomposition** of $G$. For $g = kan$ we write $\log a$ for the $H \in \mathfrak{a}$ with $\exp H = a$.

::: proof
We use the basis of @lem:ncss-triangular.

*Part 1.* For $\alpha \in \Phi^+$ and $X \in \mathfrak{g}_{-\alpha}$ we have $X = (X + \theta X) - \theta X \in \mathfrak{k} + \mathfrak{n}$. As $\mathfrak{g}_0 = \mathfrak{m} \oplus \mathfrak{a}$, the three spaces span $\mathfrak{g}$. Let $U + H + X = 0$ with $U \in \mathfrak{k}$, $H \in \mathfrak{a}$, $X \in \mathfrak{n}$. Then $\operatorname{ad} U = -\operatorname{ad} H - \operatorname{ad} X$ is skew and upper triangular, so it is $0$. The diagonal of the rest is $\operatorname{ad} H = 0$. So $U = H = X = 0$, because $\operatorname{ad}$ is injective.

*Part 2, the group $N$.* The Lie algebra $\mathfrak{n}$ is nilpotent, since a product of many strictly triangular matrices is $0$. By @prop:gexp-nilpotent $\exp\mathfrak{n}$ is the connected Lie subgroup with the Lie algebra $\mathfrak{n}$, and $\exp \colon \mathfrak{n} \to N$ is a local diffeomorphism. The matrix $\operatorname{Ad}(\exp X) = e^{\operatorname{ad} X}$ determines $\operatorname{ad} X$, by the finite series of the logarithm, and so it determines $X$. Hence $\exp$ is injective on $\mathfrak{n}$. Let $\exp X_i \to g$ in $G$. Then the matrices $\operatorname{ad} X_i = \log\operatorname{Ad}(\exp X_i)$ converge, so $X_i \to X \in \mathfrak{n}$ and $g = \exp X$. So $N$ is closed, and $\exp \colon \mathfrak{n} \to N$ is a diffeomorphism.

*The groups $A$ and $AN$.* The same argument works for $A$, with the logarithm of positive diagonal matrices. A limit of such matrices that is invertible is again positive. From $\operatorname{Ad}(a)\mathfrak{n} = \mathfrak{n}$ we get $aNa^{-1} = N$, so $AN$ is a group. Let $a_in_i \to g$. The diagonal part of $\operatorname{Ad}(a_in_i)$ is $\operatorname{Ad}(a_i)$. It converges to the diagonal of $\operatorname{Ad}(g)$, which is upper triangular and invertible. So $\log a_i$ converges, $a_i \to a \in A$ and $n_i \to a^{-1}g \in N$. Hence $AN$ is closed, and $A \times N \to AN$ is a homeomorphism. So all three groups are homeomorphic to vector spaces.

*Part 3, one to one.* Let $g \in K \cap AN$. Then $\operatorname{Ad}(g)$ is orthogonal and upper triangular with a positive diagonal, so it is $1$. For $g = an$ this gives $\operatorname{Ad}(a) = 1$, $a = e$, and then $n = e$. So $K \cap AN = \{e\}$. If $kan = k'a'n'$, then $k = k'$ and $an = a'n'$, and also $a = a'$ and $n = n'$.

*The differential.* Take $U \in \mathfrak{k}$, $H \in \mathfrak{a}$, $X \in \mathfrak{n}$ and move the three factors along $k\exp(sU)$, $a\exp(sH)$ and $\exp(sX)n$. The product is
$$ k \cdot \exp(sU)\exp(sH)\exp(s\operatorname{Ad}(a)X) \cdot an . $$ {#eq:ncss-moved}
Its derivative at $s = 0$ is the image of $U + H + \operatorname{Ad}(a)X$ under a left and a right translation. By part 1 this vector is $0$ only for $U = H = X = 0$. So the map is a local diffeomorphism, and its image is open.

*Onto.* Let $k_ia_in_i \to g$. The group $\operatorname{Ad}(K)$ is compact, so after a choice of a subsequence $\operatorname{Ad}(k_i) \to \operatorname{Ad}(k)$ with $k \in K$. Then $\operatorname{Ad}(a_in_i)$ converges. As above $a_i \to a \in A$ and $n_i \to n \in N$. So $k_i = g_i(a_in_i)^{-1}$ for $g_i = k_ia_in_i$ converges too, and its limit lies in the closed group $K$. Hence $g \in KAN$. The image is open and closed, and $G$ is connected.
:::

So $AN$ acts on $G/K$ simply transitively: for each point there is exactly one element that takes $eK$ to it. For $SL(2, \mathbb{R})$ the space $G/K$ is the half-plane, and
$$ \begin{pmatrix} 1 & x \\ 0 & 1 \end{pmatrix} \operatorname{diag}(\sqrt y, 1/\sqrt y) \cdot i = x + iy . $$ {#eq:ncss-half-plane}
The orbits of the three groups are in @fig:ncss-iwasawa.

::: figure fig:ncss-iwasawa {fig=g12-ncss-iwasawa width=1.0}
The orbits of $K$, $A$ and $N$ in the upper half-plane. $K$ turns about $i$. $A$ moves along the half lines from $0$, and $N$ along the horizontal lines.
:::

::: pitfall pit:ncss-orders (The order of the factors)
The inverse of $kan$ is $n^{-1}a^{-1}k^{-1}$, so also $G = NAK$, with other factors. For $g = \begin{pmatrix} 2 & 1 \\ 1 & 1 \end{pmatrix}$ the diagonal factor is $\operatorname{diag}(2.2361, 0.4472)$ for $kan$ and $\operatorname{diag}(0.7071, 1.4142)$ for $nak$. The second one follows from $g(i) = \frac{3 + i}{2}$ and @eq:ncss-half-plane. This chapter uses $kan$. Books differ here.
:::

::: corollary cor:ncss-kak (The decomposition $K\overline{A^+}K$) {lean="none: the proof needs the Cartan decomposition of a group, which this library has not stated yet"}
Each $g \in G$ is $k_1\exp(H)k_2$ with $k_1, k_2 \in K$ and $H \in \overline{\mathfrak{a}^+}$. The element $H$ is unique.
:::

We write $\overline{A^+} = \exp\overline{\mathfrak{a}^+}$. For $SL(n, \mathbb{R})$ the entries of $\exp H$ are the singular values of $g$ in decreasing order (@cor:spec-svd).

::: proof
Let $g = k\exp X$ with $X \in \mathfrak{p}$. By @thm:ncss-a-conjugate $X = \operatorname{Ad}(k')H$ with $H \in \mathfrak{a}$. The orbit $WH$ meets $\overline{\mathfrak{a}^+}$ (@prop:wgrp-fundamental-domain). As $W$ is the image of $N_K(\mathfrak{a})$, we can change $k'$ so that $H \in \overline{\mathfrak{a}^+}$. Then $g = kk'\exp(H)k'^{-1}$.

Let $g = k_1\exp(H)k_2$. With $\Theta$ of @thm:ncss-cartan we get $\Theta(g)^{-1}g = k_2^{-1}\exp(2H)k_2 = \exp(2\operatorname{Ad}(k_2^{-1})H)$. So $g$ determines $\operatorname{Ad}(k_2^{-1})H \in \mathfrak{p}$. If $H'$ is another choice, then $H$ and $H'$ are conjugate under $\operatorname{Ad}(K)$, so they lie in one orbit of $W$ (@cor:ncss-orbits). This orbit has only one point in $\overline{\mathfrak{a}^+}$.
:::

The outer factors are not unique. If $m \in K$ commutes with $\exp H$, then $k_1m$ and $m^{-1}k_2$ do as well. In the hyperbolic disk these are polar coordinates: $k_1$ is the direction and $H$ the distance from the center (@fig:ncss-kak). At the center there is no direction.

::: figure fig:ncss-kak {fig=g12-ncss-kak width=0.6}
Polar coordinates in the hyperbolic disk. The point $k\exp(H) \cdot 0$ for $H = \operatorname{diag}(t, -t)$ has the distance $2t$ from the center. The circles belong to $t = 0.25, 0.5, 0.75, \dots$.
:::

::: check chk:ncss-iwasawa
1. Which three groups does the theorem give for $SL(n, \mathbb{C})$, and which for a compact group?
2. Write $\begin{pmatrix} 1 & 0 \\ 1 & 1 \end{pmatrix}$ as $kan$.
:::
