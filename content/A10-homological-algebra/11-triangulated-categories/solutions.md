---
title: Solutions
---

## Check yourself

::: answer chk:tria-opening
1. Yes. There is a linear $r$ with $rf = 1$, and this equation holds in $\mathsf{K}(\mathsf{Vect}_k)$ too. If $fe = 0$ there, then $e = rfe = 0$.
2. Let $p\colon \mathbb{Z} \to \mathbb{Z}/2$, and let $\iota\colon \mathbb{Z}/2 \to \operatorname{cone}(p)$. Then $\iota p = 0$ in $\mathsf{K}(\mathsf{Ab})$. A homotopy from $0$ to $\iota$ is an $s\colon \mathbb{Z}/2 \to \mathbb{Z}$ with $ps = 1$. But $s = 0$, so $\iota \neq 0$.
3. For the even integers. The condition is $n = 2s$.
:::

::: answer chk:tria-axioms
1. $X \xrightarrow{-1} X \to 0 \to X[1]$, since $-u[1] = 1$.
2. $Q = 0$ by @prop:tria-five. So $f$ is an isomorphism, and $g = 0$.
3. $\operatorname{Hom}(W, Y[n]) \cong \operatorname{Hom}(W, Z[n])$ for all $n$, by the composition with $v[n]$.
:::

::: answer chk:tria-homotopy-category
1. $c(x, y) = (ax, by)$. Any other $s$ satisfies $ds + sd = 0$, so it is a morphism $A[1] \to B'$ of complexes. It changes $c$ by $\iota' s \pi$.
2. Here $f(x, y) = (x, vy)$, $g(x, z) = (x, z)$ and $h(y, z) = (0, y)$. So $R = Q$ and $g = 1$. As $P = \operatorname{cone}(1)$ is contractible, $f = 0$ and $h = 0$ in $\mathsf{K}(\mathcal{A})$.
3. For $u = m$ and $v = n$ the condition is $1 = ns^0 - ms^{-1}$. It has a solution exactly when $m$ and $n$ have no common divisor except $\pm 1$.
:::

::: answer chk:tria-homological
1. $F$ sends the triangle to a distinguished triangle. If two of its objects are $0$, then so is the third, by TR2 and part 3 of @prop:tria-five.
2. Yes, because $\operatorname{Hom}(\mathbb{Z}^r, X) = H^0(X)^r$. The group $\mathbb{Z}^{(\mathbb{N})}$ is not a compact object: its identity is a morphism to a direct sum of copies of $\mathbb{Z}$, and it is not in the direct sum of the groups $\operatorname{Hom}(\mathbb{Z}^{(\mathbb{N})}, \mathbb{Z})$.
3. The class is $1 - 1 = 0$. But $P_6 \not\cong 0$, since $H^0(P_6) = \mathbb{Z}/6$.
:::

::: answer chk:tria-fractions
1. The category with one object and the endomorphism ring $\mathbb{Q}$.
2. $Q(0)$ is an isomorphism and it is $0$ (in an additive category). So $Q(X) = 0$.
3. They stand for $3/2$ and $5/6$. A completion is $x = 2$, $f' = 1$, since $3 \cdot 2 = 6 \cdot 1$. The composite is the roof $(4, 5)$, which is $5/4$.
:::

::: answer chk:tria-verdier
1. For $\mathcal{N} = 0$ the class $S_{\mathcal{N}}$ has the isomorphisms only, so $\mathcal{T}/\mathcal{N} = \mathcal{T}$. For $\mathcal{N} = \mathcal{T}$ all objects of the quotient are $0$.
2. The projection $X \oplus N \to X$ has the third object $N[1]$, so it is in $S_{\mathcal{N}}$.
3. The endomorphism ring of $\mathbb{Z}$ becomes $\mathbb{Q}$, so $\mathbb{Z}$ is not $0$. The object $P_6$ is in $\mathcal{N}$ and becomes $0$.
:::

