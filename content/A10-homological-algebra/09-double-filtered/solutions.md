---
title: Solutions
---

## Check yourself

::: answer chk:dbcx-opening
1. At $s$ we have $d_{II}d_Is = d_{II}t = g$ and $d_Id_{II}s = d_Ih = g$. At $y$ we have $d_{II}d_Iy = d_{II}w = 0$ and $d_Id_{II}y = d_Iu = 0$.
2. For example $x, u, y, w$ and $a, v$. Then $e$ and $b$ are left in both orders.
3. Columns first gives $e, x, a, w$ as before. Rows first gives $e, y, w, b$, and $d_{II}y = u$ has no class any more. So both counts are $4$. The total cohomology has the dimensions $1, 1, 2, 0, 0$, with the classes of $e$, $x + y$, $w$ and $a + b$.
:::

::: answer chk:dbcx-filtered
1. All pages from $E_1$ on, since $d$ is an isomorphism on each layer.
2. In the first pages. For $r = 0$ it gives $dF^{p+1}C \subseteq F^{p+1}C$, and for $r = 1$ it gives $F^{p+1}C \subseteq Z_1^p$.
3. The layers are $0, 1, 2$. So $d_0$ in each layer, $d_1$ from $0$ to $1$ and from $1$ to $2$, and $d_2$ from $0$ to $2$.
:::

::: answer chk:dbcx-double
1. At the grid place $(1, 3)$. The differential $d_2$ goes to the place $(5, 0)$, which is the grid place $(0, 5)$.
2. It is $0$, because $d_{II} = 3$ is an isomorphism over $\mathbb{Q}$.
3. $d_1$ in both rows, and $d_2$ from the row $1$ to the row $0$. The differential $d_r$ goes down by $r - 1$ rows.
:::

::: answer chk:dbcx-uses
1. $a_3$ is still epi. The place of $\operatorname{coker} a_3$ meets only the $d_2$ to $\ker a_5 = 0$. The kernel of $a_3$ can now be hit from $\operatorname{coker} a_1$.
2. That complex lies in a half plane $q \geq 0$, but the column $0$ has only one nonzero term, so it is not exact. The rows are exact, but there is no $p_0$. And the diagonal $p + q = 0$ is infinite.
3. The second sequence has only the places with $p = 0$ in the grid. So $H^n(\operatorname{Tot}(C))$ is the cohomology of the complex with the terms $\ker(d_I\colon C^{0,q} \to C^{1,q})$ and the differential $d_{II}$.
:::

::: answer chk:dbcx-change-rings
1. $S = R[t]$ is free over $R$, so only the row $0$ is left. It says $\operatorname{Tor}_n^R(A, B) \cong \operatorname{Tor}_n^{R[t]}(A[t], B)$ for each $R[t]$-module $B$.
2. In the internal degrees $m$ and $m + 1$. Now $\operatorname{Tor}_1^R(k, S)$ is $k$ in the internal degree $m$, and $\operatorname{Tor}_n^S \cong \operatorname{Tor}_{n-2}^S$ up to a shift by $m$.
3. It is $0 \to \operatorname{Ext}_S^1(A, \operatorname{Hom}_R(S, B)) \to \operatorname{Ext}_R^1(A, B) \to \operatorname{Hom}_S(A, \operatorname{Ext}_R^1(S, B)) \to \operatorname{Ext}_S^2(A, \operatorname{Hom}_R(S, B)) \to \operatorname{Ext}_R^2(A, B)$.
:::

::: answer chk:dbcx-kunneth
1. The page has only the row $0$, and the theorem says $H_n(C \otimes_R N) = \operatorname{Tor}_n^R(M, N)$. This is the definition.
2. $\mathbb{Z}/4$ is free over itself. So the page has only the places $(0, 0)$ and $(0, 1)$, with the groups $H_0(C)$ and $H_1(C)$.
3. All $E^2_{p,q}$ are $0$, and the sequence converges.
:::

::: answer chk:dbcx-fails
1. $\mathbb{Z}/2$ for $n \geq 0$, and $0$ for $n < 0$. The first sequence is as before, with the columns $p \geq 0$ only. All diagonals are finite now, so both total complexes agree. The rows are no longer exact at $p = 0$.
2. $d(2^p) = 2^{p+2}$. So $E_1 = E_2$, with $\mathbb{Z}/2$ for each $p \geq 0$ in both degrees. The map $d_2$ is an isomorphism from the layer $p$ in degree $0$ to the layer $p + 2$ in degree $1$. On $E_3 = E_\infty$ the layers $0$ and $1$ in degree $1$ are left. This is right: $H^0(C) = 0$ and $H^1(C) = \mathbb{Z}/4$.
3. The theorem asks for a $p_0$ with $C^{p,q} = 0$ for $p < p_0$, and there is none.
:::

