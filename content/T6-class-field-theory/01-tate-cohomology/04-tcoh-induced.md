---
title: Induced modules and the normal basis theorem
---

Some modules have all their Tate groups equal to $0$. They are the tools of this section. With them we move a Tate group up or down by one degree, and we see that $\lvert G \rvert$ kills every Tate group. The field $L$ of a Galois extension $L/K$ is such a module, because of the normal basis theorem.

In this section $G$ is a finite group, and $\otimes$ means $\otimes_{\mathbb{Z}}$. For two $G$-modules $A$ and $M$ the group $A \otimes M$ is a $G$-module with the diagonal action $g(a \otimes m) = ga \otimes gm$. The module $I_G$ is free as an abelian group on the elements $g - 1$ with $g \neq 1$.

## Induced modules

::: definition def:tcoh-induced (Induced module) {lean="none: Mathlib has the general induced representation Rep.ind; this special case over the trivial subgroup is not named there"}
Let $A$ be an abelian group. The group $\mathbb{Z}[G] \otimes A$ is a $G$-module with the action $g(x \otimes a) = gx \otimes a$, so $G$ acts on $\mathbb{Z}[G]$ only. A $G$-module is *induced* when it is isomorphic to such a module.
:::

This is the module $\operatorname{Ind}_1^G A$ of [[induced-module]] (@def:hadj-induced-module), with the trivial subgroup in place of $H$ and $\mathbb{Z}$ in place of the field $k$. Every element of $\mathbb{Z}[G] \otimes A$ has a unique form $\sum_{g} g \otimes a_g$ with $a_g \in A$. Let $\pi\colon \mathbb{Z}[G] \otimes A \to A$ be the coefficient of $1$, so $\pi(\sum_g g \otimes a_g) = a_1$. It is a homomorphism of abelian groups, and $\pi(k^{-1}x)$ is the coefficient of $k$ in $x$.

::: lemma lem:tcoh-diagonal (The diagonal action gives an induced module) {lean="none: Mathlib has no statement that this tensor product of representations is induced"}
Let $M$ be a $G$-module, and let $M_0$ be the abelian group $M$ with no action. The map $\varphi(h \otimes m) = h \otimes h^{-1}m$ for $h \in G$ is an isomorphism of $G$-modules from $\mathbb{Z}[G] \otimes M$, with the diagonal action, to the induced module $\mathbb{Z}[G] \otimes M_0$.
:::

::: proof
The elements $h \otimes m$ with $h \in G$ generate $\mathbb{Z}[G] \otimes M$, and $\varphi$ is additive in $m$, so $\varphi$ is a well defined homomorphism of abelian groups. The map $h \otimes m \mapsto h \otimes hm$ is its inverse. For $g \in G$ we get $\varphi(g(h \otimes m)) = \varphi(gh \otimes gm) = gh \otimes (gh)^{-1}gm = gh \otimes h^{-1}m = g\,\varphi(h \otimes m)$.
:::