::: answer chk:tria-limits
1. The first one is $X$. In the second one $1 - j$ is the identity, so the telescope is $0$.
2. The step $\operatorname{Hom}(C, \bigoplus X_n) = \bigoplus \operatorname{Hom}(C, X_n)$.
3. The limit is that of $\operatorname{Hom}(\mathbb{Z}, \mathbb{Z}[1]) = 0$. So $\operatorname{Hom}(T, \mathbb{Z}[1])$ is $R^1\lim$ of $\cdots \xrightarrow{2} \mathbb{Z} \xrightarrow{2} \mathbb{Z}$, which is $\mathbb{Z}_2/\mathbb{Z}$, with the $2$-adic integers $\mathbb{Z}_2$.
:::

## Exercises

::: solution exr:tria-rotate
The third step gives $(-u[1], -v[1], -w[1])$, the fourth $(-v[1], -w[1], u[2])$, and the fifth
$$ Z[1] \xrightarrow{\ -w[1]\ } X[2] \xrightarrow{\ u[2]\ } Y[2] \xrightarrow{\ v[2]\ } Z[2] . $$
:::

::: solution exr:tria-iso
The triple $(1_X, u, 0)$ is an isomorphism from the triangle $X \xrightarrow{1} X \to 0 \to X[1]$ to this triangle. So TR1 applies.
:::

::: solution exr:tria-k0-shift
We know $[X[1]] = -[X]$. With $X[-1]$ in place of $X$ this is $[X[-1]] = -[X]$, and induction gives the formula. The triangle $X \to X \oplus Y \to Y \xrightarrow{0} X[1]$ is the sum of $X \xrightarrow{1} X \to 0 \to X[1]$ and $0 \to Y \xrightarrow{1} Y \to 0$, so it is distinguished by @exr:tria-sum. This gives the second formula. An element of the group is a finite sum of terms $\pm[X_i]$. It is the class of the direct sum of the objects $X_i$ and $X_i[1]$, for the signs $+$ and $-$.
:::

