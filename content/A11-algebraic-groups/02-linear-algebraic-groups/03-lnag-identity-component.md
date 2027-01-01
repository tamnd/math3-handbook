---
title: The identity component
---

A variety has finitely many [[irreducible-component|irreducible components]] (@sec:avar-components). For an algebraic group they are the cosets of one closed normal subgroup, and they are also the connected components. We then show that curves through $e$ generate closed connected subgroups.

## Components

::: theorem thm:lnag-identity-component (The identity component) {lean="none: Mathlib has no group objects in the category of varieties as sets of points"}
Let $G$ be an algebraic group.

1. Exactly one irreducible component $G^\circ$ of $G$ contains $e$.
2. $G^\circ$ is a closed normal subgroup of finite index in $G$.
3. The cosets of $G^\circ$ are the irreducible components of $G$, and they are also the connected components of $G$.
4. Each closed subgroup of finite index in $G$ contains $G^\circ$.
:::

*Plan of the proof.*

- The components through $e$ are finitely many; their product is irreducible and contains each of them, so there is only one.
- The product, the inverse and the conjugates of $G^\circ$ are irreducible and contain $e$, so they lie in $G^\circ$.
- The cosets of $G^\circ$ are components, pairwise disjoint, and they cover $G$.
- A closed subgroup of finite index is open, and it meets $G^\circ$ in an open and closed subset.

::: proof
We use two facts on a variety $X$ with the components $X_1, \dots, X_m$. An irreducible subset $Y \subseteq X$ lies in some $X_i$, since $Y$ is the union of the closed sets $Y \cap X_i$. The image of an irreducible space under a continuous map is irreducible.

1. Let $X_1, \dots, X_s$ be the components of $G$ that contain $e$. The product $X_1 \times \dots \times X_s$ is irreducible by @prop:vdim-product, so its image $X_1 \cdots X_s$ under multiplication is irreducible, and so is its closure $Y$. Since $e \in X_j$ for each $j$, the set $X_1 \cdots X_s$ contains each $X_i$. So $X_i \subseteq Y$, and $X_i = Y$ since $X_i$ is a maximal irreducible closed set. Hence $X_1 = \dots = X_s$, and $s = 1$.
2. The set $G^\circ G^\circ$ is the image of $G^\circ \times G^\circ$, so it is irreducible, and it contains $e$. So it lies in a component through $e$, which is $G^\circ$. The sets $(G^\circ)^{-1}$ and $gG^\circ g^{-1}$ for $g \in G$ are components, since inversion and conjugation are isomorphisms of the variety $G$, and they contain $e$. So they equal $G^\circ$. Hence $G^\circ$ is a normal subgroup, and it is closed.
3. Each coset $gG^\circ$ is a component, since $x \mapsto gx$ is an isomorphism of varieties. Two cosets are equal or disjoint. There are finitely many components, so there are finitely many cosets, and $G = g_1G^\circ \cup \dots \cup g_tG^\circ$ is a disjoint union. A component $X$ is irreducible, so it lies in some $g_iG^\circ$, and it equals $g_iG^\circ$ by maximality. So the components are the cosets, and $G^\circ$ has finite index $t$. The complement of a coset is a finite union of closed cosets, so each coset is open and closed. An irreducible space is connected, so each coset is connected. A connected set that meets a coset lies in it, since the coset is open and closed. So the cosets are the connected components.
4. Let $H$ be a closed subgroup of finite index. Its cosets are closed, and $G \setminus H$ is a finite union of them, so $H$ is open. Then $H \cap G^\circ$ is open and closed in $G^\circ$, and it contains $e$. Since $G^\circ$ is connected, $H \cap G^\circ = G^\circ$.
:::

::: definition def:lnag-identity-component (Identity component) {lean="none: Mathlib has no group objects in the category of varieties as sets of points"}
The subgroup $G^\circ$ of @thm:lnag-identity-component is the **identity component of the algebraic group** $G$. The group $G$ is *connected* when $G = G^\circ$.
:::

So for an algebraic group the words irreducible and connected mean the same. All components of $G$ are translates of $G^\circ$, so they have the same dimension, and $\dim G = \dim G^\circ$.

