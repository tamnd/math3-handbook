---
title: Exercises
---

::: exercise exr:cdfr-dual-sdp {level=1}
Let $p = \inf \{ 2 X_{12} : X_{11} = 1 , \ X_{22} = 1 , \ X \succeq 0 \}$ in $\mathbb{S}^2$.

1. Write $C$, $A_1$, $A_2$ and $b$, and write the dual program (D).
2. Show that (D) is the problem to maximize $y_1 + y_2$ subject to $y_1 \le 0$, $y_2 \le 0$ and $y_1 y_2 \ge 1$, and find $d$.
3. Show that both sides have strict points, and conclude $p = d$ by @thm:cdfr-conic-duality.
:::

::: exercise exr:cdfr-slackness-check {level=1}
For the pair of @exr:cdfr-dual-sdp take $X = \begin{bmatrix} 1 & -1 \\ -1 & 1 \end{bmatrix}$ and $y = (-1, -1)$.

1. Compute $S = C - A^* y$ and check $X S = 0$.
2. Conclude with @prop:cdfr-slackness that $X$ and $y$ are optimal.
3. Use $X S = 0$ to show that $X$ is the only solution of (P).
:::

::: exercise exr:cdfr-four-systems {level=1}
For each system in $\mathbb{S}^2$, find a positive definite solution, or show that there is none. For an infeasible system, give a solution of (II) of @thm:cdfr-alternative.

1. $X_{11} = 0$.
2. $X_{11} + X_{22} = 1$ and $X_{12} = 1$.
3. $X_{11} = 1$ and $X_{12} = 1$.
4. $X_{11} - X_{22} = 0$ and $X_{12} = 0$.
:::

::: exercise exr:cdfr-face-psd3 {level=1}
Let $X$ have the rows $(1, 1, 0)$, $(1, 1, 0)$ and $(0, 0, 0)$.

1. Find the subspace $L$ with $\operatorname{face}(\{ X \}, \mathbb{S}^3_+) = \mathcal{F}_L$, and the dimension of this face.
2. Give a positive semidefinite $Z$ with $\mathcal{F}_L = \mathbb{S}^3_+ \cap Z^\perp$.
3. Is $X + E_{33}$ in the relative interior of $\mathcal{F}_L$?
:::

::: exercise exr:cdfr-zero-diagonal {level=1}
Take the system $X_{11} + X_{22} = 1$, $X_{33} = 0$, $X \succeq 0$ in $\mathbb{S}^3$.

1. Find $y$ with $z = A^* y \succeq 0$, $z \ne 0$ and $\langle b, y \rangle = 0$, and find the face $\mathbb{S}^3_+ \cap z^\perp$.
2. Show that the reduced system has a strict point, so that the singularity degree is $1$.
:::

::: exercise exr:cdfr-neither-attained {level=2}
1. Show that $\inf \{ X_{11} : X_{12} = 1 , \ X \succeq 0 \}$ in $\mathbb{S}^2$ has the value $0$ and no solution, and that its dual has the value $0$ and a solution.
2. Combine this program with @ex:cdfr-not-attained on the cone $\mathbb{S}^2_+ \times \mathbb{S}^2_+$. Show that the new pair has $p = d = 0$, and that neither side has a solution.
:::

::: exercise exr:cdfr-opening-a {level=2}
Replace $x_1 + 1$ by $x_1 + a$ in @eq:cdfr-opening, for a real number $a$, and keep the program as (D).

1. Show that $p = a$ for each $a$.
2. Show that $d = 0$ for $a \ge 0$. So the gap is $a$.
3. For $a < 0$, show that (D) is weakly infeasible.
:::

::: exercise exr:cdfr-lorentz-kinds {level=2}
Let $K = \mathbb{L}^3$ and $A x = (x_3 - x_1, x_2)$. For each $b = (s, t) \in \mathbb{R}^2$, decide which holds: a solution in $\operatorname{int} K$; solutions, but none in $\operatorname{int} K$; weak infeasibility; strong infeasibility. Find $A(K)$.
:::

::: exercise exr:cdfr-sum-not-closed {level=2}
Let $K_1 = \mathbb{L}^3$ and $K_2 = \{ s (1, 0, -1) : s \ge 0 \}$.

1. Show that $(a, 1, -a)$ is in the closure of $K_1 + K_2$ for each $a$, and not in $K_1 + K_2$.
2. Write $K_1 + K_2$ as $A(K)$ for $K = \mathbb{L}^3 \times \mathbb{R}_+$, and show that $\ker A \cap K$ is not a subspace.
:::

