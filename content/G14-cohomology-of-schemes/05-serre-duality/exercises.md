---
title: Exercises
---

In these exercises $k$ is a field, and $h^i(\mathcal{F})$ is the dimension of $H^i(X, \mathcal{F})$ over $k$.

::: exercise exr:sdua-quintic {level=1}
Let $C \subset \mathbb{P}^2_k$ be a plane curve of degree $5$.

1. Find $\omega^\circ_C$, and the $m'$ that stands opposite to $m$ in the duality of the sheaves $\mathcal{O}_C(m)$.
2. Find $h^0(\mathcal{O}_C(m))$ and $h^1(\mathcal{O}_C(m))$ for all $m$. Write $h^0(\mathcal{O}_C(m))$ as a polynomial for $m \geq 3$.
:::

::: exercise exr:sdua-point-extension {level=1}
Let $C$ be an integral smooth projective curve over an algebraically closed field $k$, and $P$ a closed point.

1. Find the dimensions of $\operatorname{Ext}^i(k(P), \omega_C)$ by @thm:sdua-duality.
2. Find $\mathcal{E}xt^i(k(P), \mathcal{O}_C)$ from the sequence $0 \to \mathcal{O}_C(-P) \to \mathcal{O}_C \to k(P) \to 0$, and then the dimensions of $\operatorname{Ext}^i(k(P), \mathcal{O}_C)$.
3. Name an extension of $k(P)$ by $\mathcal{O}_C$ that does not split.
:::

::: exercise exr:sdua-quadric {level=1}
Let $Q \subset \mathbb{P}^3_k$ be a quadric surface, the zero scheme of a form of degree $2$.

1. Find $\omega^\circ_Q$, and $h^i(\mathcal{O}_Q(m))$ for all $i$ and $m$.
2. For $Q = V_+(x_0x_3 - x_1x_2)$, the image of $\mathbb{P}^1_k \times \mathbb{P}^1_k$ under the Segre embedding, find $\omega_Q$ as $\mathcal{O}(a, b)$, and compute the numbers of part 1 once more.
3. Which of the results of part 1 change for the cone $x_0x_1 = x_2^2$ and for the union of two planes?
:::

::: exercise exr:sdua-dimension-zero {level=1}
Let $B \neq 0$ be a $k$-algebra of finite dimension and $X = \operatorname{Spec} B$.

1. Show that the $B$-module $B^\vee = \operatorname{Hom}_k(B, k)$ with $(b\lambda)(c) = \lambda(bc)$ and with the trace $\lambda \mapsto \lambda(1)$ gives the dualizing sheaf of $X$.
2. Show $B^\vee \cong B$ for $B = k[x]/(x^e)$.
3. Show that $B^\vee$ is not isomorphic to $B$ for $B = k[x, y]/(x^2, xy, y^2)$.
:::

::: exercise exr:sdua-simple-poles {level=1}
Let $k$ be algebraically closed.

1. Find all residues of $\frac{dz}{z}$ and, for $k = \mathbb{C}$, of $\frac{dz}{z^2 + 1}$ on $\mathbb{P}^1$.
2. Let $P_1, \dots, P_s$ be different points of $\mathbb{P}^1_k$ and $c_1, \dots, c_s \in k$. Show that a rational form with at most simple poles at the $P_i$, with $\operatorname{Res}_{P_i} = c_i$ and with no other poles exists if and only if $\sum_i c_i = 0$. Show that it is unique.
:::

::: exercise exr:sdua-splitting {level=2}

1. Let $\mathcal{E}$ be locally free of finite rank on $\mathbb{P}^1_k$. Prove $h^1(\mathcal{E}) = h^0(\mathcal{E}^\vee(-2))$ from @thm:cpsp-splitting, without duality.
2. Let $k$ be algebraically closed, $a \geq 0$ and $D = a \cdot \infty$ on $\mathbb{P}^1_k$. Show that the principal parts $z^{-j-1}dz$ at the point $0$, for $0 \leq j \leq a$, give a basis of $H^1(\mathbb{P}^1, \Omega(-D))$. Find the dual basis of $H^0(\mathbb{P}^1, \mathcal{O}(D))$ for the pairing @eq:sdua-residue-pairing.
:::

::: exercise exr:sdua-embedded-point {level=2}
Let $X \subset \mathbb{P}^2_k$ be the closed subscheme with the ideal $(x_0^2, x_0x_1)$, let $L = V_+(x_0)$ and $P = (0 : 0 : 1)$.

