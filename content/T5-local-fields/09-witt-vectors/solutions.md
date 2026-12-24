---
title: Solutions
---

## Check yourself

::: answer chk:lwit-opening
1. The sum is $\frac15(6^5 - 2 \cdot 3^5) = 6 \cdot 243$, so $c = -1458 = 2$. The figure has $2$ for $(3, 3)$.
2. For odd $p$ the terms for $i$ and $p - i$ cancel, since $\beta = -\alpha$. For $p = 2$ we have $-a = a$ and $c = a$: indeed $[a] + [a] = 2[a]$.
3. $7 = 1 - 3 + 9$ and $10 = 1 + 9$, and $17 = -1 - 9 + 27$.
:::

::: answer chk:lwit-polynomials
1. $w_3 = X_0^8 + 2X_1^4 + 4X_2^2 + 8X_3$.
2. By Fermat's little theorem $x \equiv x^p$ modulo $p$. We get $x_0 = 3$, then $9 + 2x_1 = 3$ and $x_1 = -3$, then $81 + 18 + 4x_2 = 3$ and $x_2 = -24$.
3. The first does not, because $9 - 3 = 6$ is not divisible by $4$. The second does, by @lem:lwit-congruence. It belongs to $x = (3, 0, 0, \ldots)$.
:::

::: answer chk:lwit-ring
1. Over $\mathbb{F}_4$ the sum is $(0, 1)$ and the product is $(1, 0)$. Over $\mathbb{Z}$ the sum is $(2, 1)$ and the product is $(1, 4)$.
2. $w_n(1) = 1^{p^n} + 0$. The vector is $(0, 1, 0, 0, \ldots)$.
3. It has one element, so it is the zero ring.
:::

::: answer chk:lwit-frobenius
1. $V(1) = (0, 1, 0, \ldots) = p$, and $V(1)^2 = pV(1) = (0, 0, 1, 0, \ldots) = p^2$.
2. $3 = (0, 1, 0, \ldots)$ and $9 = (0, 0, 1, 0, \ldots)$ in $W(\mathbb{F}_3)$. In $W(\mathbb{Z})$ we need $27 + 3x_1 = 3$, so $3 = (3, -8, \ldots)$.
3. $Vx$ contains all components of $x$. $F$ is injective if and only if $a^p = 0$ implies $a = 0$ in $A$, that is, $A$ has no nonzero nilpotent element.
:::

::: answer chk:lwit-perfect
1. $\mathbb{F}_9$ and $\mathbb{F}_p \times \mathbb{F}_p$. In $\mathbb{F}_p[t]$ the element $t$ has no $p$-th root, and in the last ring $t^p = 0$.
2. It is $\mathbb{Z}_p \times \mathbb{Z}_p$, the strict $p$-ring with this residue ring.
3. Two, one for each homomorphism $\mathbb{F}_4 \to \mathbb{F}_{16}$.
:::

::: answer chk:lwit-mixed
1. $k = \mathbb{F}_4$, $e_K = 2$, $K_0 = \mathbb{Q}_2(\sqrt5)$, and $x^2 - 2$ for $\Pi = \sqrt2$.
2. It would map $p \cdot 1 = 0$ to $p \neq 0$.
3. One. Here $\mathcal{O}_K = W(k)$, and $W(h)$ is the only lift. It is bijective with the inverse $W(h^{-1})$.
:::

::: answer chk:lwit-computing
1. $p^n$. The proof of @prop:lwit-weight works for the weight in the $X_i$ without the $Y_i$.
2. $[2] = 8$ in $\mathbb{Z}/9$, so $s = 16 = 7$. Then $a_0 = 1$, $s = (7 - 1)/3 = 2$ and $a_1 = 2$. The output is $(1, 2^3) = (1, 2)$.
3. The output is the sum in $W_n(\mathbb{F}_q)$, and its definition does not use $g$.
:::

::: answer chk:lwit-artin-schreier
1. $\wp(\mathbb{F}_p) = 0$, so the condition is $a_0 \neq 0$. The field has $p^{p^n}$ elements.
2. $y_0 = 0$ and $y_1^2 + y_1 = t^{-1}$. The degree is $2$.
3. $K(y_0)$ only, since a cyclic group of order $4$ has one subgroup of order $2$.
:::

::: answer chk:lwit-view
1. It is $\lim 2^{p^j} = [2]$, which is a root of unity for odd $p$ and $0$ for $p = 2$. So it is not $2$, and the map is not additive.
2. The sequence $(p^{1/p}, p^{1/p^2}, \ldots)$ with the same roots.
3. No. The vector $[p^\flat] - p$ has the first component $p^\flat \neq 0$.
:::