::: exercise exr:cdfr-polyhedral-nice {level=2}
Let $K = \{ x \in \mathbb{R}^n : G x \ge 0 \}$ with the rows $g_1, \dots, g_k$ of $G$.

1. Show that $K$ is nice.
2. Let $A x = b$, $x \in K$ have a solution, and let $J$ be the set of $j$ with $g_j^{\mathsf T} x = 0$ for all solutions $x$. Show that one step of facial reduction gives the face $F_J = \{ x \in K : g_j^{\mathsf T} x = 0 \text{ for } j \in J \}$, and that $F_J$ is the minimal face of the feasible set. So the singularity degree is at most $1$.
:::

::: exercise exr:cdfr-correlation {level=2}
Take the system $X_{11} = X_{22} = X_{33} = 1$, $X_{12} = 1$, $X \succeq 0$ in $\mathbb{S}^3$.

1. Find $y$ with $A^* y = (e_1 - e_2)(e_1 - e_2)^{\mathsf T}$ and $\langle b, y \rangle = 0$.
2. Write the reduced system on the face, and show that it has a strict point.
3. Describe all solutions.
:::

::: exercise exr:cdfr-compute {level=2 compute=true}
For $n \ge 2$ the chain system in $\mathbb{S}^n$ has the constraints $X_{11} = 0$ and $X_{k+1, k+1} - 2 X_{k n} = 0$ for $k = 1, \dots, n - 2$. For $n = 2$ it is the single constraint $X_{11} = 0$, and for $n = 3$ it is @ex:cdfr-two-steps with the indices $2$ and $3$ exchanged.

1. Run `Reduce` of `examples/C17/facial` on the chain system for $n = 5$. Report each $y_i$, each $z_i$ and the final face.
2. Check the first two certificates by hand: $z_i = A^* y_i$, $\langle b, y_i \rangle = 0$, and $z_i$ is positive semidefinite on $F_{i-1}$.
3. Show that the solution set is $\{ t E_{55} : t \ge 0 \}$.
:::

::: exercise exr:cdfr-birkhoff {level=2}
For an $n \times n$ permutation matrix $P$ let $x = \operatorname{vec} P \in \mathbb{R}^{n^2}$ and $Y_P = (1, x)(1, x)^{\mathsf T} \in \mathbb{S}^{1 + n^2}$. Let $T x = e$ be the $2n$ row and column sums, with $e = (1, \dots, 1)$, and let $W$ be the matrix with the columns $(-1, t_i)$, where $t_i^{\mathsf T}$ are the rows of $T$.

1. Show that the range of each $Y_P$ lies in $L = \ker W^{\mathsf T}$, and that $\dim L = (n - 1)^2 + 1$.
2. Show that the vectors $(1, \operatorname{vec} P)$ span $L$. Use the theorem of Birkhoff and von Neumann: each doubly stochastic matrix is a convex combination of permutation matrices.
3. Conclude that $\mathcal{F}_L$ is the minimal face of $\mathbb{S}^{1 + n^2}_+$ that contains all $Y_P$, and that $W W^{\mathsf T}$ exposes it.
:::

::: exercise exr:cdfr-lorentz-degree {level=3}
Let $K = \mathbb{L}^{n+1}$ and let $A x = b$, $x \in K$ have a solution. Show that its singularity degree is at most $1$. Use @ex:cdfr-lorentz-faces, and treat the case where $0$ is the only solution separately.
:::

::: exercise exr:cdfr-roshchina {level=3 source=roshchina2014}
Roshchina proves that each facially exposed closed convex cone in $\mathbb{R}^3$ is nice, and she builds a facially exposed cone in $\mathbb{R}^4$ that is not nice [@roshchina2014, Theorems 1 and 2]. For $0 \le t \le \pi/4$ let
$$ \begin{aligned} \gamma_1(t) &= (0, -\sin t, \cos t - 1) , & \gamma_2(t) &= (0, \cos t - 1, -\sin t) , \\ \gamma_3(t) &= (-\sin t, 1 - \cos t, 0) , & \gamma_4(t) &= (\cos t - 1, \sin t, 0) . \end{aligned} $$
Let $C$ be the convex hull of the four arcs, $c = (\frac12, 0, \frac12)$ and $K = \operatorname{cone}(\{ 1 \} \times (2 C + c)) \subseteq \mathbb{R}^4$. Take from the paper that $K$ is closed and facially exposed, that $F = \operatorname{cone}(\{ 1 \} \times (2 \operatorname{conv}(\gamma_3 \cup \gamma_4) + c))$ is a face of $K$, and that $F^\perp$ is spanned by $u = (1, 0, 0, -2)$.

