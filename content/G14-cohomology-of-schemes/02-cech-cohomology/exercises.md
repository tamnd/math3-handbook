---
title: Exercises
---

::: exercise exr:cech-one-set {level=1}
Let $\mathfrak{U}$ consist of one set, $U_1 = X$, and let $\mathcal{G}$ be a presheaf. Write the ordered complex and the full complex, with their differentials. Compute the cohomology of both.
:::

::: exercise exr:cech-degree-zero {level=1}

1. Let $\mathcal{F}$ be a sheaf. Show that $\check{H}^0(\mathfrak{U}, \mathcal{F}) = \Gamma(X, \mathcal{F})$ for every open cover.
2. Let $X$ have two points and the discrete topology. Compute $\check{H}^0$ for the cover by the two points and two presheaves with $\mathcal{G}(U) = \mathbb{Z}$ for $U \neq \varnothing$: one has $\mathcal{G}(\varnothing) = 0$, the other one $\mathcal{G}(\varnothing) = \mathbb{Z}$, with identities as restrictions.
:::

::: exercise exr:cech-minus-four {level=1}
Give the monomial basis of $H^1(\mathbb{P}^1_k, \mathcal{O}(-4))$. Write the class of $\frac{(x+y)^2}{x^3y^3}$ in this basis. Find the matrix and the kernel of the multiplication by $x + y$ from $H^1(\mathbb{P}^1_k, \mathcal{O}(-4))$ to $H^1(\mathbb{P}^1_k, \mathcal{O}(-3))$.
:::

::: exercise exr:cech-punctured-module {level=1}
Let $X = \mathbb{A}^2_k \setminus \{0\}$ and $N = H^1(X, \mathcal{O}_X)$, a module over $k[x, y]$. Describe the action of $x$ and $y$ on the basis. Show that each element of $N$ is killed by a power of the ideal $(x, y)$, and that $N$ is not finitely generated. Show that the elements killed by $x$ and by $y$ are the multiples of $\frac{1}{xy}$.
:::

::: exercise exr:cech-two-sets {level=1}
Which of these schemes over $k$ can be covered by two affine open sets: $\mathbb{P}^1$, $\mathbb{A}^2 \setminus \{0\}$, $\mathbb{A}^3 \setminus \{0\}$, the cubic $y^2z = x^3 + xz^2$, $\mathbb{P}^1 \times \mathbb{P}^1$?
:::

::: exercise exr:cech-three-sets {level=2}
Cover $\mathbb{P}^1_k$ by $V_1 = D(x)$, $V_2 = D(y)$ and $V_3 = D(x + y)$. Show with @thm:cech-compare that this cover and the cover by $V_1, V_2$ have the same groups $\check{H}^p$ for each $\mathcal{O}(m)$, by the map that leaves out the index $3$. Why is @prop:cech-refinement not enough? Find a cocycle $(c_{12}, c_{13}, c_{23})$ for $\mathcal{O}(-2)$ with $c_{12} = \frac{1}{xy}$.
:::

::: exercise exr:cech-own-cover {level=2}
Let $X = \mathbb{A}^2_k \setminus \{0\}$, and let $\mathfrak{V}$ be the cover of $X$ by the one set $X$. Compute $\check{H}^1(\mathfrak{V}, \mathcal{O}_X)$ and compare it with $H^1(X, \mathcal{O}_X)$. Which hypothesis of @thm:cech-compare fails? Now take the cover $\mathfrak{W}$ by $X$ and $D(x)$. Compute $\check{H}^1(\mathfrak{W}, \mathcal{O}_X)$ too.
:::

::: exercise exr:cech-punctured-space {level=2}
Let $n \geq 2$, $X = \mathbb{A}^n_k \setminus \{0\}$ and $S = k[x_1, \dots, x_n]$. Show that $H^0(X, \mathcal{O}_X) = S$, that $H^i(X, \mathcal{O}_X) = 0$ for $i \neq 0, n - 1$, and that $H^{n-1}(X, \mathcal{O}_X)$ has the basis $x_1^{-a_1} \cdots x_n^{-a_n}$ with all $a_i \geq 1$. How many affine open sets do we need to cover $X$?
:::