::: example ex:lnag-connected (Connected groups)
The group $\mathrm{GL}_n$ is the open subset $\det \neq 0$ of the irreducible variety $k^{n^2}$, so it is irreducible (@prop:avar-dense). In the same way $D_n \cong \mathbb{G}_m^n$ is open in $k^n$. The variety $U_n$ is isomorphic to $k^{n(n-1)/2}$ by its entries above the diagonal. The map $D_n \times U_n \to B_n$, $(d, u) \mapsto du$, is an isomorphism of varieties, with the inverse $b \mapsto (d, d^{-1}b)$, where $d$ is the diagonal part of $b$. So all four groups are connected.
:::

::: example ex:lnag-o2 (The components of $\mathrm{O}_2$)
Let $q_2(x_1, x_2) = x_1x_2$ and let $\mathrm{O}(q_2)$ be the group of the $g \in \mathrm{GL}_2$ with $q_2(gx) = q_2(x)$. For $g$ with the rows $(a, b)$ and $(c, d)$,
$$ q_2(gx) = ac\,x_1^2 + (ad + bc)\,x_1x_2 + bd\,x_2^2 . $$
So $g \in \mathrm{O}(q_2)$ exactly when $ac = 0$, $bd = 0$ and $ad + bc = 1$. If $a \neq 0$, then $c = 0$, $ad = 1$ and $b = 0$, so $g = \operatorname{diag}(t, t^{-1})$. If $a = 0$, then $bc = 1$ and $d = 0$. Let $T$ be the group of the $\operatorname{diag}(t, t^{-1})$ and $s = E_{12} + E_{21}$. Then
$$ \mathrm{O}(q_2) = T \cup sT , $$
a disjoint union of two closed sets, each isomorphic to $\mathbb{G}_m$. So $\mathrm{O}(q_2)^\circ = T$ has index $2$, in every characteristic. On $sT$ the determinant is $-1$. For $\operatorname{char} k = 2$ this is $1$, so $\det$ does not tell the two components apart.
:::

For $\operatorname{char} k \neq 2$ the form $x^2 + y^2$ becomes $x_1x_2$ with $x_1 = x + iy$ and $x_2 = x - iy$, where $i^2 = -1$. @fig:lnag-components shows its group over $\mathbb{R}$. Under this change of coordinates the matrix $s = E_{12} + E_{21}$ of @ex:lnag-o2 becomes $\operatorname{diag}(1, -1)$.

::: figure fig:lnag-components {fig=a11-lnag-components width=0.7}
The real points of the orthogonal group of $x^2 + y^2$: the identity component, a circle through $e$, and its coset by $s = \operatorname{diag}(1, -1)$, a second circle.
:::

## Orthogonal groups