1. Check that $u \perp F$.
2. Show that $\operatorname{cl}(K^* + F^\perp) = F^*$, and that $w = (1, 0, 1, -2)$ lies in $F^*$.
3. Show that $w \notin K^* + F^\perp$. So $K$ is not nice.
:::

::: exercise exr:cdfr-chain {level=3}
Show that the chain system of @exr:cdfr-compute has the singularity degree $n - 1$. So the bound $n - 1$ of @sec:cdfr-reduction is attained for each $n \ge 2$.
:::

::: exercise exr:cdfr-sturm-chain {level=3}
Let $d \ge 1$ and $n = d + 1$, and take the chain system of @exr:cdfr-compute. Find positive definite $X_\varepsilon$ with $\operatorname{dist}(X_\varepsilon, V) \le \varepsilon$ and $\operatorname{dist}(X_\varepsilon, \mathcal{S}) \ge c_d \, \varepsilon^{2^{-d}}$ for some $c_d > 0$. So the exponent of @thm:cdfr-sturm cannot be raised for any $d$.
:::

::: exercise exr:cdfr-chordal {level=4 source=drusvyatskiywolkowicz2017}
A graph on $\{ 1, \dots, n \}$ is chordal if each cycle of four or more vertices has an edge between two vertices that are not neighbours on the cycle. A partial matrix gives the diagonal and the entries on the edges. It is partial positive semidefinite if each fully given principal submatrix is positive semidefinite. Prove the theorem of Grone, Johnson, Sá and Wolkowicz [@drusvyatskiywolkowicz2017, Theorem 5.1.1]: each partial positive semidefinite matrix on a graph $G$ has a positive semidefinite completion if and only if $G$ is chordal.
:::

::: exercise exr:cdfr-lean-duality {level=2 lean=true}
Take $E = \mathbb{R}^n$ with the dot product, a set $K$, and a dual point $y$ with $\langle c - A^{\mathsf T} y, z \rangle \ge 0$ for all $z \in K$. Prove the gap identity, weak duality, and the slackness $\langle c - A^{\mathsf T} y, x \rangle = 0$ when the values are equal. For $\mathbb{S}^n$, write each matrix as a vector of its $n^2$ entries.

```lean
import Mathlib

open Matrix

variable {m n : Type*} [Fintype m] [Fintype n]

theorem cdfr_gap (A : Matrix m n ℝ) (b : m → ℝ) (c x : n → ℝ) (y : m → ℝ)
    (hx : A *ᵥ x = b) : (c - Aᵀ *ᵥ y) ⬝ᵥ x = c ⬝ᵥ x - b ⬝ᵥ y := by
  sorry

theorem cdfr_weak_duality (K : Set (n → ℝ)) (A : Matrix m n ℝ) (b : m → ℝ) (c x : n → ℝ)
    (y : m → ℝ) (hx : A *ᵥ x = b) (hxK : x ∈ K) (hy : ∀ z ∈ K, 0 ≤ (c - Aᵀ *ᵥ y) ⬝ᵥ z) :
    b ⬝ᵥ y ≤ c ⬝ᵥ x := by
  sorry

theorem cdfr_slackness (A : Matrix m n ℝ) (b : m → ℝ) (c x : n → ℝ) (y : m → ℝ)
    (hx : A *ᵥ x = b) (heq : c ⬝ᵥ x = b ⬝ᵥ y) : (c - Aᵀ *ᵥ y) ⬝ᵥ x = 0 := by
  sorry
```
:::

## Talk about it

- Linear programs with feasible points on both sides have equal values. Which property of polyhedral cones gives this, and which property of $\mathbb{S}^n_+$ fails?
- A solver works in floating point. What does it report for the opening, and what can a user trust in its output?
- Facial reduction needs exact zeros, and the data of practice have rounding errors. Is the singularity degree a property of the problem or of its numbers?
- Ramana's dual gives a certificate of infeasibility in real numbers, but its entries can be huge. Is it a certificate that a person can check?