## Exercises

::: solution exr:dbcx-subcomplex
$E_1^{0,q} = H^q(C/B)$ and $E_1^{1,q} = H^{q+1}(B)$. By @prop:dbcx-first-differential $d_1$ is the connecting map $\delta\colon H^q(C/B) \to H^{q+1}(B)$. The page $E_2 = E_\infty$ has $\ker \delta$ and $\operatorname{coker} \delta$. So there are exact sequences
$$ 0 \to \operatorname{coker}\big(H^{n-1}(C/B) \to H^n(B)\big) \to H^n(C) \to \ker\big(H^n(C/B) \to H^{n+1}(B)\big) \to 0 . $$
Joined together, they are the long exact sequence of $0 \to B \to C \to C/B \to 0$.
:::

::: solution exr:dbcx-square
The columns have the differential $0$, so ${}^{I}E_1 = C$. Then ${}^{I}E_2$ has $k$ at $(0, 1)$ and at $(1, 1)$. For the second sequence the cohomology of the rows is $k$ at the same grid places, and ${}^{II}E_1 = {}^{II}E_2$ has $k$ at its places $(1, 0)$ and $(1, 1)$. In both cases $H^1$ and $H^2$ have the dimension $1$.
:::

::: solution exr:dbcx-one-row
The second one from page $1$ on: ${}^{II}E_1^{0,n} = H_I^{n,0}(C)$ is the cohomology of the row, and there is no other place. The first one from page $2$ on: ${}^{I}E_1^{p,0} = C^{p,0}$ with $d_1 = d_I$, and ${}^{I}E_2^{p,0}$ is the cohomology of the row.
:::

::: solution exr:dbcx-brutal
The layer $p$ is $C^p$ in the degree $p$. So $E_1^{p,0} = C^p$ and $E_1^{p,q} = 0$ for $q \neq 0$. For $x \in C^p$ we have $d_1x = dx$. So $E_2^{p,0} = H^p(C)$, and this is the limit.
:::

::: solution exr:dbcx-snake
Put $A, B, C$ into the row $0$ and $A', B', C'$ into the row $1$, in the columns $1, 2, 3$, with $d_{II} = a, b, c$. The rows are exact except at $A$ and at $C'$. So the second sequence has nonzero places only in the total degrees $1$ and $4$, and $H^2 = H^3 = 0$.

The page ${}^{I}E_1$ has the kernels in the row $0$ and the cokernels in the row $1$. The only possible $d_2$ goes from $(1, 1)$ to $(3, 0)$. The places $(2, 0)$ and $(2, 1)$ of ${}^{I}E_2$ stay, in the total degrees $2$ and $3$. So they are $0$, and the sequences of kernels and of cokernels are exact in the middle. The places $(1, 1)$ and $(3, 0)$ have the total degrees $2$ and $3$ and must go away. So
$$ d_2\colon \ker(\operatorname{coker} a \to \operatorname{coker} b) \to \operatorname{coker}(\ker b \to \ker c) $$
is an isomorphism. Let $w \in A'$ with $f'w = by$. By @prop:dbcx-staircase with $p = 1$ we have $d_2[w] = -[gy]$. The connecting morphism sends $gy$ to $[w]$. So it is $-d_2^{-1}$, and the long sequence is exact at $\ker c$ and at $\operatorname{coker} a$.
:::

::: solution exr:dbcx-truncation
$\tau^{\leq n}C$ is $C^i$ for $i < n$, the cocycles for $i = n$, and $0$ for $i > n$. So $\tau^{\leq -p-1}C \subseteq \tau^{\leq -p}C$. The inclusion is an isomorphism on $H^i$ for $i < -p$, and only the larger one has a cohomology in the degree $-p$, which is $H^{-p}(C)$. So the layer $p$ has only the cohomology $H^{-p}(C)$ in the degree $-p$, and $E_1^{p,q} = H^{-p}(C)$ for $q = -2p$ and $0$ otherwise. The nonzero places have the total degree $-p$. The differential $d_r$ goes to the layer $p + r$ and to the total degree $-p + 1$. The place there is $0$, because $-p + 1 \neq -p - r$.
:::