## Exercises

::: solution exr:lwit-add-three
$S_0 = 2$ and $S_1 = 0 + 0 - 1 - 1 = 1$, so the sum is $(2, 1)$. It is $1 + 1 = 2$ in $\mathbb{Z}/9$. Test: $(2, 1) = [2] + 3[1]$, and $[2] = 2^3 = 8$ gives $8 + 3 = 11 = 2$.
:::

::: solution exr:lwit-ghost-teichmuller
$w_n([a]) = a^{p^n}$. For $[a] + [-a]$ the ghost components are $a^{p^n} + (-a)^{p^n}$. This is $0$ for odd $p$. For $p = 2$ it is $0$ for $n = 0$ and $2a^{2^n}$ for $n \geq 1$. For $a = 1$ and $p = 2$ we need $x_0 = 0$ and $x_0^2 + 2x_1 = 2$, so the first components are $(0, 1)$.
:::

::: solution exr:lwit-z-four
The rule is $(a, b) + (a', b') = (a + a', b + b' + aa')$.

| $+$ | $(0,0)$ | $(1,0)$ | $(0,1)$ | $(1,1)$ |
| --- | --- | --- | --- | --- |
| $(0,0)$ | $(0,0)$ | $(1,0)$ | $(0,1)$ | $(1,1)$ |
| $(1,0)$ | $(1,0)$ | $(0,1)$ | $(1,1)$ | $(0,0)$ |
| $(0,1)$ | $(0,1)$ | $(1,1)$ | $(0,0)$ | $(1,0)$ |
| $(1,1)$ | $(1,1)$ | $(0,0)$ | $(1,0)$ | $(0,1)$ |

The multiples of $1 = (1, 0)$ are $(1, 0), (0, 1), (1, 1), (0, 0)$. So $(a, b) \mapsto a + 2b$ with $a, b \in \{0, 1\}$ is an isomorphism to $\mathbb{Z}/4$.
:::

::: solution exr:lwit-two
$2 = (0, 1, 0, \ldots)$. $F$ is the identity, so $F(2) = 2$. $V(2) = (0, 0, 1, 0, \ldots) = 4$. By @eq:lwit-expansion $1 + V(2) = [1] + V^2[1] = (1, 0, 1, 0, \ldots) = 5$.
:::

::: solution exr:lwit-product-one
$X_0^pY_0^p + pP_1 = (X_0^p + pX_1)(Y_0^p + pY_1)$ gives $P_1 = X_0^pY_1 + X_1Y_0^p + pX_1Y_1$. For $pA = 0$ we need $(a, b)(a', b') = (aa', a^pb' + a'^pb) = (1, 0)$. So $a' = a^{-1}$ and $b' = -a^{-2p}b$.
:::

::: solution exr:lwit-s-two
We need $4S_2 = X_0^4 + Y_0^4 + 2X_1^2 + 2Y_1^2 + 4X_2 + 4Y_2 - S_0^4 - 2S_1^2$. Here
$$ X_0^4 + Y_0^4 - (X_0 + Y_0)^4 = - 4X_0^3Y_0 - 6X_0^2Y_0^2 - 4X_0Y_0^3 , $$
$$ 2X_1^2 + 2Y_1^2 - 2S_1^2 = - 4X_1Y_1 + 4X_0X_1Y_0 + 4X_0Y_0Y_1 - 2X_0^2Y_0^2 . $$
We add and divide by $4$:
$$ S_2 = X_2 + Y_2 - X_1Y_1 + X_0X_1Y_0 + X_0Y_0Y_1 - X_0^3Y_0 - 2X_0^2Y_0^2 - X_0Y_0^3 . $$
For $X_1 = X_2 = Y_1 = Y_2 = 0$ this is @eq:lwit-s-two-short. For $(1, 1, 1) + (1, 0, 0)$ we get $S_0 = 0$, $S_1 = 1 + 0 - 1 = 0$ and $S_2 = 1 + 1 - 1 - 2 - 1 = -2 = 0$. This is $7 + 1 = 0$ in $\mathbb{Z}/8$.
:::

::: solution exr:lwit-p-invertible
For given $u_n$ we solve $u_n = w_n(x_0, \dots, x_n)$ for $x_n$, one after the other, by a division by $p^n$. So $w$ is bijective, and it is a homomorphism. $F$ corresponds to $(u_0, u_1, \ldots) \mapsto (u_1, u_2, \ldots)$, and $V$ to $(u_0, u_1, \ldots) \mapsto (0, pu_0, pu_1, \ldots)$. $W(\mathbb{Q}) \cong \mathbb{Q}^{\mathbb{N}}$ is not a domain, since $(1, 0, 0, \ldots)$ and $(0, 1, 0, \ldots)$ in $\mathbb{Q}^{\mathbb{N}}$ have the product $0$.
:::

::: solution exr:lwit-torsion
$2[x] = (0, x^2, 0, \ldots) = 0$. In general $py = 0$ means $y_i^p = 0$ for all $i$. If $A$ has no nonzero nilpotent element, then $y = 0$. Otherwise let $a \neq 0$ and $a^{p^r} = 0$ with the smallest $r \geq 1$. For $b = a^{p^{r - 1}}$ we have $b \neq 0$ and $b^p = 0$, so $p[b] = 0$.
:::

::: solution exr:lwit-units
1. By $V^i(x)z = V^i(x\,F^i(z))$ and $FV = VF$ the product $V^i(x)V^j(y)$ is $V^i(x\,V^jF^i(y))$, and $x\,V^jF^i(y) \in V^jW(A)$ since this is an ideal.
2. If $xy = 1$, then $x_0y_0 = 1$. Conversely let $x_0$ be a unit. The first component of $x[x_0^{-1}]$ is $1$, so this is $1 - z$ with $z \in VW(A)$. By part 1 $z^j \in V^jW(A)$. The sums $1 + z + \dots + z^{j}$ have fixed components with index at most $j$, so they define a vector $u$. Then $(1 - z)u - 1$ lies in all $V^jW(A)$ and is $0$.
3. $x_0 \neq 0$ and the other components are free: $(q - 1)q^{n - 1}$.
:::

::: solution exr:lwit-v-additive
By @eq:lwit-ghost-v the ghost components of $V(x + y)$ and $V(x) + V(y)$ are $0$ and $p\,w_{n - 1}(x) + p\,w_{n - 1}(y)$. Take $x = (X_0, X_1, \ldots)$ and $y = (Y_0, Y_1, \ldots)$ over $\mathbb{Z}[X_0, \ldots, Y_0, \ldots]$, where the ghost map is injective. So $V(x) + V(y) = V(x + y)$, and the component with the index $n$ is the claim. For the product we have $V(x)V(y) = pV(xy)$, and this is not $V(xy)$. So there is no such rule. Already $P_1(0, X_0; 0, Y_0) = pX_0Y_0$, and $P_0 = X_0Y_0$.
:::

::: solution exr:lwit-f-minus-one
Let $a \in W(\bar{\mathbb{F}}_p)$. As in part 1 of @thm:lwit-artin-schreier the equation $F(y) = y + a$ has the components $y_i^p - y_i = a_i + Q_i$, where $Q_i$ depends only on components with a smaller index. We solve them one after the other in the algebraically closed field $\bar{\mathbb{F}}_p$. The kernel consists of the $y$ with $y_i^p = y_i$ for all $i$, and this is $W(\mathbb{F}_p) = \mathbb{Z}_p$. On $W(\mathbb{F}_p)$ the map is $0$.
:::

::: solution exr:lwit-domain
Let $x, y \neq 0$. Write $x = V^m(x')$ and $y = V^n(y')$ with $x'_0 \neq 0$ and $y'_0 \neq 0$. By $V(u)z = V(uF(z))$ and $FV = VF$
$$ V^m(x')V^n(y') = V^m\big(x'\,V^nF^m(y')\big) = V^{m + n}\big(F^n(x')F^m(y')\big) . $$
The first component of $F^n(x')F^m(y')$ is $x_0'^{p^n}y_0'^{p^m} \neq 0$, and $V$ is injective. So $xy \neq 0$. For $x = 1$ we have $p = V(1) \neq 0$, and hence the characteristic is $0$: it is $0$ or a prime number $r$. For $r \neq p$ the element $r = r \cdot 1$ has the first component $r \neq 0$ in $A$.
:::

::: solution exr:lwit-section
1. $\varphi(x) \equiv x^p$ modulo $p$, and $p$ is not a zero divisor in $\mathcal{O}$. The sequence $u_n = \varphi^n(x)$ satisfies $u_n = \varphi(u_{n - 1})$. So @lem:lwit-dwork gives exactly one vector $s(x)$. The ghost map is injective and $x \mapsto (\varphi^n(x))_n$ is a ring homomorphism, so $s$ is a ring homomorphism. As $w_0(s(x)) = x$, it is injective.
2. The composite takes $x$ to a vector with the first component $x$ modulo $p$. Compose it with the isomorphism $W(k) \to \mathcal{O}$. By @thm:lwit-universal the only homomorphism $W(k) \to \mathcal{O}$ over the identity of $k$ is this isomorphism, and so the only endomorphism of $\mathcal{O} \cong W(k)$ over the identity of $k$ is the identity.
3. $x_0 = p$ and $p^p + px_1 = \varphi(p) = p$. So $s(p) = (p, 1 - p^{p - 1}, \ldots)$.
:::

::: solution exr:lwit-not-noetherian
1. $V(x)V(y) = pV(xy) = V(pxy)$, and $V$ is additive. So the sums of such products are the elements of $V(pW(k))$.
2. Let $n \geq 2$ and $y = V^n[b] \in V^nW(k)$. If $M_{n + 1} = M_n$, then $y = V^{n + 1}(z) + V(pz')$. As $V$ is injective, $V^{n - 1}[b] - V^n(z) = pz'$. By @eq:lwit-expansion the component with the index $n - 1 \geq 1$ on the left side is $b$. On the right side each component with a positive index is a $p$-th power. This is a contradiction.
3. $\mathfrak{a}/\mathfrak{a}^2$ is a vector space over $W(k)/\mathfrak{a} = k$, and the $M_n$ are subspaces, since the $V^nW(k)$ are ideals. They form an infinite strictly decreasing chain. So the dimension is infinite, but a finitely generated ideal would give a finite dimension.
:::

::: solution exr:lwit-fixed-vectors
Let $k = \bar{\mathbb{F}}_p$ and $\bar M = M/pM$. The map $\Phi$ induces a bijective additive map of $\bar M$ with $\Phi(cm) = c^p\Phi(m)$.

1. Let $m \neq 0$ in $\bar M$. If $\Phi(m) = cm$, then $c \neq 0$, and $um$ is fixed for $u^{p - 1} = c^{-1}$. Otherwise $m, \Phi(m)$ is a basis, and $\Phi^2(m) = \alpha m + \beta\Phi(m)$. Here $\alpha \neq 0$: otherwise $\Phi(\Phi(m)) = \Phi(\beta^{1/p}m)$ and $\Phi(m) = \beta^{1/p}m$. The vector $um + v\Phi(m)$ is fixed if and only if $u = \alpha v^p$ and $v = u^p + \beta v^p$, that is, $\alpha^pv^{p^2} + \beta v^p - v = 0$. This polynomial has the derivative $-1$, so it has $p^2$ different roots, and at least one is not $0$. So there is a fixed vector $e_1 \neq 0$. In the same way $\bar M/ke_1$ has a nonzero fixed vector. Let $e_2$ be a lift. Then $\Phi(e_2) = e_2 + ce_1$, and $e_2 + ue_1$ with $u^p - u = -c$ is fixed.
2. Lifts $e_1, e_2 \in M$ are a basis of $M$, because the determinant of a change to a given basis is a unit modulo $p$. Suppose $\Phi(e_i) = e_i + p^r\delta_i$ with $r \geq 1$. For $e_i' = e_i + p^r\eta_i$ we have $\Phi(e_i') - e_i' = p^r(\delta_i + \Phi(\eta_i) - \eta_i)$. In the fixed basis of $\bar M$ the map $\Phi - 1$ is $u \mapsto u^p - u$ on both coordinates, so it is onto. We choose $\eta_i$ such that the bracket lies in $pM$. The limit for $r \to \infty$ is a fixed basis.
3. For a fixed basis $\Phi(x_1e_1 + x_2e_2) = F(x_1)e_1 + F(x_2)e_2$. By @exr:lwit-f-minus-one the vector is fixed if and only if $x_1, x_2 \in \mathbb{Z}_p$.
:::

::: solution exr:lwit-upper-breaks
The proof of @exr:lrmg-artin-schreier uses only the valuation of the right side. It shows: if $E$ is a local field of characteristic $p$ and $z^p - z = c$ with $v_E(c) = -m$, $m \geq 1$ and $p \nmid m$, then $E(z)/E$ is totally ramified of degree $p$ with the break $m$, and $v_{E(z)}(z) = -m$.

1. So $K_1/K$ is totally ramified of degree $p$ with the break $m_0$. By @thm:lwit-artin-schreier $K(y)/K$ is cyclic of degree $p^2$. Let $G = \mathbb{Z}/p^2$ be its group and $H = p\mathbb{Z}/p^2$ the group of $K(y)/K_1$. By @thm:lrmg-upper $G^vH = G$ if and only if $v \leq m_0$, and $G^vH = G$ implies $G^v = G$. So the first upper break is $m_0$. In particular $G_0 = G$.
2. Let $a_1 = 0$. By @eq:lwit-s-one
$$ y_1^p - y_1 = - \sum_{i = 1}^{p - 1} \frac1p\binom pi\, y_0^ia_0^{p - i} . $$
In $K_1$ the valuations of $y_0$ and $a_0$ are $-m_0$ and $-pm_0$. The term with $i = 1$ has the smallest valuation, which is $-l$ with $l = m_0(p^2 - p + 1)$, and $p \nmid l$. So the break of $H$ is $l > m_0$. Since $H_u = G_u \cap H$, the lower breaks of $G$ are $m_0$ and $l$, and $G_u = H$ for $m_0 < u \leq l$. The second upper break is
$$ \varphi_{K(y)/K}(l) = m_0 + \frac{l - m_0}p = p\,m_0 . $$
3. Let $E$ be the compositum of the extensions for $[a_0]$ and for $V[a_1]$, and $\Gamma = \operatorname{Gal}(E/K)$. Let $\chi', \chi'': \Gamma \to \mathbb{Z}/p^2$ be the homomorphisms $\sigma \mapsto \sigma(z) - z$ for solutions $z$ of the two equations. As $\wp$ is additive, $\chi = \chi' + \chi''$ belongs to $a$, and $\chi(\Gamma^v) = G^v$ by @thm:lrmg-upper. By part 2 $\chi'(\Gamma^v) = 0$ if and only if $v > pm_0$. If $a_1 \neq 0$, the extension for $V[a_1]$ is given by $z_1^p - z_1 = a_1$, so $\chi''(\Gamma^v) = 0$ if and only if $v > m_1$. If $a_1 = 0$, then $\chi'' = 0$. Let $w = \max(pm_0, m_1)$. For $v > w$ we get $G^v = 0$. As $p \nmid m_1$ or $m_1 = 0$, we have $pm_0 \neq m_1$. So for $v = w$ exactly one of the two homomorphisms is zero on $\Gamma^w$, and $G^w \neq 0$. Hence $w$ is the last break, and the first one is $m_0$ by part 1.
:::

::: solution exr:lwit-compute
@alg:lwit-polynomials gives the table.

| $n$ | $0$ | $1$ | $2$ | $3$ | $4$ |
| --- | --- | --- | --- | --- | --- |
| terms of $S_n$ | $2$ | $3$ | $8$ | $40$ | $454$ |
| largest absolute value of a coefficient | $1$ | $1$ | $2$ | $12$ | $992$ |
| terms on $\mathbb{F}_2$ | $2$ | $3$ | $5$ | $9$ | $17$ |

In $W(\mathbb{F}_2) = \mathbb{Z}_2$ the components are the binary digits. So on $\mathbb{F}_2$ we have $S_n = x_n + y_n + c_n$ with the binary carry $c_0 = 0$, $c_{n + 1} = x_ny_n + c_nx_n + c_ny_n$. If $c_n$ has $r$ terms, then $c_{n + 1}$ has $2r + 1$. So $c_n$ has $2^n - 1$ terms, and $S_n$ has $2^n + 1$.
:::

::: solution exr:lwit-lean
```lean
import Mathlib.RingTheory.WittVector.Compare
import Mathlib.RingTheory.WittVector.Identities

open WittVector

variable (p : ℕ) [Fact p.Prime]

theorem witt_iso : Nonempty (WittVector p (ZMod p) ≃+* ℤ_[p]) :=
  ⟨WittVector.equiv p⟩

theorem equiv_verschiebung (x : WittVector p (ZMod p)) :
    WittVector.equiv p (verschiebung x) = p * WittVector.equiv p x := by
  have h : verschiebung x = x * p := by
    rw [← verschiebung_frobenius, frobenius_zmodp]
  rw [h, map_mul, map_natCast, mul_comm]
```
The rule $VF = p$ holds in characteristic $p$, and $F$ is the identity on $W(\mathbb{F}_p)$. So $V$ is the multiplication by $p$.
:::
