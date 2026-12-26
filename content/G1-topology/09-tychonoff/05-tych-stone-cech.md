---
title: The Stone-Čech compactification
---

The one-point compactification of @def:tcpt-one-point adds as few points as possible to a locally compact Hausdorff space. This section adds as many as possible. By @thm:ury-cube-embedding, a completely regular space $X$ sits in a cube $[0, 1]^J$. The cube is compact by @thm:tych-tychonoff, so the closure of $X$ in it is a compact Hausdorff space that contains $X$ as a dense subspace. This closure has a universal property.

::: definition def:tych-stone-cech (Stone-Čech compactification)
Let $X$ be a completely regular space. A **Stone-Čech compactification** of $X$ is a compact Hausdorff space $\beta X$ with an embedding $\iota \colon X \to \beta X$ whose image is dense, and with the following extension property. For each continuous map $f \colon X \to K$ to a compact Hausdorff space $K$ there is a unique continuous $\bar{f} \colon \beta X \to K$ with $\bar{f} \circ \iota = f$.
:::

::: lean def:tych-stone-cech
:::

::: theorem thm:tych-stone-cech (Existence and uniqueness) {lean="none: this library has only the existence, not the uniqueness"}
Each completely regular space $X$ has a Stone-Čech compactification. If $(\beta X, \iota)$ and $(\beta' X, \iota')$ are two of them, then there is a homeomorphism $h \colon \beta X \to \beta' X$ with $h \circ \iota = \iota'$.
:::

::: proof
First a remark on uniqueness of maps. Let $g_1, g_2 \colon Z \to K$ be continuous, with $K$ a Hausdorff space. If $g_1(z) \ne g_2(z)$, then disjoint open sets about $g_1(z)$ and $g_2(z)$ give an open set about $z$ on which $g_1 \ne g_2$. So the set where $g_1 = g_2$ is closed. If it is dense, then $g_1 = g_2$.

Existence. Let $J$ be the set of the continuous maps $X \to [0, 1]$, and let $e \colon X \to [0, 1]^J$ be the embedding $e(x) = (u(x))_{u \in J}$ of @thm:ury-cube-embedding. Let $\beta X$ be the closure of $e(X)$ and $\iota = e$. The cube is compact by @thm:tych-tychonoff and a Hausdorff space by @prop:tych-hausdorff-product. So $\beta X$ is a compact Hausdorff space by @thm:tcpt-closed-subset, and $e(X)$ is dense in it.

Let $f \colon X \to K$ be continuous, with $K$ compact Hausdorff. The space $K$ is normal by @thm:sax-compact-normal, so it is completely regular. Let $I$ be the set of the continuous maps $K \to [0, 1]$, and let $e_K \colon K \to [0, 1]^I$ be its embedding. For $g \in I$ the map $g \circ f$ is in $J$. Define $\varphi \colon [0, 1]^J \to [0, 1]^I$ by $\varphi(t)_g = t_{g \circ f}$. Each coordinate of $\varphi$ is a projection, so $\varphi$ is continuous by @thm:spq-product-universal. For $x \in X$ we have $\varphi(e(x)) = (g(f(x)))_{g \in I} = e_K(f(x))$.

The set $e_K(K)$ is compact by @thm:tcpt-image, so it is closed in the cube by @thm:tcpt-compact-closed. It contains $\varphi(e(X))$, and $\varphi$ is continuous, so it contains $\varphi(\beta X)$. Put $\bar{f} = e_K^{-1} \circ \varphi$ on $\beta X$. It is continuous, since $e_K$ is an embedding, and $\bar{f}(e(x)) = f(x)$. By the remark, $\bar{f}$ is unique.

Uniqueness. Apply the property of $\beta X$ to $\iota'$ and the property of $\beta' X$ to $\iota$. This gives continuous maps $h \colon \beta X \to \beta' X$ and $k \colon \beta' X \to \beta X$ with $h \circ \iota = \iota'$ and $k \circ \iota' = \iota$. Then $k \circ h$ and the identity agree on the dense set $\iota(X)$, so $k \circ h$ is the identity by the remark. In the same way $h \circ k$ is the identity, and $h$ is a homeomorphism.
:::

E. Čech built $\beta X$ in 1937 in this way, as a closure in a cube [@cech1937]. In the same year M. H. Stone found it by a different method, which works with the closed sets and Boolean algebras [@stone1937].

## The space of ultrafilters on the natural numbers

For a discrete space the Stone-Čech compactification has a concrete form. We do it for $\mathbb{N}$. Let $\beta \mathbb{N}$ be the set of all ultrafilters on $\mathbb{N}$. For $A \subseteq \mathbb{N}$, put $\hat{A} = \{ \mathcal{U} \in \beta \mathbb{N} : A \in \mathcal{U} \}$. For $n \in \mathbb{N}$, let $\iota(n)$ be the principal ultrafilter of the sets that contain $n$.

::: theorem thm:tych-beta-n (Ultrafilters on the natural numbers)
1. The sets $\hat{A}$ form a basis of a topology on $\beta \mathbb{N}$, and each $\hat{A}$ is open and closed.
2. With this topology, $\beta \mathbb{N}$ is a compact Hausdorff space, and $\iota$ is an embedding of the discrete space $\mathbb{N}$ with dense image.
3. Let $f \colon \mathbb{N} \to K$ be a map to a compact Hausdorff space $K$. For $\mathcal{U} \in \beta \mathbb{N}$, let $\bar{f}(\mathcal{U})$ be the limit of the image ultrafilter $f(\mathcal{U})$. Then $\bar{f}$ is continuous and $\bar{f} \circ \iota = f$.