An induced module for $G$ is also induced for each subgroup $H$. Choose a set $T$ of representatives of the right cosets, so $G = \bigsqcup_{t \in T} Ht$. Then $\mathbb{Z}[G] = \bigoplus_{t \in T} \mathbb{Z}[H]t$ as left $\mathbb{Z}[H]$-modules. So
$$ \mathbb{Z}[G] \otimes A = \bigoplus_{t \in T} \mathbb{Z}[H]t \otimes A \cong \mathbb{Z}[H] \otimes A^{T} $$ {#eq:tcoh-induced-restrict}
as $H$-modules, where $A^T$ is the direct sum of copies of $A$ indexed by $T$. The same decomposition shows that a free $G$-module of finite rank is free over $H$ of finite rank. So a complete resolution $X$ of $G$ is also a complete resolution of $H$, with the same $\varepsilon$ and $\eta$. From now on we use it to compute $\widehat{H}^q(H, M)$, which is allowed by @prop:tcoh-independent.

::: proposition prop:tcoh-induced-trivial (Induced modules have no Tate cohomology) {lean="none: Mathlib has no Tate cohomology of induced modules; groupCohomology.coindIso is Shapiro's lemma for ordinary cohomology"}
Let $M$ be an induced $G$-module. Then $\widehat{H}^q(H, M) = 0$ for all $q \in \mathbb{Z}$ and all subgroups $H$ of $G$.
:::

::: proof
By @eq:tcoh-induced-restrict it suffices to take $H = G$ and $M = \mathbb{Z}[G] \otimes A$. Let $X$ be a complete resolution of $G$.

*Step 1.* For a $G$-module $F$, the map $f \mapsto \pi f$ is an isomorphism $\operatorname{Hom}_G(F, M) \cong \operatorname{Hom}_{\mathbb{Z}}(F, A)$. Its inverse sends $u$ to
$$ f_u(x) = \sum_{g \in G} g \otimes u(g^{-1}x) . $$
The map $f_u$ is $G$-linear: $f_u(kx) = \sum_g g \otimes u(g^{-1}kx)$, and with $g = kg'$ this is $k f_u(x)$. We have $\pi f_u = u$, since only $g = 1$ gives a term at $1$. Conversely, the coefficient of $g$ in $f(x)$ is $\pi(g^{-1}f(x)) = \pi f(g^{-1}x)$, so $f = f_{\pi f}$. The isomorphism is natural in $F$, so it gives an isomorphism of complexes $\operatorname{Hom}_G(X, M) \cong \operatorname{Hom}_{\mathbb{Z}}(X, A)$.

*Step 2.* The complex $X$ is contractible over $\mathbb{Z}$. Let $B_q = \operatorname{im} \partial_{q+1} \subseteq X_q$. By exactness $B_q = \ker \partial_q$. The group $B_{q-1}$ is a subgroup of the finitely generated free abelian group $X_{q-1}$, so it is free, and the surjection $\partial_q\colon X_q \to B_{q-1}$ has a section. So $X_q = B_q \oplus C_q$, where $\partial_q$ maps $C_q$ isomorphically onto $B_{q-1}$. Define $s_{q-1}\colon X_{q-1} \to X_q$ as the inverse of $\partial_q|_{C_q}$ on $B_{q-1}$ and as $0$ on $C_{q-1}$. For $b \in B_q$ we get $\partial s(b) + s\partial(b) = b + 0$, and for $c \in C_q$ we get $\partial s(c) + s\partial(c) = 0 + c$. So $\partial s + s\partial$ is the identity.

*Step 3.* The additive functor $\operatorname{Hom}_{\mathbb{Z}}(-, A)$ keeps this homotopy (@prop:chcx-additive-homotopy). So the identity of the complex $\operatorname{Hom}_{\mathbb{Z}}(X, A)$ is homotopic to $0$, and all its cohomology groups are $0$. By Step 1 the same holds for $\operatorname{Hom}_G(X, M)$.
:::

Part 1 of @prop:tcoh-agree gives back the old fact that induced modules have $H^q = 0$ for $q \geq 1$. Part 2 gives back the old fact that $H_q = 0$ for $q \geq 1$ (@thm:grco-shapiro with $H = 1$). The new facts are $\widehat{H}^0 = 0$ and $\widehat{H}^{-1} = 0$.

## Dimension shifting

The augmentation gives the exact sequence $0 \to I_G \to \mathbb{Z}[G] \xrightarrow{\varepsilon} \mathbb{Z} \to 0$. The map $\mathbb{Z} \to \mathbb{Z}[G]$, $1 \mapsto N_G$, is injective and $G$-linear, since $gN_G = N_G$. Its cokernel is
$$ J_G = \mathbb{Z}[G]/\mathbb{Z}N_G . $$ {#eq:tcoh-jg}
The elements $g \neq 1$ and $N_G$ form a basis of the abelian group $\mathbb{Z}[G]$. So $J_G$ is free as an abelian group on the images of the $g \neq 1$. Both sequences split over $\mathbb{Z}$, because $\mathbb{Z}$ and $J_G$ are free.

::: proposition prop:tcoh-shift (Dimension shifting) {lean="none: Mathlib has the long exact sequence TateCohomology.δ, but no dimension shifting for Tate groups"}
Let $M$ be a $G$-module, and let $H$ be a subgroup of $G$. For every $q \in \mathbb{Z}$ the connecting maps of the long exact sequence are isomorphisms
$$ \widehat{H}^q(H, M) \xrightarrow{\ \cong\ } \widehat{H}^{q+1}(H, I_G \otimes M) , \qquad \widehat{H}^q(H, J_G \otimes M) \xrightarrow{\ \cong\ } \widehat{H}^{q+1}(H, M) . $$ {#eq:tcoh-shift}
They are natural in $M$.
:::

::: proof
The sequences $0 \to I_G \to \mathbb{Z}[G] \to \mathbb{Z} \to 0$ and $0 \to \mathbb{Z} \to \mathbb{Z}[G] \to J_G \to 0$ split over $\mathbb{Z}$, so they stay exact after $\otimes M$. With $\mathbb{Z} \otimes M = M$ this gives the exact sequences of $G$-modules
$$ 0 \to I_G \otimes M \to \mathbb{Z}[G] \otimes M \to M \to 0 , \qquad 0 \to M \to \mathbb{Z}[G] \otimes M \to J_G \otimes M \to 0 . $$
These two sequences are in @fig:tcoh-shift. By @lem:tcoh-diagonal the middle term is induced, so all its Tate groups over $H$ are $0$ by @prop:tcoh-induced-trivial. In the long exact sequence @thm:tcoh-long-exact of $H$, each connecting map lies between two zero groups, so it is an isomorphism. A homomorphism $M \to M'$ gives morphisms of these sequences, so the naturality part of @thm:tcoh-long-exact gives the naturality.
:::

::: figure fig:tcoh-shift {fig=t6-tcoh-shift width=0.95}
The two sequences of dimension shifting. In both rows the middle term becomes induced after $\otimes M$, so it has no Tate groups. The first row moves a degree up, and the second row moves a degree down.
:::

If we apply @eq:tcoh-shift $k$ times, we get
$$ \widehat{H}^q(H, M) \cong \widehat{H}^{q+k}(H, I_G^{\otimes k} \otimes M) \cong \widehat{H}^{q-k}(H, J_G^{\otimes k} \otimes M) \qquad (k \geq 0) . $$ {#eq:tcoh-shift-k}
So every Tate group is a Tate group of degree $0$ of another module, with $J_G^{\otimes q} \otimes M$ for $q \geq 0$ and $I_G^{\otimes (-q)} \otimes M$ for $q < 0$. A statement that holds in degree $0$ for all modules, and is kept by isomorphisms, holds in all degrees.

::: corollary cor:tcoh-killed (The order kills the Tate groups) {lean="none: Mathlib has no Tate cohomology in negative degrees with this statement"}
Let $M$ be a $G$-module and $H$ a subgroup of $G$. Then $\lvert H \rvert \, x = 0$ for each $x \in \widehat{H}^q(H, M)$ and each $q \in \mathbb{Z}$.
:::

::: proof
For $q = 0$ and a module $M'$: if $m \in M'^H$, then $hm = m$ for all $h \in H$, so $\lvert H \rvert\, m = N_H m \in N_H M'$. So $\lvert H \rvert$ kills $M'^H/N_HM'$. For other $q$ use @eq:tcoh-shift-k with the module $M' = J_G^{\otimes q} \otimes M$ or $M' = I_G^{\otimes (-q)} \otimes M$.
:::

## The normal basis theorem

Let $L/K$ be a finite Galois extension with group $G$ and degree $n$. A **normal basis** of $L/K$ is a basis of the form $(\sigma\theta)_{\sigma \in G}$ for one $\theta \in L$. If such a $\theta$ exists, then $\sum_\sigma a_\sigma \sigma \mapsto \sum_\sigma a_\sigma \sigma(\theta)$ is an isomorphism $K[G] \cong L$ of $K[G]$-modules. The proof for an infinite field $K$ needs a lemma on polynomials.

::: lemma lem:tcoh-nonzero-value (A nonzero polynomial has a nonzero value) {lean="none: this is close to MvPolynomial.funext_set with infinite subsets, with the points taken in a subfield"}
Let $K \subseteq L$ be fields, with $K$ infinite, and let $F \in L[T_1, \dots, T_n]$ be a polynomial that is not $0$. Then there is $a \in K^n$ with $F(a) \neq 0$.
:::

::: proof
We use induction on $n$. For $n = 1$, the polynomial $F$ has at most $\deg F$ roots in $L$, and $K$ is infinite, so some $a \in K$ is not a root. For $n > 1$, write $F = \sum_i F_i T_n^i$ with $F_i \in L[T_1, \dots, T_{n-1}]$. Some $F_i$ is not $0$. By induction there is $a' \in K^{n-1}$ with $F_i(a') \neq 0$. Then $F(a', T_n)$ is a nonzero polynomial in one variable, and the case $n = 1$ gives $a_n \in K$ with $F(a', a_n) \neq 0$.
:::

::: theorem thm:tcoh-normal-basis (The normal basis theorem) {lean="none: Mathlib has no normal basis theorem"}
Let $L/K$ be a finite Galois extension with group $G$. Then $L/K$ has a normal basis. So $L \cong K[G]$ as $K[G]$-modules.
:::

::: proof
The plan in four lines:

1. We want $\theta \in L$ such that the $n$ elements $\sigma\theta$ are linearly independent over $K$.
2. For $K$ finite, $G$ is cyclic, and by Dedekind's theorem the minimal polynomial of a generator, as a $K$-linear map of $L$, is $x^n - 1$.
3. So it equals the characteristic polynomial, $L$ is a cyclic $K[x]$-module, and a generator is $\theta$.
4. For $K$ infinite, the determinant $\det(\sigma_i^{-1}\sigma_j\theta)$ is a polynomial in the coordinates of $\theta$ that is not $0$, so @lem:tcoh-nonzero-value gives $\theta$.

*$K$ finite.* Let $K = \mathbb{F}_q$. Then $L = \mathbb{F}_{q^n}$, and $G$ is cyclic of order $n$, generated by $\varphi(x) = x^q$ (@thm:ffld-galois-cyclic). The maps $1, \varphi, \dots, \varphi^{n-1}$ are distinct characters $L^\times \to L^\times$. By Dedekind's theorem (@thm:ftgt-dedekind) no relation $\sum_{i < n} c_i \varphi^i = 0$ with $c_i \in K$ holds, except with all $c_i = 0$. So no nonzero polynomial of degree less than $n$ in $K[x]$ kills the $K$-linear map $\varphi$. Since $\varphi^n = 1$, its minimal polynomial is $x^n - 1$. The characteristic polynomial of $\varphi$ is monic of degree $n$, and the minimal polynomial divides it, so they are equal. Take a $K$-basis of $L$ and let $A$ be the matrix of $\varphi$. By @cor:canf-char-min the $K[x]$-module $L$, with $x$ acting as $\varphi$, is cyclic. So there is $\theta \in L$ with $L = K[x]\theta$. Since $\varphi^n = 1$, the elements $\theta, \varphi\theta, \dots, \varphi^{n-1}\theta$ span $L$. They are $n$ elements of a space of dimension $n$, so they form a basis.

*$K$ infinite.* Let $e_1, \dots, e_n$ be a basis of $L$ over $K$, and let $G = \{\sigma_1, \dots, \sigma_n\}$. First, if $\theta \in L$ and $\det(\sigma_i^{-1}\sigma_j\theta)_{i,j} \neq 0$, then the $\sigma_j\theta$ are independent. Indeed, if $\sum_j c_j\sigma_j\theta = 0$ with $c_j \in K$, we apply $\sigma_i^{-1}$ and get $\sum_j c_j \sigma_i^{-1}\sigma_j\theta = 0$ for each $i$. So the vector $c$ lies in the kernel of the matrix, and $c = 0$.

Let $T_1, \dots, T_n$ be variables, and put
$$ F(T) = \det\Bigl( \sum_{k=1}^{n} T_k\, \sigma_i^{-1}\sigma_j(e_k) \Bigr)_{i,j} \in L[T_1, \dots, T_n] . $$
For $\theta = \sum_k a_k e_k$ with $a \in K^n$ we get $F(a) = \det(\sigma_i^{-1}\sigma_j\theta)$, since each $\sigma$ is $K$-linear. By @lem:tcoh-nonzero-value it suffices to show $F \neq 0$.

For $g \in G$ put $Y_g = \sum_k T_k\, g(e_k)$. The matrix $(g(e_k))_{g,k}$ is invertible over $L$. Indeed, if $\sum_g c_g\, g(e_k) = 0$ for all $k$ with $c_g \in L$, then $\sum_g c_g\, g = 0$ on $L$, so $c = 0$ by Dedekind's theorem. So $T \mapsto Y$ is an invertible linear change of variables over $L$, and it maps nonzero polynomials to nonzero polynomials. In the new variables $F$ becomes $D(Y) = \det(Y_{\sigma_i^{-1}\sigma_j})_{i,j}$. At the point with $Y_1 = 1$ and $Y_g = 0$ for $g \neq 1$, the matrix is the identity, because $\sigma_i^{-1}\sigma_j = 1$ exactly when $i = j$. So $D \neq 0$, and $F \neq 0$.
:::

::: example ex:tcoh-normal-basis-zeta (A normal basis of the fifth cyclotomic field)
Let $\zeta = e^{2\pi i/5}$ and $L = \mathbb{Q}(\zeta)$, with the basis $1, \zeta, \zeta^2, \zeta^3$ over $\mathbb{Q}$ and $\zeta^4 = -1 - \zeta - \zeta^2 - \zeta^3$. The group $G$ has the four elements $\zeta \mapsto \zeta^a$ for $a = 1, 2, 3, 4$. For $\theta = \zeta$ the conjugates $\zeta, \zeta^2, \zeta^3, \zeta^4$ have the coordinate columns
$$ \begin{pmatrix} 0 & 0 & 0 & -1 \\ 1 & 0 & 0 & -1 \\ 0 & 1 & 0 & -1 \\ 0 & 0 & 1 & -1 \end{pmatrix} . $$
This is the companion matrix of $x^4 + x^3 + x^2 + x + 1$, and its determinant is $(-1)^4 \cdot 1 = 1$. So $\zeta$ gives a normal basis, and even a basis of $\mathbb{Z}[\zeta]$ over $\mathbb{Z}$. The element $\theta = 1$ fails, since all its conjugates are $1$. The program of Section 9 gives the determinant $-3$ for $\theta = 1 + \zeta$: a normal basis over $\mathbb{Q}$, but not a basis of $\mathbb{Z}[\zeta]$.
:::

::: example ex:tcoh-normal-basis-f8 (A normal basis of the field with eight elements)
Let $L = \mathbb{F}_8 = \mathbb{F}_2[a]$ with $a^3 = a + 1$, and $\varphi(x) = x^2$. Then $\varphi(a) = a^2$ and $\varphi^2(a) = a^4 = a^2 + a$. For $\theta = a$ the sum $a + a^2 + (a^2 + a)$ is $0$, so $\theta = a$ fails. For $\theta = a + 1$ the conjugates are $a + 1$, $a^2 + 1$ and $a^2 + a + 1$. In the basis $1, a, a^2$ their coordinates are $(1, 1, 0)$, $(1, 0, 1)$ and $(1, 1, 1)$, and the determinant is $-1 = 1$ in $\mathbb{F}_2$. So $a + 1$ gives a normal basis. The program of Section 9 finds that these three elements are the only normal ones in $\mathbb{F}_8$.
:::

::: corollary cor:tcoh-additive (The additive group of a Galois extension) {lean="none: Mathlib has no normal basis theorem and no Tate cohomology of induced modules"}
Let $L/K$ be a finite Galois extension with group $G$. Then $\widehat{H}^q(H, L) = 0$ for all $q \in \mathbb{Z}$ and all subgroups $H$ of $G$.
:::

::: proof
By @thm:tcoh-normal-basis, $L \cong K[G] = \mathbb{Z}[G] \otimes K$ as $G$-modules, with $G$ acting on $\mathbb{Z}[G]$ only. So $L$ is induced, and @prop:tcoh-induced-trivial applies.
:::

For $q \geq 1$ and $H = G$ this is @thm:grco-additive. In degree $0$ it says that the trace $L \to K$ is onto. In degree $-1$ it says that each element of trace $0$ lies in $I_GL$. For $G$ cyclic with generator $\sigma$, this means that it has the form $\sigma(y) - y$.

::: check chk:tcoh-induced
1. Let $G$ have order $2$. Show that $I_G \cong \mathbb{Z}^-$, and use @prop:tcoh-shift to find $\widehat{H}^1(G, \mathbb{Z}^-)$ and $\widehat{H}^{-1}(G, \mathbb{Z}^-)$.
2. Let $(\sigma\theta)_{\sigma \in G}$ be a normal basis of $L/K$. Show that the trace of $\theta$ is not $0$.
3. Let $\mathbb{F}_4 = \mathbb{F}_2[\omega]$ with $\omega^2 = \omega + 1$. Find all $\theta \in \mathbb{F}_4$ that give a normal basis over $\mathbb{F}_2$.
:::
