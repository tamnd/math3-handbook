---
title: Exercises
---

::: exercise exr:slin-coordinate-planes {level=1}
A coordinate plane of $\mathbb{R}^4$ is spanned by the vectors of two of the coordinates $q_1, q_2, p_1, p_2$. Find the symplectic complement of each of the six planes, and say which planes are Lagrangian and which are symplectic.
:::

::: exercise exr:slin-lines {level=1}
Let $V$ be a symplectic vector space of dimension $2n \ge 2$. Show that lines are isotropic and hyperplanes coisotropic. When is a line Lagrangian?
:::

::: exercise exr:slin-sl2 {level=1}
Show that $\operatorname{Sp}(2) = SL(2, \mathbb{R})$. Find a matrix in $SL(4, \mathbb{R})$ that is not in $\operatorname{Sp}(4)$.
:::

::: exercise exr:slin-small-williamson {level=1}
Find the normal form of $Q = q^2 + 4p^2$ on $\mathbb{R}^2$ and a matrix $P$. Compare the area of $\{ Q < 1 \}$ with $\pi r_1^2$.
:::

::: exercise exr:slin-mixed-kind {level=2}
Let $V_j$ be the plane of $q_j$ and $p_j$ in $\mathbb{R}^{2n}$, and let $W = W_1 \oplus \dots \oplus W_n$ with subspaces $W_j \subseteq V_j$. Find $W^\omega$, and find the numbers $k$ and $r$ of @thm:slin-adapted-basis from the dimensions of the $W_j$. When is $W$ Lagrangian, and when is it symplectic?
:::

::: exercise exr:slin-common-complement {level=2}
Let $L$ and $L'$ be Lagrangian subspaces of $V$, and let $r = \dim(L \cap L')$.

1. Find a symplectic basis with $L = \operatorname{span}(e_1, \dots, e_n)$ and $L' = \operatorname{span}(e_1, \dots, e_r, f_{r+1}, \dots, f_n)$.
2. Find a Lagrangian subspace $L''$ with $L \cap L'' = L' \cap L'' = 0$.
:::