So $(\beta \mathbb{N}, \iota)$ is the Stone-Čech compactification of $\mathbb{N}$.
:::

::: proof
1. An ultrafilter contains $A \cap B$ exactly when it contains $A$ and $B$, so $\hat{A} \cap \hat{B} = \widehat{A \cap B}$. Also $\hat{\mathbb{N}} = \beta \mathbb{N}$. So the sets $\hat{A}$ form a basis. Each ultrafilter contains exactly one of $A$ and $\mathbb{N} \setminus A$, so the complement of $\hat{A}$ is the open set $\widehat{\mathbb{N} \setminus A}$.

2. If $\mathcal{U} \ne \mathcal{V}$, then some $A$ is in $\mathcal{U}$ and not in $\mathcal{V}$, so $\mathbb{N} \setminus A \in \mathcal{V}$. The disjoint open sets $\hat{A}$ and $\widehat{\mathbb{N} \setminus A}$ separate $\mathcal{U}$ and $\mathcal{V}$. For compactness, send $\mathcal{U}$ to its indicator function $\chi_{\mathcal{U}}$ in the Cantor cube $\{ 0, 1 \}^{\mathcal{P}(\mathbb{N})}$. This map is injective. A function $\chi$ on $\mathcal{P}(\mathbb{N})$ is the indicator function of an ultrafilter exactly when $\chi(\varnothing) = 0$ and, for all $A$ and $B$, $\chi(A \cap B) = \min(\chi(A), \chi(B))$ and $\chi(A) + \chi(\mathbb{N} \setminus A) = 1$. Each condition involves finitely many coordinates, so it holds on a closed set. Thus the image of $\beta \mathbb{N}$ is closed, and it is compact by @thm:tych-cantor-cube and @thm:tcpt-closed-subset. The subbasic open sets $\chi(A) = 1$ and $\chi(A) = 0$ of the cube meet the image in the images of $\hat{A}$ and $\widehat{\mathbb{N} \setminus A}$. So the map is a homeomorphism onto its image, and $\beta \mathbb{N}$ is compact. Next, $\widehat{\{ n \}} = \{ \iota(n) \}$, so the points $\iota(n)$ are isolated and $\iota$ is an embedding of the discrete space $\mathbb{N}$. A nonempty $\hat{A}$ has $A \ne \varnothing$, and it contains $\iota(a)$ for each $a \in A$. So $\iota(\mathbb{N})$ is dense.

3. The image $f(\mathcal{U})$ is an ultrafilter on $K$ by @prop:fil-image-ultrafilter. It converges by @thm:fil-compact-ultrafilters, and its limit is unique since $K$ is a Hausdorff space. So $\bar{f}$ is well defined. The image of $\iota(n)$ is the principal ultrafilter at $f(n)$, which converges to $f(n)$. The continuity of $\bar{f}$ is @exr:tych-beta-n-extension.

Each map from the discrete space $\mathbb{N}$ is continuous, so parts 2 and 3 give the property of @def:tych-stone-cech. Uniqueness of $\bar{f}$ follows from the remark in the proof of @thm:tych-stone-cech.
:::

@fig:tych-beta-n shows the basic open set $\hat{A}$ for the even numbers. The principal ultrafilters are few: there are only countably many. Each other point of $\beta \mathbb{N}$ is a free ultrafilter, and its existence needs the ultrafilter lemma, @thm:club-ultrafilter-exists. There are many of them.

::: proposition prop:tych-beta-n-size (The size of $\beta \mathbb{N}$)
The space $\beta \mathbb{N}$ has $2^{\mathfrak{c}}$ points, where $\mathfrak{c}$ is the cardinality of $\mathbb{R}$.
:::

The upper bound is easy, since an ultrafilter is a subset of $\mathcal{P}(\mathbb{N})$, and $\mathcal{P}(\mathcal{P}(\mathbb{N}))$ has $2^{\mathfrak{c}}$ elements. We do not prove the lower bound; Engelking gives a proof [@engelking1989].

::: figure fig:tych-beta-n {fig=g1-tych-beta-n width=0.9}
The space $\beta \mathbb{N}$. The points $\iota(0), \iota(1), \dots$ lie on a line and are isolated; the free ultrafilters form the closed set at the right. The set $\hat{A}$ for the even numbers $A$ is shaded. It holds the points $\iota(n)$ with $n$ even and the free ultrafilters that contain $A$. Its complement, the set for the odd numbers, is also open.
:::

A bounded sequence $(x_n)$ of real numbers is a map from $\mathbb{N}$ to a compact interval. By part 3, it extends to $\beta \mathbb{N}$. The value of the extension at a free ultrafilter $\mathcal{U}$ is a limit of $(x_n)$ along $\mathcal{U}$, and it exists for each bounded sequence. Such limits give a way to assign a limit to each bounded sequence that agrees with the usual limit on convergent sequences.

::: check chk:tych-stone-cech
1. What is the Stone-Čech compactification of a compact Hausdorff space $X$?
2. Is the set $\hat{A}$ for the finite set $A = \{ 0, 1, 2 \}$ finite?
3. Let $x_n = (-1)^n$, and let $\mathcal{U}$ be a free ultrafilter that contains the even numbers. What is $\bar{x}(\mathcal{U})$?
:::