::: solution exr:tria-sum
Let $(u, v, w)$ and $(u', v', w')$ be distinguished, and take a distinguished triangle $X \oplus X' \xrightarrow{u \oplus u'} Y \oplus Y' \to C \to (X \oplus X')[1]$. TR3 with the projections gives $C \to Z$ and $C \to Z'$. Together they are a morphism $c\colon C \to Z \oplus Z'$, and $(1, 1, c)$ is a morphism to the sum of the two triangles. The functor $\operatorname{Hom}(W, -)$ makes exact sequences from both rows. By the five lemma $\operatorname{Hom}(W, c)$ is bijective for each $W$, so $c$ is an isomorphism, and TR1 applies.

The morphism $0\colon X' \to X$ is the sum of $X' \to 0$ and $0 \to X$. Their third objects are $X'[1]$ and $X$. So the answer is $X \oplus X'[1]$.
:::

::: solution exr:tria-composites
The square with $1_X$, $u$ on the first two objects goes from $X \xrightarrow{1} X \to 0 \to X[1]$ to $(u, v, w)$, and it commutes. By TR3 there is a $c\colon 0 \to Z$ with $vu = c \circ 0 = 0$. For $(v, w, -u[1])$ this says $wv = 0$, and for the next rotation it says $-u[1]w = 0$.
:::

::: solution exr:tria-mono-splits
Let $u$ be mono. By @prop:tria-composites, shifted by $-1$, we have $u \circ w[-1] = 0$. So $w[-1] = 0$ and $w = 0$.

Let $w = 0$. In @eq:tria-hom-into with $W = X$ the element $1_X$ goes to $\pm w[-1] = 0$. So it comes from an $r\colon Y \to X$, and $ru = 1$. In @eq:tria-hom-out with $W = Z$ the element $1_Z$ goes to $w = 0$. So it comes from an $s\colon Z \to Y$, and $vs = 1$.

If $ru = 1$, then $u$ is mono. If $vs = 1$, then $w = wvs = 0$.
:::

::: solution exr:tria-two-of-three
Part 1 of @prop:tria-five treats $a$ and $b$. The triple $(b, c, a[1])$ is a morphism of the rotated triangles. So if $b$ and $c$ are isomorphisms, then so is $a[1]$, and also $a$. One more rotation treats $c$ and $a$.

For the second question the answer is no. Let $V$ be the sum of countably many copies of $k[n]$ for each $n$, in $\mathsf{K}(\mathsf{Vect}_k)$. Then $V \cong V \oplus V \cong V \oplus V[1]$. The third object of $0\colon V \to V$ is $V \oplus V[1] \cong V$. The third object of the first inclusion $V \to V \oplus V \cong V$ is $V$ too. So all objects of the two triangles are isomorphic to $V$, but the first morphism is $0$ in only one of them.
:::

::: solution exr:tria-split
By @prop:tria-mono-splits there is an $r$ with $ru = 1$. The triple $(1_X, (r, v), 1_Z)$ is a morphism to the split triangle: $(r, v)u = (1, 0)$, the projection of $(r, v)$ to $Z$ is $v$, and both third morphisms are $0$. The split triangle is distinguished (@exr:tria-k0-shift). By @exr:tria-two-of-three the middle morphism is an isomorphism.
:::

::: solution exr:tria-graded
Over a field each complex $C$ is the sum of $H(C)$, with the differential $0$, and a contractible complex. Homotopic morphisms of complexes with the differential $0$ are equal. So $H$ is an equivalence from $\mathsf{K}(\mathsf{Vect}_k)$ to $\mathcal{T}$, and it respects the shifts.

It sends distinguished triangles to exact triangles, by @prop:lexh-cone-sequence. Conversely, let $(u, v, w)$ be exact. Then $Z$ is an extension of $(\ker u)[1]$ by $\operatorname{coker} u$. We choose a splitting, and the triangle is isomorphic to $X \to Y \to \operatorname{coker} u \oplus (\ker u)[1] \to X[1]$ with the projection onto $\operatorname{coker} u$ and the inclusion of $\ker u$. So two exact triangles with the same $u$ are isomorphic, and one of them comes from $\operatorname{cone}(u)$. So the exact triangles are the images of the distinguished ones, and the axioms move from $\mathsf{K}(\mathsf{Vect}_k)$ to $\mathcal{T}$.
:::

::: solution exr:tria-kernel
By @eq:tria-homological, if $H$ is $0$ on all shifts of $X$ and $Y$, it is $0$ on all shifts of $Z$. The class is closed under shifts and isomorphisms, and $H(X \oplus Y) = H(X) \oplus H(Y)$ shows that it is thick. By the same sequence a morphism $s$ is in $S_{\mathcal{N}}$ exactly when $H(s[n])$ is an isomorphism for all $n$.
:::

::: solution exr:tria-semisimple
Let $0 \to A \xrightarrow{i} B \to C \to 0$ be exact in $\mathcal{T}$. Then $i$ is mono. By @prop:tria-mono-splits there is an $r$ with $ri = 1$, so the sequence splits.

Let $f$ be a morphism in $\mathcal{T}$. It is $f = ip$ with $p$ epi and $i$ mono. By the first part there are $r$ and $s$ with $ri = 1$ and $ps = 1$. So $f(sr)f = i(ps)(ri)p = f$. In $\mathsf{K}(\mathsf{Ab})$ take $f = 2\colon \mathbb{Z} \to \mathbb{Z}$. All endomorphisms $h$ of $\mathbb{Z}$ are integers, and $2h2 = 2$ has no solution. So $\mathsf{K}(\mathsf{Ab})$ is not abelian.
:::

::: solution exr:tria-cone-not-functor
We write $C(a, b)$ for the chosen morphism of the square with $a$ and $b$. Let $(u, v, w)$ be the chosen triangle of $u$, with $C = C(u)$. The chosen triangle of $0 \to C$ has an isomorphism $v_0\colon C \to C(0 \to C)$. The chosen triangle of $C[-1] \to 0$ has an isomorphism $w_0\colon C(C[-1] \to 0) \to C$. Put
$$ e = v_0^{-1}C(0, v), \qquad c = C(w[-1], 0)\,w_0^{-1} . $$
The squares commute, since $vu = 0$ and $u \circ w[-1] = 0$. The equations in TR3 say $ev = v$ and $wc = w$. The composite $C(0, v)C(w[-1], 0)$ belongs to the square of zero morphisms from $C[-1] \to 0$ to $0 \to C$. This square goes through $0 \to 0$, whose third object is $0$. So $ec = 0$.

From $w(c - 1) = 0$ we get $c = 1 + vk$ for some $k\colon C \to Y$. From $(e - 1)v = 0$ we get $e = 1 + lw$ for some $l\colon X[1] \to C$. So
$$ 0 = ec = c + lwc = 1 + vk + lw . $$
We compose with $w$ on the left and use $wv = 0$. So $w = -wlw$.

Let $g\colon A \to B$ be any morphism. By TR1 and TR2 it is the third morphism of a distinguished triangle $(u, v', g)$ with $B = X[1]$. By @prop:tria-five there is an isomorphism $a\colon A \to C(u)$ with $g = wa$. For $h = -a^{-1}l$ we get $ghg = -wlwa = wa = g$.
:::

::: solution exr:tria-nine
Put $d = bu = u'a$. Choose distinguished triangles $(u, v, w)$, $(u', v', w')$, $(a, a_1, a_2)$, $(b, b_1, b_2)$ and $(d, d_1, d_2)$ with the third objects $Z$, $Z'$, $X''$, $Y''$ and $D$.

The octahedron of $d = bu$ gives $f_1\colon Z \to D$ and $g_1\colon D \to Y''$ with
$$ f_1v = d_1b, \qquad d_2f_1 = w, \qquad g_1d_1 = b_1, \qquad b_2g_1 = u[1]d_2 , $$
and $(f_1, g_1, v[1]b_2)$ is distinguished. The octahedron of $d = u'a$ gives $f_2\colon X'' \to D$ and $g_2\colon D \to Z'$ with
$$ f_2a_1 = d_1u', \qquad d_2f_2 = a_2, \qquad g_2d_1 = v', \qquad w'g_2 = a[1]d_2 , $$
and $(f_2, g_2, a_1[1]w')$ is distinguished. Put $u'' = g_1f_2\colon X'' \to Y''$ and $c = g_2f_1\colon Z \to Z'$, and let $(u'', v'', w'')$ be distinguished with the third object $Z''$. By TR2 $(g_1, v[1]b_2, -f_1[1])$ is distinguished. The octahedron of $u'' = g_1f_2$ gives $f_3\colon Z' \to Z''$ and $g_3\colon Z'' \to Z[1]$ with
$$ f_3g_2 = v''g_1, \qquad w''f_3 = a_1[1]w', \qquad g_3v'' = v[1]b_2, \qquad -f_1[1]g_3 = f_2[1]w'' , $$
and $(f_3, g_3, -g_2[1]f_1[1]) = (f_3, g_3, -c[1])$ is distinguished. So $(c, f_3, g_3)$ is distinguished by TR2. This is the third column, and $(u'', v'', w'')$ is the third row.

The squares commute:
$$ \begin{aligned} cv &= g_2d_1b = v'b, & w'c &= a[1]d_2f_1 = a[1]w, & b_1u' &= g_1f_2a_1 = u''a_1, \\ v''b_1 &= f_3g_2d_1 = f_3v', & w''f_3 &= a_1[1]w', & b_2u'' &= u[1]d_2f_2 = u[1]a_2, \\ g_3v'' &= v[1]b_2 . \end{aligned} $$
For the last one, $w[1]g_3 = d_2[1]f_1[1]g_3 = -d_2[1]f_2[1]w'' = -a_2[1]w''$.
:::

::: solution exr:tria-idempotent
Let $X_1$ be the telescope of $X \xrightarrow{e} X \xrightarrow{e} \cdots$ and $X_2$ that of $X \xrightarrow{1-e} X \to \cdots$. The matrix
$$ \varphi = \begin{pmatrix} e & 1 - e \\ 1 - e & e \end{pmatrix} $$
satisfies $\varphi^2 = 1$ and $\varphi \begin{pmatrix} 1 & 0 \\ 0 & 0 \end{pmatrix} \varphi = \begin{pmatrix} e & 0 \\ 0 & 1 - e \end{pmatrix}$. So $\varphi$ in each degree is an isomorphism from the sequence of $X \oplus X$ with the maps $1 \oplus 0$ to the one with the maps $e \oplus (1 - e)$. A sum of telescopes is a telescope of the sum (@exr:tria-sum). So $X \cong X \oplus 0 \cong X_1 \oplus X_2$.

We look at the isomorphism. Let $q_n\colon X \to X_1$ come from the summand $n$, so $q_{n+1}e = q_n$. Then $q_ne = q_{n+1}e^2 = q_n$, and all $q_n$ are equal to one $q$ with $qe = q$. In the same way we get $q'\colon X \to X_2$ with $q'(1 - e) = q'$. The isomorphism is the composite of $x \mapsto \varphi(x, 0)$ and $(q, q')$, so it is $\theta = (qe, q'(1 - e)) = (q, q')$. The maps $e\colon X \to X$ on all summands are compatible with the sequence, so there is a $p\colon X_1 \to X$ with $pq = e$. In the same way there is a $p'$ with $p'q' = 1 - e$. So $(p, p')\theta = 1$ and $(p, p') = \theta^{-1}$. So $e = pq$ is the projection to $X_1$, seen through $\theta$.
:::

::: solution exr:tria-no-model
The next triangle is $(2, 2, -2)$, and $-2 = 2$ in $\mathbb{Z}/4$. So TR2 gives the same triangle again.

The cone of $2\colon X \to X$ in $\mathsf{K}(\mathcal{A})$ has the elements $(x, y)$ with $d(x, y) = (-dx, 2x + dy)$. Put $H(x, y) = (y, 0)$. Then
$$ (dH + Hd)(x, y) = (-dy, 2y) + (2x + dy, 0) = (2x, 2y) . $$
So $2 = 0$ on the cone.

Let $\Phi$ be an equivalence of triangulated categories from $\mathcal{T}$ to a triangulated subcategory of $\mathsf{K}(\mathcal{A})$. By the given triangle $\Phi(\mathbb{Z}/4)$ is a third object of $2$ on $\Phi(\mathbb{Z}/4)$. So it is isomorphic to the cone, and $2 = 0$ on it. But $2 \neq 0$ in $\operatorname{Hom}(\mathbb{Z}/4, \mathbb{Z}/4) = \mathbb{Z}/4$. This is a contradiction. The paper proves more: this category is not a triangulated subcategory of the homotopy category of a stable model category either.
:::

::: solution exr:tria-k-theory
Let $\pi = p$ or $\pi = x$. Then $\pi^2 = 0$ and $R/\pi R = \mathbb{F}_p$. The ring $R$ is a quotient of a principal ideal domain, so each finitely generated module is a sum of copies of $R$ and of $\mathbb{F}_p$. The free summands are $0$ in $\mathcal{T}_R$.

An $R$-linear map $\mathbb{F}_p \to \mathbb{F}_p$ is a number in $\mathbb{F}_p$. If a map goes from $\mathbb{F}_p$ through $R^n$ to $\mathbb{F}_p$, its first part lands in $\pi R^n$, because $\pi$ kills the source. Its second part kills $\pi R^n$. So the composite is $0$. So the morphisms $\mathbb{F}_p^a \to \mathbb{F}_p^b$ in $\mathcal{T}_R$ are the matrices over $\mathbb{F}_p$, and $\mathcal{T}_R$ is equivalent to the finite-dimensional vector spaces.

$\mathcal{T}_R$ knows only the residue field. It forgets the characteristic, which is $p^2$ for one ring and $p$ for the other, and the additive group of $R$.
:::

::: solution exr:tria-search
The function `TestSearch` in `examples/A10/tria/tria_test.go` takes $2000$ pairs. The ranks of the maps in cohomology satisfy the conditions for an exact sequence in each degree. The map $h$ is not $0$ in cohomology for $1126$ of the pairs. It is the map $H^i(Q) \to H^{i+1}(Y) \to H^{i+1}(P)$, so it is $0$ for example when $v$ is injective in cohomology.
:::

::: solution exr:tria-lean
```lean
import Mathlib

open CategoryTheory Limits Pretriangulated

variable {C : Type*} [Category C] [Preadditive C] [HasZeroObject C] [HasShift C ℤ]
  [∀ n : ℤ, (shiftFunctor C n).Additive] [Pretriangulated C]

theorem comp_first_two (T : Triangle C) (hT : T ∈ distinguishedTriangles) :
    T.mor₁ ≫ T.mor₂ = 0 := by
  have h := contractible_distinguished T.obj₁
  obtain ⟨c, hc, _⟩ := complete_distinguished_triangle_morphism _ _ h hT (𝟙 _) T.mor₁ rfl
  exact hc.symm.trans zero_comp
```
The proof is the one of @exr:tria-composites. Mathlib has the claim as `comp_distTriang_mor_zero₁₂`.
:::