::: exercise exr:cech-complements {level=2}

1. Let $F \in k[x, y, z]$ be homogeneous of degree $d \geq 1$. Show that $\mathbb{P}^2_k \setminus V_+(F)$ is affine. Use the functions $m/F$ for the monomials $m$ of degree $d$.
2. Show that $\mathbb{P}^2_k \setminus \{[1 : 0 : 0]\}$ is not affine. Look at the class of $\frac{x^2}{yz}$.
:::

::: exercise exr:cech-closed {level=2}
Let $X$ be an affine scheme. Use @thm:cech-serre-criterion for both parts.

1. Show again that a closed subscheme $Z$ of $X$ is affine.
2. Let $f : Z \to X$ be a morphism, and let $X$ have a cover by affine open sets $V_j$ for which all $f^{-1}(V_j)$ are affine. Show again (@thm:mph-affine-local) that $Z$ is affine.
:::

::: exercise exr:cech-quadric-cup {level=2}
Let $Q = \mathbb{P}^1_k \times \mathbb{P}^1_k$. Show that the cup product $H^1(Q, \mathcal{O}(-2, 0)) \times H^1(Q, \mathcal{O}(0, -2)) \to H^2(Q, \mathcal{O}(-2, -2))$ is a nonzero map of spaces of dimension $1$. Give a cochain for the product on the cover by the four sets $U_i \times U_j$. What is $\alpha \cup \alpha$ for $\alpha \in H^1(Q, \mathcal{O}(-2, 0))$?
:::

::: exercise exr:cech-projection-fails {level=2}
Let $j : \mathbb{A}^2_k \setminus \{0\} \to \mathbb{A}^2_k$ be the inclusion, and let $\mathcal{E}$ be the skyscraper sheaf $\kappa(0)$ at the origin. Compute both sides of @eq:cech-projection for $\mathcal{F} = \mathcal{O}$ and $i = 0, 1$. For which $i$ is $\pi^i$ an isomorphism?
:::

::: exercise exr:cech-curves {level=2 compute=true}
Let $q$ have degree $n$ with $3 \leq n \leq 8$ in @ex:cech-double-cover, and let $g$ be the smallest integer with $n \leq 2g + 2$. Write a program that computes $h^0$ and $h^1$ of $f^\ast\mathcal{O}(m)$ from the rank of one matrix on finitely many monomials $t^e$ and $wt^e$. Why are finitely many enough, and where does the polynomial $q$ enter? Give the numbers for $m = 0$ and all $n$, and for $-3 \leq m \leq 5$ and $n = 5$.
:::

::: exercise exr:cech-chevalley {level=3}
Let $f : X \to Y$ be a finite surjective morphism with $X$ affine and $Y$ Noetherian. Show that $Y$ is affine.

1. By Noetherian induction we may assume that each closed subscheme of $Y$ with a smaller underlying set is affine. Reduce to $Y$ reduced with @cor:cech-reduced, and then to $Y$ irreducible with the ideal $\mathcal{I}_1$ of one component.
2. Let $Y$ be integral. Reduce to $X$ integral. Find an injective morphism $u : \mathcal{O}_Y^r \to f_\ast\mathcal{O}_X$ with $r \geq 1$ that is an isomorphism at the generic point.
3. Let $\mathcal{F}$ be coherent on $Y$. Show that $H^i(Y, \mathcal{H}om(f_\ast\mathcal{O}_X, \mathcal{F})) = 0$ for $i > 0$. Compare this sheaf with $\mathcal{F}^r$ and conclude $H^1(Y, \mathcal{F}) = 0$.
:::

::: exercise exr:cech-codimension-two {level=3}
Let $A$ be a normal Noetherian domain and $Z \subseteq \operatorname{Spec} A$ a nonempty closed set such that each prime ideal in $Z$ has height at least $2$. Let $U = \operatorname{Spec} A \setminus Z$. Show that $\Gamma(U, \mathcal{O}_U) = A$ and that $U$ is not affine. For $A = k[x, y, z]/(xy - z^2)$ and $Z$ the origin give a class in $H^1(U, \mathcal{O}_U)$ that is not $0$.
:::