::: solution exr:dbcx-first-differential
Let $x \in F^pC^n$ with $dx \in F^{p+1}C$. Its class in $F^pC/F^{p+1}C$ is a cocycle $\bar{x}$. For the connecting morphism of @eq:dbcx-two-layers lift $\bar{x}$ to the class of $x$ in $F^pC/F^{p+2}C$, and apply $d$. The result is the class of $dx$ in $F^{p+1}C/F^{p+2}C$. And $d_1[x] = [dx]$ by definition.
:::

::: solution exr:dbcx-resolution-each
(a) The columns of $C$ have cohomology only in the row $0$, and there it is $M^p$. So $\eta$ and $\varepsilon$ are isomorphisms on ${}^{I}E_1$. In part 1 both double complexes are $0$ for $q < 0$. So ${}^{I}F$ is bounded below by the proof of @thm:dbcx-double. In part 2 we have ${}^{I}F^p = 0$ for $p > p_0$. In both parts the filtration is exhaustive, because we take direct sums. So @prop:dbcx-comparison applies.

(b) In each column the complex $\cdots \to \mathbb{Z}/4 \xrightarrow{2} \mathbb{Z}/4 \to M^p \to 0$ is exact for $M^p = \mathbb{Z}/2$. The differential of $M$ that $d_I = 2$ induces is $0$, so $H^p(M) = \mathbb{Z}/2$ for all $p$. The rows of $C$ are exact, and ${}^{II}F^p = 0$ for $p > 0$. So the second sequence converges to $H(\operatorname{Tot}^{\oplus}(C))$ by @thm:dbcx-bounded-below, and this is $0$. So $\varepsilon$ is not a quasi-isomorphism.
:::

::: solution exr:dbcx-tor-z4
Let $R = \mathbb{Z}$, $x = 4$ and $S = \mathbb{Z}/4$. We have $\operatorname{Tor}_0^{\mathbb{Z}} = \operatorname{Tor}_1^{\mathbb{Z}} = \mathbb{Z}/2$, and the others are $0$. The end of the sequence is
$$ 0 \to \operatorname{Tor}_2^S \to \operatorname{Tor}_0^S \to \operatorname{Tor}_1^{\mathbb{Z}} \to \operatorname{Tor}_1^S \to 0 . $$
Here $\operatorname{Tor}_1^{\mathbb{Z}}$ and $\operatorname{Tor}_1^S$ have order $2$, so the map between them is an isomorphism, and the map before it is $0$. So $\operatorname{Tor}_2^S \cong \operatorname{Tor}_0^S = \mathbb{Z}/2$. For $n \geq 3$ the groups over $\mathbb{Z}$ on both sides are $0$, so $\operatorname{Tor}_n^S \cong \operatorname{Tor}_{n-2}^S$. All groups are $\mathbb{Z}/2$.
:::

::: solution exr:dbcx-page-one
Filter $F^pC$ by the $F^iC$ with $i \geq p$. Its layers are $F^iC/F^{i+1}C$ for $i \geq p$ and $0$ for $i < p$. So $f$ is an isomorphism on the first page of $F^pC$ and $F^pC'$. The filtrations are bounded, and @prop:dbcx-comparison applies.

Let $C$ be $k \xrightarrow{1} k$ in the degrees $0$ and $1$, with $F^1C$ the term of degree $1$, and let $C' = 0$. Then $d_1$ is an isomorphism, and $E_2 = 0$ for both. But $F^1C$ has the cohomology $k$ in the degree $1$.
:::

::: solution exr:dbcx-couple-agrees
Here $D$ consists of the $H(F^pC)$, and $E$ of the $H(F^pC/F^{p+1}C)$. The map $k$ sends the class of $c \in F^pC$ with $dc \in F^{p+1}C$ to $[dc] \in H(F^{p+1}C)$. We compute the two parts of @eq:spsq-explicit in $E_1^p = Z_1^p/(F^{p+1}C + dF^pC)$.

*The numerator.* $k[c]$ comes from $H(F^{p+r}C)$ exactly when $dc = y + db$ with $y \in F^{p+r}C$ and $b \in F^{p+1}C$. Then $c - b \in Z_r^p$ has the same class as $c$. So the numerator is the image of $Z_r^p$.