For $n = 2m$ or $n = 2m + 1$ the split quadratic form on $k^n$ is
$$ q_n(x) = x_1x_{m+1} + x_2x_{m+2} + \dots + x_mx_{2m} \quad (+\, x_{2m+1}^2 \text{ if } n = 2m + 1) . $$ {#eq:lnag-split-form}
Let $\mathrm{O}(q_n)$ be the group of the $g \in \mathrm{GL}_n$ with $q_n(gx) = q_n(x)$. The coefficients of $q_n(gx) - q_n(x)$ are polynomials in the entries of $g$, so $\mathrm{O}(q_n)$ is a closed subgroup. We define
$$ \mathrm{SO}_n = \mathrm{O}(q_n)^\circ $$
in every characteristic. The polar form of $q_n$ is $b(x, y) = q_n(x + y) - q_n(x) - q_n(y)$.

- For $\operatorname{char} k \neq 2$ the form $b$ is nondegenerate, and $g^{\mathsf T}Bg = B$ for its matrix $B$, so $\det g = \pm 1$ on $\mathrm{O}(q_n)$. The image $\det(\mathrm{SO}_n)$ is irreducible and contains $1$, so it is $\{1\}$. @exr:lnag-so-connected shows that $\mathrm{SO}_n$ is exactly the kernel of $\det$ on $\mathrm{O}(q_n)$.
- For $\operatorname{char} k = 2$ and $n = 2m + 1$ we have $b(x, y) = \sum_{i \le m} (x_iy_{m+i} + x_{m+i}y_i)$, since $2x_ny_n = 0$. So $b$ has the radical line $ke_n$. Section 6.6 uses this line. Here $\mathrm{O}(q_n)$ is connected, so $\mathrm{SO}_n = \mathrm{O}(q_n)$. In short: each $g \in \mathrm{O}(q_n)$ keeps the radical line, so $ge_n = \lambda e_n$, and $q_n(e_n) = 1$ gives $\lambda^2 = 1$, so $\lambda = 1$. On $k^n/ke_n$, identified with the span $W$ of $e_1, \dots, e_{2m}$, the form $b$ has the matrix $J_m$, since $-1 = 1$. So $g$ gives an element $\pi(g)$ of $\mathrm{Sp}_{2m}$, and $\pi$ is a homomorphism. It is injective: if $gx = x + f(x)e_n$ for all $x$, then $q_n(gx) = q_n(x) + f(x)^2$, so $f = 0$. It is onto: for $h \in \mathrm{Sp}_{2m}$ the form $Q(w) = q_n(w) - q_n(hw)$ on $W$ has the polar form $0$, so $Q = \sum_i c_iw_i^2$ is the square of the linear form $\ell = \sum_i \sqrt{c_i}\,w_i$, and $g(w + te_n) = hw + (\ell(w) + t)e_n$ lies in $\mathrm{O}(q_n)$ with $\pi(g) = h$. The image $\pi(\mathrm{O}(q_n)^\circ)$ is a closed subgroup of finite index (@prop:lnag-image, @thm:lnag-identity-component) of the connected group $\mathrm{Sp}_{2m}$ (@exr:lnag-sp-connected), so it is all of $\mathrm{Sp}_{2m}$. Since $\pi$ is injective, $\mathrm{O}(q_n)^\circ = \mathrm{O}(q_n)$. For $n = 1$ this says that $\mathrm{O}(q_1) = \{1\}$.

In characteristic $2$ we never define $\mathrm{SO}_n$ by $\det = 1$: there $\det g = 1$ on $sT$ in @ex:lnag-o2. The symplectic group $\mathrm{Sp}_{2m}$ of the form with the matrix $J_m = \begin{pmatrix} 0 & 1_m \\ -1_m & 0 \end{pmatrix}$, in blocks of size $m$, is the group of the $g$ with $g^{\mathsf T}J_mg = J_m$. It is a closed subgroup of $\mathrm{GL}_{2m}$, and it is connected (@exr:lnag-sp-connected).

## Generation by curves

::: lemma lem:lnag-uv (Two large subsets) {lean="none: Mathlib has no group objects in the category of varieties as sets of points"}
Let $G$ be a connected algebraic group, and let $U, V \subseteq G$ each contain a nonempty open subset of $G$. Then $UV = G$.
:::

::: proof
Let $U_0 \subseteq U$ and $V_0 \subseteq V$ be nonempty open, and let $g \in G$. The set $gV_0^{-1}$ is nonempty and open, since inversion and translation are isomorphisms of varieties. Two nonempty open subsets of the irreducible space $G$ meet (@prop:avar-dense). So there is $u \in U_0 \cap gV_0^{-1}$, with $u = gv^{-1}$ for some $v \in V_0$. Then $g = uv \in UV$.
:::

::: proposition prop:lnag-generation (Generation by irreducible families) {lean="none: Mathlib has no group objects in the category of varieties as sets of points"}
Let $G$ be an algebraic group, and for each $i$ in a set $I$ let $\varphi_i \colon X_i \to G$ be a morphism from an irreducible variety $X_i$, with $e \in Y_i = \varphi_i(X_i)$. Let $H$ be the subgroup generated by the sets $Y_i$. Then $H$ is closed and connected. There are indices $a_1, \dots, a_m$ in $I$ and signs $\sigma_j = \pm 1$ with
$$ H = Y_{a_1}^{\sigma_1}Y_{a_2}^{\sigma_2} \cdots Y_{a_m}^{\sigma_m} , \qquad m \le 2 \dim H \le 2 \dim G . $$ {#eq:lnag-generation}
:::

*Plan of the proof.*

- Add the inverses $Y_i^{-1}$ to the family, and form the products $Y_{\mathbf a}$ along words $\mathbf a$.
- Take a word whose closure $Z = \overline{Y_{\mathbf a}}$ has the largest dimension, and among those a shortest one.
- By maximality $ZY_b \subseteq Z$ for each $b$, so $Z = \overline{H}$, and the length $r$ of the word is at most $\dim Z$.
- $Y_{\mathbf a}$ contains a nonempty open subset of $Z$, so $H = Y_{\mathbf a}Y_{\mathbf a}$ by @lem:lnag-uv.

::: proof
*Words.* Enlarge the family by the morphisms $x \mapsto \varphi_i(x)^{-1}$ on $X_i$, with the images $Y_i^{-1}$. Call the new index set $I'$. For a word $\mathbf a = (a_1, \dots, a_r)$ in $I'$ let $Y_{\mathbf a} = Y_{a_1} \cdots Y_{a_r}$, with $Y_{\mathbf a} = \{e\}$ for $r = 0$. It is the image of the irreducible variety $X_{a_1} \times \dots \times X_{a_r}$ (@prop:vdim-product) under a morphism, so $Y_{\mathbf a}$ and $\overline{Y_{\mathbf a}}$ are irreducible. Each element of $H$ is a product of elements of the sets $Y_i$ and $Y_i^{-1}$, so $H$ is the union of the sets $Y_{\mathbf a}$. For subsets $A, B \subseteq G$ we have $\overline{A}b = \overline{Ab} \subseteq \overline{AB}$ for $b \in B$, so
$$ \overline{AB} = \overline{\overline{A}B} . $$ {#eq:lnag-closure-product}

*The choice.* All $\dim \overline{Y_{\mathbf a}}$ are at most $\dim G$. Choose $\mathbf a$ with the largest $\dim \overline{Y_{\mathbf a}}$, and among these a word of the least length $r$. Let $Z = \overline{Y_{\mathbf a}}$.

*$Z$ is a group.* Let $b \in I'$. Since $e \in Y_b$, we have $Y_{\mathbf a} \subseteq Y_{\mathbf a}Y_b = Y_{\mathbf a b}$, so $Z \subseteq \overline{Y_{\mathbf a b}}$. Both sets are irreducible and closed, and $\dim \overline{Y_{\mathbf ab}} \le \dim Z$ by the choice. A proper irreducible closed subset has a smaller dimension, since a chain in it extends by the larger set (@def:vdim-dimension). So $Z = \overline{Y_{\mathbf ab}}$, and by @eq:lnag-closure-product
$$ ZY_b \subseteq \overline{ZY_b} = \overline{Y_{\mathbf a}Y_b} = Z . $$
By induction $ZY_{\mathbf w} \subseteq Z$ for each word $\mathbf w$, so $ZH \subseteq Z$. Since $e \in Y_{\mathbf a} \subseteq Z$, this gives $H \subseteq Z$. Also $Z \subseteq \overline{H}$, since $Y_{\mathbf a} \subseteq H$. So $Z = \overline{H}$, a closed subgroup by @prop:lnag-subgroup, and it is irreducible, so it is connected.

*The length.* For $s \le r$ let $\mathbf a(s) = (a_1, \dots, a_s)$. Since $e \in Y_{a_{s+1}}$, the closures form a chain $\overline{Y_{\mathbf a(0)}} \subseteq \overline{Y_{\mathbf a(1)}} \subseteq \dots \subseteq \overline{Y_{\mathbf a(r)}} = Z$. Suppose $\overline{Y_{\mathbf a(s)}} = \overline{Y_{\mathbf a(s+1)}}$ for some $s$, and let $\mathbf c = (a_{s+2}, \dots, a_r)$. By @eq:lnag-closure-product
$$ \overline{Y_{\mathbf a(s)}Y_{\mathbf c}} = \overline{\overline{Y_{\mathbf a(s)}}\,Y_{\mathbf c}} = \overline{\overline{Y_{\mathbf a(s+1)}}\,Y_{\mathbf c}} = Z , $$
and the word $\mathbf a$ without its letter $a_{s+1}$ is shorter with the same closure $Z$. This contradicts the choice. So the chain is strict, it has length $r$, and $r \le \dim Z = \dim H$.

*The product.* The morphism $X_{a_1} \times \dots \times X_{a_r} \to Z$ is dominant, so $Y_{\mathbf a}$ contains a nonempty open subset of $Z$ by @prop:vdim-image. By @lem:lnag-uv in the connected group $Z$ we get $Y_{\mathbf a}Y_{\mathbf a} = Z$. Since $Y_{\mathbf a}Y_{\mathbf a} \subseteq H \subseteq Z$, this gives $H = Z = Y_{\mathbf a}Y_{\mathbf a}$. This is a product as in @eq:lnag-generation with $m = 2r \le 2\dim H \le 2 \dim G$.
:::

The proof gives more than the statement: one word $\mathbf a$ of length $r \le \dim H$, used twice. If the family is already closed under inverses, then the letters of $\mathbf a$ come from the family itself.

::: example ex:lnag-generation-plane (Two curves in the plane)
Let $G = \mathbb{G}_a^2$ with the law written as addition, $X_1 = X_2 = k$, $\varphi_1(s) = (s, 0)$ and $\varphi_2(t) = (t, t^3)$. For $(x, y) \in G$ choose $t$ with $t^3 = y$. Then $(x, y) = (x - t, 0) + (t, t^3)$, so $Y_1 + Y_2 = G$ (@fig:lnag-generation). Here the word $(1, 2)$ already has the closure $G$, and $r = 2 = \dim G$.
:::

::: figure fig:lnag-generation {fig=a11-lnag-generation width=0.6}
The line $Y_1 = \{(s, 0)\}$, the curve $Y_2 = \{(t, t^3)\}$, and the translates $Y_1 + (t, t^3)$ of the line by points of $Y_2$: the lines $y = t^3$. The translates cover the plane, so $Y_1 + Y_2 = \mathbb{G}_a^2$.
:::

For subgroups $H, K$ of $G$ let $(H, K)$ be the subgroup generated by the commutators $(h, k) = hkh^{-1}k^{-1}$.

::: corollary cor:lnag-commutator (Commutator groups) {lean="none: Mathlib has no group objects in the category of varieties as sets of points"}
Let $H, K$ be closed subgroups of $G$, with $K$ connected. Then $(H, K)$ is closed and connected. If $G$ is connected, then each term $G^{(i+1)} = (G^{(i)}, G^{(i)})$ of the derived series, with $G^{(0)} = G$, is closed and connected.
:::

::: proof
For $h \in H$ the map $K \to G$, $k \mapsto hkh^{-1}k^{-1}$, is a morphism from the irreducible variety $K$, and it maps $e$ to $e$. The images of these maps generate $(H, K)$, so @prop:lnag-generation applies. The second part follows by induction on $i$, with $H = K = G^{(i)}$.
:::

::: example ex:lnag-sl-connected (The special linear group)
For $i \neq j$ the map $x_{ij} \colon \mathbb{G}_a \to \mathrm{SL}_n$, $t \mapsto 1 + tE_{ij}$, is a morphism with $x_{ij}(0) = 1$. Left multiplication by $1 + tE_{ij}$ adds $t$ times row $j$ to row $i$, and right multiplication adds $t$ times column $i$ to column $j$. Let $g \in \mathrm{SL}_n$. With these steps we reach $g_{21} \neq 0$, then $g_{11} = 1$, and then the entries $0$ in the rest of the first row and the first column. The block that remains has determinant $1$, and by induction on $n$ it becomes $1$. So the images of the $x_{ij}$ generate $\mathrm{SL}_n$, and by @prop:lnag-generation the group $\mathrm{SL}_n$ is connected. Its dimension is $n^2 - 1$ (@exr:vdim-sl).
:::

::: check chk:lnag-identity-component
1. Let $\operatorname{char} k \neq 2$ and $G = \mu_2 \times \mathbb{G}_m \subseteq \mathbb{G}_m^2$, with $\mu_2 = \{\pm 1\}$. Find $G^\circ$ and the components of $G$.
2. Show that a connected group has no closed subgroup of finite index other than itself.
3. In @ex:lnag-o2, compute $s\operatorname{diag}(t, t^{-1})s^{-1}$.
:::
