---
title: The closed subgroup theorem
---

A subgroup of $GL(n, \mathbb{R})$ that is a closed subset is a Lie group. G4 proves this [[closed-subgroup-theorem|closed subgroup theorem]] (@thm:lgp-closed-subgroup) with products of matrices $e^Xe^Y$. In a general Lie group there are no matrices. The exponential map takes their place, and one lemma about sequences does the work.

Let $G$ be a Lie group with the Lie algebra $\mathfrak{g}$, and let $H$ be a closed subgroup. We fix a norm on $\mathfrak{g}$. If $H$ is going to be a Lie group, then its Lie algebra must be
$$ \mathfrak{h} = \{ X \in \mathfrak{g} : \exp(tX) \in H \text{ for all } t \in \mathbb{R} \} . $$ {#eq:gsub-algebra}

## Limits of directions

::: lemma lem:gsub-limit (Limits of directions) {lean="none: Mathlib has no exponential map of a Lie group"}
Let $H$ be a closed subgroup of $G$. Let $X_k \in \mathfrak{g}$ with $X_k \ne 0$, $X_k \to 0$ and $\exp X_k \in H$ for all $k$. If $X_k/|X_k| \to X$, then $X \in \mathfrak{h}$.
:::

::: proof
Fix $t \in \mathbb{R}$, and let $m_k$ be the largest integer with $m_k|X_k| \le t$. Then $\big| m_k|X_k| - t \big| \le |X_k| \to 0$. So
$$ m_kX_k = \big( m_k|X_k| \big) \, \frac{X_k}{|X_k|} \longrightarrow tX . $$
Now $\exp(m_kX_k) = (\exp X_k)^{m_k} \in H$. The exponential map is continuous and $H$ is closed, so $\exp(tX) \in H$.
:::

The lemma says that a sequence of $H$ that goes to $e$ gives a whole one-parameter subgroup of $H$, if its directions converge (@fig:gsub-limit). Small steps in almost the direction $X$ add up to a long way in the direction $X$. The elements $X_k$ need not lie in $\mathfrak{h}$.

::: figure fig:gsub-limit {fig=g12-gsub-limit width=1.0}
The limit lemma. (a) Logarithms $X_k$ of elements of $H$, with their multiples $m_kX_k$ close to the circle of radius $t$. The directions tend to $X$, and the last multiples tend to $tX$. (b) The dense line $L$ of slope $\sqrt 2$ on the torus, with its returns to the vertical axis. They tend to $(0, 0)$ in the direction $(0, 1)$. But $(0, t)$ is in $L$ only for countably many $t$. The lemma fails, because $L$ is not closed.
:::

## The theorem

::: theorem thm:gsub-closed-subgroup (Closed subgroups are Lie groups) {lean="none: the proof needs the exponential map of a Lie group, which Mathlib does not have"}
Let $H$ be a closed subgroup of a Lie group $G$. Then $H$ is an [[embedded-submanifold|embedded submanifold]] of $G$ and a Lie group with this smooth structure. Its Lie algebra is the subalgebra $\mathfrak{h}$ of @eq:gsub-algebra.
:::

::: proof
*Step 1: $\mathfrak{h}$ is a subalgebra, and $\operatorname{Ad}(h)\mathfrak{h} = \mathfrak{h}$ for $h \in H$.* By definition $\mathfrak{h}$ contains the multiples of its elements. Let $X, Y \in \mathfrak{h}$ with $X + Y \ne 0$. For large $k$ the Baker-Campbell-Hausdorff formula (@thm:gexp-dynkin, with @eq:gexp-remainder) gives
$$ \exp(X/k) \exp(Y/k) = \exp Z_k , \qquad Z_k = \frac{1}{k}(X + Y) + O(k^{-2}) . $$ {#eq:gsub-sum}
So $Z_k \to 0$, and $Z_k \ne 0$ for large $k$. The direction $Z_k/|Z_k|$ tends to $(X + Y)/|X + Y|$, and $\exp Z_k \in H$. By @lem:gsub-limit, $X + Y \in \mathfrak{h}$. For $h \in H$ and $Y \in \mathfrak{h}$ we have $\exp(t\operatorname{Ad}(h)Y) = h\exp(tY)h^{-1} \in H$ by @thm:gliea-ad, so $\operatorname{Ad}(h)Y \in \mathfrak{h}$. For $X, Y \in \mathfrak{h}$ the curve $\operatorname{Ad}(\exp tX)Y$ therefore lies in the vector space $\mathfrak{h}$, and so does its derivative $[X, Y]$ at $t = 0$.

*Step 2: near $e$, only $\exp \mathfrak{h}$ is in $H$.* Choose a vector space $\mathfrak{m}$ with $\mathfrak{g} = \mathfrak{m} \oplus \mathfrak{h}$. We claim that some $\varepsilon > 0$ has the property: if $Y \in \mathfrak{m}$, $|Y| < \varepsilon$ and $\exp Y \in H$, then $Y = 0$. If not, there are $Y_k \in \mathfrak{m}$ with $Y_k \ne 0$, $Y_k \to 0$ and $\exp Y_k \in H$. The unit sphere of $\mathfrak{m}$ is compact, so we can pass to a subsequence with $Y_k/|Y_k| \to Y \in \mathfrak{m}$ and $|Y| = 1$. By @lem:gsub-limit, $Y \in \mathfrak{h}$. But $\mathfrak{m} \cap \mathfrak{h} = \{0\}$, a contradiction.

*Step 3: a [[slice-chart|slice chart]] at $e$.* Let
$$ \Phi \colon \mathfrak{m} \times \mathfrak{h} \to G , \qquad \Phi(Y, X) = \exp Y \, \exp X . $$ {#eq:gsub-phi}
Its differential at $(0, 0)$ is $(Y, X) \mapsto Y + X$, which is invertible. By the inverse function theorem there are balls $U_{\mathfrak{m}}$ and $U_{\mathfrak{h}}$ about $0$ such that $\Phi$ is a diffeomorphism of $U_{\mathfrak{m}} \times U_{\mathfrak{h}}$ onto an open set $W$. We take the radius of $U_{\mathfrak{m}}$ less than $\varepsilon$. Let $\exp Y \exp X \in W \cap H$. Then $\exp Y \in H$, and $Y = 0$ by Step 2. So
$$ H \cap W = \Phi(\{0\} \times U_{\mathfrak{h}}) = \exp U_{\mathfrak{h}} . $$ {#eq:gsub-slice}

*Step 4: the whole of $H$.* By @eq:gsub-slice, $\Phi^{-1}$ is a slice chart for $H$ at $e$. For $h \in H$ the map $L_h$ is a diffeomorphism of $G$ with $L_h(H) = H$, so it carries the slice chart to one at $h$. By @thm:sie-slice-chart, $H$ is an embedded submanifold with $T_eH = \mathfrak{h}$. The product $H \times H \to G$ and the inverse $H \to G$ are smooth with values in $H$. So they are smooth as maps into $H$, by @thm:sie-immersed-smooth, and $H$ is a Lie group. The inclusion $H \to G$ is a homomorphism of Lie groups. So by @thm:lgp-homomorphism the bracket and the exponential map of $\mathfrak{h}$ are those of $\mathfrak{g}$.
:::

The cases $\mathfrak{h} = 0$ and $\mathfrak{h} = \mathfrak{g}$ are allowed. In the first, $H \cap W = \{e\}$ and $H$ is discrete. In the second, $H$ is open. @fig:gsub-chart shows the set $W$, cut into pieces of cosets $gH$ by the coordinate $Y$.

::: figure fig:gsub-chart {fig=g12-gsub-chart width=1.0}
A neighborhood $W$ of $e$, for $G = T^2$ and $H = L_{2/3}$. (a) $W$ on the torus. The circle $H$ returns to the neighborhood of $e$, and its next strand is at the distance $1/\sqrt{13} \approx 0.277$. (b) $W$ in the coordinates $(Y, X)$. Only the line $Y = 0$ is in $H$. Each other line $Y = c$ is a piece of the coset $(\exp Y)H$.
:::

## Subgroups defined by a condition

A subgroup that is defined by equations between continuous functions is closed. So it is a Lie group, and only its Lie algebra is left to find.

::: corollary cor:gsub-centralizer (Centralizers, normalizers and stabilizers) {lean="none: the proof needs the closed subgroup theorem, which this library has not stated yet"}
Let $G$ be a Lie group.

1. For a subset $S$ of $G$ the [[centralizer|centralizer]] $Z_G(S) = \{ g : gs = sg \text{ for all } s \in S \}$ is a closed subgroup. Its Lie algebra is $\{ X : \operatorname{Ad}(s)X = X \text{ for all } s \in S \}$.
2. For a closed subgroup $H$ the [[normalizer|normalizer]] $N_G(H) = \{ g : gHg^{-1} = H \}$ is a closed subgroup. If $H$ is connected, its Lie algebra is $\{ X : [X, \mathfrak{h}] \subseteq \mathfrak{h} \}$.
3. Let $G$ act smoothly on a manifold $M$, and let $x \in M$. The [[stabilizer|stabilizer]] $G_x$ is a closed subgroup. Its Lie algebra is $\{ X : V_X(x) = 0 \}$, where $V_X$ is the vector field of @eq:lgp-generator.
:::

::: proof
1\. The set is closed as an intersection of the closed sets $\{ g : gsg^{-1} = s \}$. The element $\exp(tX)$ commutes with $s$ exactly if $\exp(t\operatorname{Ad}(s)X) = s\exp(tX)s^{-1} = \exp(tX)$. If this holds for all $t$, the derivative at $0$ gives $\operatorname{Ad}(s)X = X$. Conversely, if $\operatorname{Ad}(s)X = X$, the same formula shows that $\exp(tX)$ commutes with $s$.

2\. $N_G(H)$ is the set of the $g$ with $ghg^{-1} \in H$ and $g^{-1}hg \in H$ for all $h \in H$. For each $h$ these are closed conditions. If $\exp(tX) \in N_G(H)$ for all $t$, then $\operatorname{Ad}(\exp tX)\mathfrak{h} = \mathfrak{h}$, and the derivative at $0$ gives $[X, \mathfrak{h}] \subseteq \mathfrak{h}$. Conversely, let $[X, \mathfrak{h}] \subseteq \mathfrak{h}$. Then $\operatorname{Ad}(\exp tX) = e^{t\operatorname{ad} X}$ maps $\mathfrak{h}$ to $\mathfrak{h}$, for each $t$. So conjugation by $\exp(\pm tX)$ takes $\exp \mathfrak{h}$ into $H$. If $H$ is connected, $\exp \mathfrak{h}$ generates it (@lem:lgp-generated), and $\exp(tX) \in N_G(H)$.

3\. $G_x$ is the inverse image of the closed set $\{x\}$ under $g \mapsto gx$. If $\exp(tX)x = x$ for all $t$, then $V_X(x) = 0$. Conversely, $t \mapsto \exp(tX)x$ is the integral curve of $V_X$ through $x$. If $V_X(x) = 0$, the constant curve is an integral curve too, and the two are equal.
:::

::: example ex:gsub-normalizer (Connected is needed in part 2)
Let $G = SL(2, \mathbb{R})$ and let $H$ be the group of the matrices $\begin{pmatrix} 1 & n \\ 0 & 1 \end{pmatrix}$ with $n \in \mathbb{Z}$. It is closed and discrete, so $\mathfrak{h} = 0$, and $[X, \mathfrak{h}] \subseteq \mathfrak{h}$ holds for all $X$. An element that normalizes $H$ keeps the line $\mathbb{R}e_1$ that $H$ fixes, so it is upper triangular. With the diagonal $(a, 1/a)$ it takes $n$ to $a^2n$, so $a = \pm 1$. The normalizer has the dimension $1$, not $3$.
:::

::: check chk:gsub-closed
1. Where does the proof of @lem:gsub-limit use that $H$ is closed?
2. Find the Lie algebra of the centralizer of $\operatorname{diag}(1, 1, 2)$ in $GL(3, \mathbb{R})$, and its dimension.
3. Let $H$ be a closed subgroup of $G$ with $\mathfrak{h} = 0$. Show that a compact subset of $G$ contains only finitely many elements of $H$.
:::