*The denominator.* A class $[z]$ with $z \in F^pC$ goes to $0$ in $H(F^{p-r+1}C)$ exactly when $z = db$ with $b \in F^{p-r+1}C$. These are the $b \in Z_{r-1}^{p-r+1}$. So the denominator is the image of $dZ_{r-1}^{p-r+1}$.

*The quotient.* It is $Z_r^p$ modulo $\big(Z_r^p \cap (F^{p+1}C + dF^pC)\big) + dZ_{r-1}^{p-r+1}$. Since $dF^pC \subseteq Z_r^p$, the intersection is $Z_{r-1}^{p+1} + dF^pC$. And $F^pC \subseteq Z_{r-1}^{p-r+1}$. So the quotient is @eq:dbcx-page.

*The differential.* For $c \in Z_r^p$ the class $k[c] = [dc]$ is the image of $[dc] \in H(F^{p+r}C)$ under $i^{r-1}$. The map $j$ takes the latter to the class of $dc$. So $d_r[c] = [dc]$ in both descriptions.
:::

::: solution exr:dbcx-ext-second
Let $P \to A$ be a projective resolution over $R$ and $B \to J$ an injective resolution over $S$. Put
$$ C^{p,q} = \operatorname{Hom}_R(P_q, J^p) = \operatorname{Hom}_S(S \otimes_R P_q, J^p) . $$
The functor $\operatorname{Hom}_S(-, J^p)$ is exact. So the column $p$ has the cohomology $\operatorname{Hom}_S(\operatorname{Tor}_q^R(S, A), J^p)$, and the first sequence has the page $E_2$ of the exercise. The functor $\operatorname{Hom}_R(P_q, -)$ is exact. So the row $q$ has only the cohomology $\operatorname{Hom}_R(P_q, B)$ at $p = 0$, and the limit is $\operatorname{Ext}_R^n(A, B)$.

If $S$ is flat as a right $R$-module, then $\operatorname{Ext}_R^n(A, B) \cong \operatorname{Ext}_S^n(S \otimes_R A, B)$. In @thm:dbcx-change-rings the first module is an $S$-module and the second one is only an $R$-module. Here it is the other way round.
:::

::: solution exr:dbcx-power-series
On the layer $x^pk[x]/x^{p+1}k[x]$ the element $1 - x$ acts as $1$. So $E_1 = 0$. But $H^1(C) = k[x]/(1 - x) \cong k$. The filtration is exhaustive with $\bigcap_p F^pC = 0$, and it is not bounded below. In $k[[x]]$ the element $1 - x$ has the inverse $1 + x + x^2 + \cdots$. So the complex is acyclic, and page and limit agree.
:::