1. Construct an exact sequence $0 \to k(P) \to \mathcal{O}_X \to \mathcal{O}_L \to 0$.
2. Show that $h^0(\mathcal{O}_X(-q)) = 1$ for all $q \geq 1$. What does @thm:sdua-duality say about the ring $k[x, y]/(x^2, xy)$ at the origin?
3. Find all sheaves $\mathcal{E}xt^i(\mathcal{O}_X, \omega_{\mathbb{P}^2})$. Which functions on $X$ act as $0$ on $\omega^\circ_X$?
:::

::: exercise exr:sdua-quartic-cone {level=2}
Let $B = k[s^4, s^3t, st^3, t^4] \subset k[s, t]$. This is the ring of the affine cone over the curve $C_4$ of Section 4.1. Let $\mathfrak{n}$ be the ideal of all elements with constant term $0$.

1. Show that $B/(s^4, t^4)$ has finite dimension over $k$.
2. Show that $t^4 \cdot (s^3t)^2 \in s^4B$, but $(s^3t)^2 \notin s^4B$. Deduce that $B_\mathfrak{n}$ is not Cohen-Macaulay.
3. Show that $B_\mathfrak{p}$ is Cohen-Macaulay for all other maximal ideals $\mathfrak{p}$ of $B$.
:::

::: exercise exr:sdua-product {level=2}
Let $X$ and $Y$ be nonempty projective schemes, smooth over $k$ of relative dimensions $m$ and $n$, and $Z = X \times_k Y$ with the projections $p$ and $q$.

1. Show that $\omega_Z \cong p^\ast\omega_X \otimes q^\ast\omega_Y$.
2. Let $\operatorname{tr}_X$ and $\operatorname{tr}_Y$ be the traces of dualizing sheaves $\omega_X$ and $\omega_Y$. Show by the Künneth formula that $\alpha \otimes \beta \mapsto \operatorname{tr}_X(\alpha)\operatorname{tr}_Y(\beta)$ is a linear form on $H^{m+n}(Z, \omega_Z)$. Let $\mathcal{F} = p^\ast\mathcal{E} \otimes q^\ast\mathcal{E}'$ with $\mathcal{E}$ and $\mathcal{E}'$ locally free of finite rank. Show that it gives a perfect pairing of $\operatorname{Hom}(\mathcal{F}, \omega_Z)$ and $H^{m+n}(Z, \mathcal{F})$.
3. Find the Hodge numbers $h^q(\Omega^p_Z)$ of $Z = \mathbb{P}^1_k \times \mathbb{P}^1_k$.
:::

::: exercise exr:sdua-omega-endomorphisms {level=2}
Let $X$ be a projective Cohen-Macaulay scheme over $k$ whose components all have the dimension $n$.

1. Show that $H^0(X, \mathcal{O}_X)$ and $\operatorname{Hom}(\omega^\circ_X, \omega^\circ_X)$ have the same dimension.
2. Show that the multiplication $H^0(X, \mathcal{O}_X) \to \operatorname{Hom}(\omega^\circ_X, \omega^\circ_X)$ is an isomorphism.
3. Show that part 2 is false for the scheme of @exr:sdua-embedded-point.
:::

::: exercise exr:sdua-torsion-free {level=2}
Let $X$ be an integral projective scheme of dimension $n$ over $k$, with the function field $K$.

1. Show that $\omega^\circ_X$ is torsion-free: if $U \subseteq X$ is open and affine, $a \in \mathcal{O}_X(U)$ and $s \in \omega^\circ_X(U)$ with $as = 0$, then $a = 0$ or $s = 0$.
2. Let $f : X \to \mathbb{P}^n_k$ be a finite morphism. Show that the stalk of $\omega^\circ_X$ at the generic point of $X$ has dimension $1$ over $K$.
:::

::: exercise exr:sdua-divisors-quadric {level=2}
Let $X = \mathbb{P}^1_k \times \mathbb{P}^1_k$, and let $D$ be a nonempty effective Cartier divisor on $X$ with $\mathcal{O}_X(D) \cong \mathcal{O}(a, b)$, so $a, b \geq 0$.

1. Find $h^0(\mathcal{O}_D)$ from $h^1(\mathcal{O}(-a, -b))$.
2. For which types $(a, b)$ and $(a', b')$ are there nonempty effective divisors $D$ and $D'$ that do not meet?
3. Which divisors on $X$ does @cor:sdua-connected cover? Is the condition of the corollary necessary for a connected divisor?
:::

::: exercise exr:sdua-monomial-ideals {level=2 compute=true}
Let $A$ be a polynomial ring over $k$ in the variables that occur, $I$ one of the ideals
$$ (x^2, xy) , \quad (x^2, xy, y^2) , \quad (xy, yz, zx) , \quad (xz, xw, yz, yw) , \quad (ab, bc, cd, de, ea) , $$
and $B = A/I$. The *Taylor resolution* of $B$ for monomials $m_1, \dots, m_r$ is the free resolution with a basis vector $e_T$ for each $T \subseteq \{1, \dots, r\}$, in the degree of the least common multiple $m_T$ of the $m_i$ with $i \in T$. Its differential is the one of the Koszul complex, with the coefficient $m_T/m_{T \setminus i}$ at $e_{T \setminus i}$.