::: exercise exr:cech-affine-factor {level=3}
Let $X$ be a separated and quasi-compact scheme over $k$, let $B$ be a $k$-algebra, and let $p : X \times_k \operatorname{Spec} B \to X$ be the projection.

1. Show $H^i(X \times_k \operatorname{Spec} B, \mathcal{F}) \cong H^i(X, p_\ast\mathcal{F})$ for quasi-coherent $\mathcal{F}$. What is this for $\mathcal{F} = \mathcal{G} \boxtimes \widetilde{N}$?
2. Let $X = \mathbb{P}^1_k$, $B = k[s]$, and let $D$ be the closed subscheme $x^2 = sy^2$ of $\mathbb{P}^1_k \times \mathbb{A}^1_k$. Compute $\Gamma(D, \mathcal{O}_D)$ as a $k[s]$-module from the sequence of $D$, and compare with a direct description of $D$.
:::

::: exercise exr:cech-two-planes {level=4}
In $\mathbb{A}^4_k$ with the coordinates $x, y, z, w$ let $P_1 = \{x = y = 0\}$, $P_2 = \{z = w = 0\}$ and $U = \mathbb{A}^4_k \setminus (P_1 \cup P_2)$.

1. Let $U_i = \mathbb{A}^4_k \setminus P_i$. Find $U_1 \cap U_2$ and $U_1 \cup U_2$, and show $H^i(U_1, \mathcal{O}) = H^i(U_2, \mathcal{O}) = 0$ for $i \geq 2$.
2. Show $H^2(U, \mathcal{O}) \cong H^3(\mathbb{A}^4_k \setminus \{0\}, \mathcal{O}) \neq 0$.
3. Conclude that $P_1 \cup P_2$ is not the set of common zeros of two functions. Find three functions for which it is.
:::

::: exercise exr:cech-lean {level=2 lean=true}
Let $f$ and $g$ generate the ideal $A$, and let $F$, $G$ and $FG$ be the localizations of $A$ at $f$, $g$ and $fg$. Prove in Lean 4 that $0 \to A \to F \times G \to FG$ is exact.

```lean
import Mathlib.RingTheory.Localization.Away.Basic
import Mathlib.RingTheory.Coprime.Lemmas
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

variable {A F G FG : Type*} [CommRing A] [CommRing F] [CommRing G] [CommRing FG]
  [Algebra A F] [Algebra A G] [Algebra A FG] [Algebra F FG] [Algebra G FG]
  [IsScalarTower A F FG] [IsScalarTower A G FG]
  (f g : A) [IsLocalization.Away f F] [IsLocalization.Away g G]

include f g in
theorem standard_injective (h : IsCoprime f g) (a : A)
    (hf : algebraMap A F a = 0) (hg : algebraMap A G a = 0) : a = 0 := by sorry

theorem standard_exact [IsLocalization.Away (f * g) FG] (h : IsCoprime f g)
    (x : F) (y : G) (hxy : algebraMap F FG x = algebraMap G FG y) :
    ∃ a : A, algebraMap A F a = x ∧ algebraMap A G a = y := by sorry
```
:::

## Talk about it

1. Which facts of this chapter hold for every sheaf on every space, which need quasi-coherent sheaves, and which need a separated scheme?
2. "To compute cohomology, choose a cover and do linear algebra." What must be true of the cover, and why are the matrices finite for $\mathbb{P}^1$ and infinite for the punctured plane?
3. The number of affine sets that we need to cover $X$ gives a bound for its cohomology. What do $\mathbb{P}^n$, $\mathbb{A}^n \setminus \{0\}$ and a plane curve say about this number?

Project: extend the program of @exr:cech-curves to plane curves $F = 0$ as in @ex:cech-plane-curve. Compute $h^0$ and $h^1$ of $\mathcal{O}_C(m)$ for degrees up to $5$, compare $h^0 - h^1$ for different $m$, and guess a formula.