::: solution exr:dbcx-tensor
Write $\otimes$ for the filtered tensor product. For $x \in Z_r^i(C)$ and $y \in Z_r^j(C')$ we have $d(x \otimes y) = dx \otimes y \pm x \otimes dy \in F^{i+j+r}$. So $x \otimes y \in Z_r^{i+j}$. We show that $[x] \otimes [y] \mapsto [x \otimes y]$ is well defined on $E_r$. If $x \in Z_{r-1}^{i+1}$, then $x \otimes y \in Z_{r-1}^{i+j+1}$. If $x = dz$ with $z \in Z_{r-1}^{i-r+1}$, then
$$ dz \otimes y = d(z \otimes y) \mp z \otimes dy . $$
Here $z \otimes dy \in F^{i+j+1}$, and its differential $dz \otimes dy$ (up to sign) is in $F^{i+j+r}$. So $z \otimes dy \in Z_{r-1}^{i+j+1}$. Then $z \otimes y \in F^{i+j-r+1}$ has its differential in $F^{i+j}$, so it is in $Z_{r-1}^{i+j-r+1}$. The case of $y$ is the same.

These maps commute with $d_r$, by the formula for $d(x \otimes y)$. For $r = 0$ the map is an isomorphism: choose in each degree a splitting of the filtrations of the vector spaces. If it is an isomorphism for $r$, then by the theorem of Künneth over a field (@thm:exto-kunneth) it is one for $r + 1$.
:::

::: solution exr:dbcx-triple
*A start.* Let the differentials be $d_1, d_2, d_3$ on $C^{i,j,l}$. Then $D = d_1 + (-1)^id_2 + (-1)^{i+j}d_3$ has $DD = 0$. Filter by $i$. The layer $i$ is the total complex of the double complex $C^{i,\bullet,\bullet}$, up to signs. So $E_1$ is the cohomology of these totals with $d_1$ on it, and each of them has two sequences of its own. The filtration by $i + j$ has the first page $H_3(C)$, the cohomology of $d_3$, and its second page is the cohomology of the total complex of $d_1$ and $d_2$ on $H_3(C)$. So each of the six orders gives groups that are a first approximation of the limit. Take sums of cubes, faces, edges and longer staircases as the examples.
:::

::: solution exr:dbcx-formal
*Well defined.* We have $d(xc - (-1)^{|a|}ay) = abc - abc = 0$. Another choice of $x$ or $y$ adds an element of $H(A)[c]$ or $[a]H(A)$. Replace $a$ by $a + ds$. Then $x + sb$ takes the place of $x$, and the cocycle changes by $sbc - (-1)^{|a|}ds\,y = -(-1)^{|a|}d(sy)$. The case of $c$ is the same. For $b + ds$ take $x + (-1)^{|a|}as$ and $y + sc$. Then the cocycle does not change.

*Formal algebras.* A quasi-isomorphism of dg algebras maps Massey products to Massey products, and it is bijective on $H$, so it is also bijective on the cosets. In $H(A)$ we have $d = 0$. If $ab = bc = 0$, we can take $x = y = 0$, and the product contains $0$.

*The Heisenberg algebra.* The complex is the exterior algebra on $\xi, \eta, \zeta$ of degree $1$ with $d\xi = d\eta = 0$ and $d\zeta = -\xi\eta$. Take $a = b = \xi$ and $c = \eta$. Then $ab = 0$ and $bc = \xi\eta = d(-\zeta)$. With $x = 0$ and $y = -\zeta$ the product is the class of $-\xi\zeta$. The space $H^1$ is spanned by $\xi$ and $\eta$. So $[a]H^1 + H^1[c]$ is spanned by the class of $\xi\eta$, which is $0$. The coboundaries in degree $2$ are the multiples of $\xi\eta$, so $[\xi\zeta] \neq 0$. The Massey product does not contain $0$.
:::

::: solution exr:dbcx-random
A random double complex is a sum of squares, staircases and single places, in a random basis at each place. The test in `examples/A10/dbcx/dbcx_test.go` makes $100$ of them in a grid of $16$ places. In all cases both limits have the dimensions of $H^n(\operatorname{Tot}(C))$. In $58$ of the complexes one of the two sequences has a $d_2$ that is not $0$, and in $16$ of them a $d_3$.
:::

::: solution exr:dbcx-lean
Let $D(a, b) = 0$. Then $a = du$ for some $u$, and $d(b + fu) = db + fa = 0$. So $b + fu = dv$, and $D(-u, v) = (a, b)$. The other inclusion is $DD = 0$.

```lean
import Mathlib

variable {A B : Type*} [AddCommGroup A] [AddCommGroup B]

def totalD (d : A →+ A) (e : B →+ B) (f : A →+ B) (x : A × B) : A × B :=
  (-d x.1, f x.1 + e x.2)

theorem total_exact {d : A →+ A} {e : B →+ B} {f : A →+ B}
    (hd : Function.Exact d d) (he : Function.Exact e e)
    (hf : ∀ a, f (d a) = e (f a)) :
    Function.Exact (totalD d e f) (totalD d e f) := by
  rintro ⟨a, b⟩
  constructor
  · intro h
    have h1 : d a = 0 := by simpa [totalD] using congrArg Prod.fst h
    have h2 : f a + e b = 0 := congrArg Prod.snd h
    obtain ⟨u, rfl⟩ := (hd a).1 h1
    obtain ⟨v, hv⟩ := (he (b + f u)).1 (by
      rw [map_add, ← hf, add_comm]; exact h2)
    exact ⟨(-u, v), by simp [totalD, hv]⟩
  · rintro ⟨⟨u, v⟩, h⟩
    have ha : a = -d u := (congrArg Prod.fst h).symm
    have hb : b = f u + e v := (congrArg Prod.snd h).symm
    have h1 : d (d u) = 0 := (hd _).2 ⟨u, rfl⟩
    have h2 : e (e v) = 0 := (he _).2 ⟨v, rfl⟩
    simp [totalD, ha, hb, h1, h2, hf]
```
:::