1. Let $a \in \mathbb{Z}^n$ be an exponent. Describe the part of degree $a$ of the complex $\operatorname{Hom}_A(-, A)$ of this resolution.
2. Compute the dimensions of the graded parts of $\operatorname{Ext}^i_A(B, A)$ for the five ideals.
3. Which of the rings $B$ are Cohen-Macaulay at the origin?
:::

::: exercise exr:sdua-finite-free {level=3}
Let $X$ be a projective scheme over $k$, all of whose components have the dimension $n \geq 1$, and let $\pi : X \to P = \mathbb{P}^n_k$ be a finite morphism.

1. Let $A$ be a regular local ring and $M$ a finitely generated $A$-module with $\operatorname{Ext}^j_A(M, A) = 0$ for all $j > 0$. Show that $M$ is free.
2. Show that $X$ is Cohen-Macaulay if and only if $\pi_\ast\mathcal{O}_X$ is locally free. Use the invertible sheaf $\pi^\ast\mathcal{O}(1)$ and condition 2 of @thm:sdua-duality.
3. Let $X \subset \mathbb{P}^{n+1}_k$ be a hypersurface of degree $d$ that does not contain the point $(0 : \dots : 0 : 1)$, and let $\pi$ be the projection from this point. Show $\pi_\ast\mathcal{O}_X \cong \bigoplus_{j=0}^{d-1}\mathcal{O}(-j)$.
:::

::: exercise exr:sdua-normal-surface {level=3}
Let $X$ be a normal projective surface over $k$, with all components of dimension $2$, and $\mathcal{L}$ an ample invertible sheaf on $X$.

1. Show that $H^i(X, \mathcal{L}^{-q}) = 0$ for $i \leq 1$ and all large $q$.
2. Let $D_q$ be an effective Cartier divisor on $X$ with $\mathcal{O}_X(D_q) \cong \mathcal{L}^q$. Show that the restriction $H^1(X, \mathcal{O}_X) \to H^1(D_q, \mathcal{O}_{D_q})$ is injective for all large $q$.
3. Show that part 1 is false for the union of two planes in $\mathbb{P}^4_k$ with one common point. Which hypothesis is missing?
:::

::: exercise exr:sdua-double-cover {level=3}
Let $k$ be algebraically closed with $\operatorname{char} k \neq 2$, let $f \in k[x]$ be a polynomial that is not a square in $k(x)$, and $K = k(x)(y)$ with $y^2 = f$. Let $C$ be the integral smooth projective curve with the function field $K$, and $\pi : C \to \mathbb{P}^1_k$ the morphism given by $x$. Prove part 1 of @thm:sdua-residues for $C$ without @lem:sdua-trace-residue, in these steps. For a parameter $u$ at $Q$ and a point $P$ over $Q$ let $e_P$ be the order of $u$ at $P$. You may use that the numbers $e_P$ over $Q$ have the sum $2$.

1. Let $\theta$ be a rational form on $\mathbb{P}^1_k$ and $Q \in \mathbb{P}^1$. Show $\sum_{\pi(P) = Q}\operatorname{Res}_P\pi^\ast\theta = 2\operatorname{Res}_Q\theta$.
2. Use the automorphism $\sigma$ of $C$ with $\sigma(y) = -y$ to show $\sum_P\operatorname{Res}_P\omega = 0$ for every rational form $\omega$ on $C$.
3. Let $f(a) = b^2 \neq 0$. Find the residues of $\frac{dx}{(x - a)y}$ at all points where $x = a$.
:::

::: exercise exr:sdua-gap-surface {level=3}
Let $i : \mathbb{P}^1_k \to \mathbb{P}^3_k$ be the closed immersion with the image $C_4$ of Section 4.1. Let $X \subset \mathbb{P}^7_k$ be the image of $\mathbb{P}^1_k \times \mathbb{P}^1_k$ under $i \times \operatorname{id}$, followed by the Segre embedding of $\mathbb{P}^3_k \times \mathbb{P}^1_k$. Let $\mathcal{I}$ be the ideal sheaf of $X$.