::: exercise exr:slin-transversal-pairs {level=2}
Show that $\operatorname{Sp}(2n)$ acts transitively on the pairs $(L, L')$ of Lagrangian subspaces of $\mathbb{R}^{2n}$ with $L \cap L' = 0$. Find the stabilizer of the pair $(\mathbb{R}^n, i\mathbb{R}^n)$.
:::

::: exercise exr:slin-palindrome {level=2}
Let $\chi$ be the characteristic polynomial of $P \in \operatorname{Sp}(2n)$. Show that $\chi(\lambda) = \lambda^{2n}\chi(1/\lambda)$, so that its coefficients form a palindrome. For $n = 2$ write $\chi = \lambda^4 - a\lambda^3 + b\lambda^2 - a\lambda + 1$ and find the quadratic equation for $x = \lambda + 1/\lambda$.
:::

::: exercise exr:slin-graph {level=2}
Let $P$ be a linear map of a symplectic vector space $(V, \omega)$ to itself. On $V \oplus V$ take the form $\omega \oplus (-\omega)$. Show that $P$ is symplectic exactly if its graph $\{ (v, Pv) \}$ is Lagrangian.
:::

::: exercise exr:slin-cayley-disc {level=2}
Let $n = 1$. Show that $\sigma \mapsto (i - \sigma)/(i + \sigma)$ is a bijection from the upper half plane to the unit disc. Let $U = e^{i\theta} \in U(1)$. How does $w$ change if $J$ is replaced by $UJU^{-1}$?
:::

::: exercise exr:slin-tamed-only {level=2}
Let $n = 2$, $0 < c < 1$, and $Wz = (c\bar z_2, 0)$. Find the structure $J$ of $W$ in @thm:slin-cayley. Check by hand that $J^2 = -1$, that $\omega_0$ tames $J$, and that $J$ is not compatible.
:::

::: exercise exr:slin-complex-line {level=2}
A complex line in $\mathbb{C}^n$ is a set $\mathbb{C}a$ with $a \ne 0$. Areas on it are measured with $\omega_0$.

1. Let $E = E(\pi r_1^2, \dots, \pi r_n^2)$ with $r_1 \le \dots \le r_n$. Show that the least area of a section $E \cap \mathbb{C}a$ is $w_L(E)$.
2. Let $E$ be any ellipsoid with the center $0$. Find a compatible structure $J$ such that $w_L(E)$ is the least area of a section of $E$ by a $J$-complex line.
3. Let $E$ be the image of the unit ball under $\operatorname{diag}(\frac13, 3, \frac13, 3)$ in the order $(q_1, p_1, q_2, p_2)$. Find the area of the section by the line of $a = (1, i)$, and compare it with $w_L(E)$.
:::

::: exercise exr:slin-exp {level=3}
Let $P \in \operatorname{Sp}(2)$. Show that $P = e^X$ with $X \in \mathfrak{sp}(2)$ exactly if $\operatorname{tr}P > -2$ or $P = -I$.
:::

::: exercise exr:slin-triple {level=3}
For Lagrangian subspaces $L_1, L_2, L_3$ of $V$ take the quadratic form $\omega(v_1, v_2) + \omega(v_2, v_3) + \omega(v_3, v_1)$ on $L_1 \oplus L_2 \oplus L_3$. Let $s(L_1, L_2, L_3)$ be the difference $n_+ - n_-$ of the numbers in its signature (@def:form-signature).

1. Show that $s$ changes its sign if two of the subspaces change places. What is $s$ if two of them are equal?
2. Let $L_1 \cap L_3 = 0$. Show that $s$ is the difference $n_+ - n_-$ of the form $\omega(x_1, x_3)$ on $L_2$, where $v_2 = x_1 + x_3$ with $x_1 \in L_1$ and $x_3 \in L_3$. So $|s| \le n$.
3. Find $s$ for the lines in the plane with the angles $0$, $60$ and $120$ degrees.
:::

::: exercise exr:slin-crossing {level=3}
Let $L$ be a loop in $\Lambda(n)$ with $L(t) \cap i\mathbb{R}^n = 0$ except at finitely many times $t_1, \dots, t_m$ in $(0, 1)$. For the other times $L(t)$ is the graph $L_{A(t)}$ of a symmetric matrix. Suppose that at each $t_k$ one eigenvalue of $A(t)$ tends to $\pm\infty$ from the left and to $\mp\infty$ from the right, and that the others have finite limits, the same ones from both sides. Show that $\mu(L)$ is the number of the $t_k$ with $+\infty$ on the left minus the number of those with $-\infty$ on the left. Test this with $e^{\pi it}\mathbb{R}$.
:::

::: exercise exr:slin-compact {level=4 source=mcduffsalamon2017}
Let $K$ be a compact subgroup of $\operatorname{Sp}(2n)$. Show that there is a $P \in \operatorname{Sp}(2n)$ with $P^{-1}KP \subseteq U(n)$.
:::

::: exercise exr:slin-random {level=2 compute=true}
1. Take $S = M^{\mathsf T}M$ with random $4 \times 4$ matrices $M$, and compute $r_1^2$ and $r_2^2$. Replace $S$ by $P^{\mathsf T}SP$ with random symplectic $P$, and check that the numbers stay the same.
2. Make $10^4$ random matrices in $\operatorname{Sp}(4)$ as products of shears. Find the smallest shadow of the unit ball on the plane of $q_1$ and $p_1$, and on the plane of $q_1$ and $q_2$.
:::

::: exercise exr:slin-lean {level=2 lean=true}
Let $A$ be a matrix of the symplectic group. Show in Lean that its transposed matrix is in the group, and that the group contains an inverse of $A$. Mathlib's `Matrix.J` is our $J_0$, and its group is the set of the $A$ with $AJ_0A^{\mathsf T} = J_0$.

```lean
open Matrix in
example (A : Matrix (Fin 2 ⊕ Fin 2) (Fin 2 ⊕ Fin 2) ℝ)
    (hA : A ∈ symplecticGroup (Fin 2) ℝ) :
    Aᵀ ∈ symplecticGroup (Fin 2) ℝ := by
  sorry

open Matrix in
example (A : Matrix (Fin 2 ⊕ Fin 2) (Fin 2 ⊕ Fin 2) ℝ)
    (hA : A ∈ symplecticGroup (Fin 2) ℝ) :
    ∃ B ∈ symplecticGroup (Fin 2) ℝ, B * A = 1 ∧ A * B = 1 := by
  sorry
```
:::