1. Show that $X$ is smooth and Cohen-Macaulay, that $\mathcal{O}_X(m)$ is $\mathcal{O}(4m, m)$ on $\mathbb{P}^1_k \times \mathbb{P}^1_k$, and that $H^1(X, \mathcal{O}_X(m)) = 0$ for all $m$.
2. Find $h^1(\mathcal{I}(m))$ for all $m \in \mathbb{Z}$.
3. Let $T$ be the ring of the forms on $\mathbb{P}^7_k$ modulo the saturated ideal of $X$, and $\mathfrak{n}$ its ideal generated by the coordinates. Show that $T_\mathfrak{n}$ is not Cohen-Macaulay. So the cone over a smooth surface can fail to be Cohen-Macaulay at its vertex.
:::

::: exercise exr:sdua-linkage {level=4 source=migliorenagel2002}
Let $C \subset P = \mathbb{P}^3_k$ be a Cohen-Macaulay closed subscheme, all of whose components have the dimension $1$. Let $X$ be a complete intersection of type $(a, b)$ that contains $C$, with $X \neq C$. Let $\mathcal{J} \subset \mathcal{O}_X$ be the ideal sheaf of $C$ in $X$, and $\mathcal{J}' = \mathcal{H}om_X(\mathcal{O}_C, \mathcal{O}_X)$. This is the sheaf of the functions on $X$ that annihilate $\mathcal{J}$. The closed subscheme $C'$ of $X$ with the ideal sheaf $\mathcal{J}'$ is *linked* to $C$ by $X$. Put $e = a + b - 4$. You may use that $\chi(\mathcal{O}_C(m)) = m \deg C + 1 - p_a(C)$ for all $m$, with a positive integer $\deg C$.

1. Show $\mathcal{J}' \cong \omega^\circ_C(-e)$.
2. Show that $C'$ is Cohen-Macaulay and that all its components have the dimension $1$. Show that $C$ is linked to $C'$ by $X$.
3. Show $\deg C + \deg C' = ab$ and $p_a(C) - p_a(C') = \frac{e}{2}(\deg C - \deg C')$.
4. Show that $H^1(P, \mathcal{I}_C(m))$ and $H^1(P, \mathcal{I}_{C'}(e - m))$ are dual to each other for all $m$.
5. Let $C = C_4$ and $(a, b) = (2, 3)$. Find $\deg C'$, $p_a(C')$ and $h^1(\mathcal{I}_{C'}(m))$ for all $m$. Name a curve of degree $2$ with these numbers.
:::

::: exercise exr:sdua-lean {level=2 lean=true}
Prove in Lean that the Koszul complex $0 \to R \to R^2 \to R$ of two elements $f, g$ is exact at the first two places if $f, g$ is a regular sequence. Then show that $x_0, x_1$ is such a sequence in a polynomial ring. Mathlib says `IsWeaklyRegular` when it does not ask $(f, g) \neq R$.

```lean
import Mathlib.RingTheory.Regular.RegularSequence
import Mathlib.Algebra.MvPolynomial.Division
import Mathlib.Algebra.Exact.Basic
import Mathlib.Tactic.LinearCombination

open RingTheory.Sequence MvPolynomial

theorem weaklyRegular_pair {R : Type*} [CommRing R] {f g : R} :
    IsWeaklyRegular R [f, g] ↔
      (∀ a, f * a = 0 → a = 0) ∧ ∀ a b, g * a = f * b → ∃ c, a = f * c := by
  sorry

theorem koszul_exact {R : Type*} [CommRing R] {f g : R}
    (h : IsWeaklyRegular R [f, g]) :
    Function.Injective (fun c : R => (-(g * c), f * c)) ∧
      Function.Exact (fun c : R => (-(g * c), f * c))
        (fun p : R × R => f * p.1 + g * p.2) := by
  sorry

theorem X_X_weaklyRegular (K : Type*) [Field K] :
    IsWeaklyRegular (MvPolynomial (Fin 2) K) [(X 0 : MvPolynomial (Fin 2) K), X 1] := by
  sorry
```

Do it first on paper. For the first theorem unfold the definition with `isWeaklyRegular_cons_iff`. For the last one use that `X 0` is prime (`prime_X`).
:::

## Talk about it

1. The two planes with one common point look harmless. Which of the three tests of this chapter shows best what is wrong at the point, and why?
2. The dualizing sheaf is defined by a property, and it is built from an embedding. Where in this chapter did you need the property, and where the construction?
3. In characteristic $0$ the residue theorem on a compact Riemann surface follows from the theorem of Stokes. What takes the place of Stokes in our proof?

Project: take the six vertices of the triangulated projective plane, and the ideal of the monomials of the sets of vertices that are not faces. Show with the program that the quotient ring by this ideal is Cohen-Macaulay over $\mathbb{F}_3$, but not over $\mathbb{F}_2$. Then look for other triangulated surfaces and spaces, and guess which property of the space decides.
