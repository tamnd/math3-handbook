---
title: Exercises
---

::: exercise exr:sutw-small-products {level=1}
Split $V_2 \otimes V_2$ and $V_1 \otimes V_1 \otimes V_1$ into irreducible representations. Check the dimensions.
:::

::: exercise exr:sutw-character-value {level=1}
Compute the character of $V_3$ on $d(t)$ at $t = \pi/4$, from @eq:sutw-character and from the weights.
:::

::: exercise exr:sutw-descend {level=1}
Which $V_m$ give a representation of $SO(3)$? Do $V_1 \otimes V_1$ and $V_1 \otimes V_2$?
:::

::: exercise exr:sutw-trace {level=1}
Write $\begin{pmatrix} 2 & 1 & 0 \\ 1 & 0 & 3 \\ 0 & 3 & 4 \end{pmatrix}$ as a multiple of $I$ plus a matrix with trace $0$. In which $\mathcal{H}_l$ are the quadratic forms of the two parts?
:::

::: exercise exr:sutw-squares {level=2}
Show with the maps $T_r$ that $\operatorname{Sym}^2 V_m = V_{2m} \oplus V_{2m-4} \oplus \cdots$ and $\Lambda^2 V_m = V_{2m-2} \oplus V_{2m-6} \oplus \cdots$.
:::

::: exercise exr:sutw-cubic {level=2}
Split $x^2y$ and $xyz$ as in @ex:sutw-cubic. Find a basis of $\mathcal{H}_3$ of real polynomials, such that each turn by $90^\circ$ about a coordinate axis permutes them up to signs.
:::

::: exercise exr:sutw-elastic-law {level=2}
Split the $21$ coefficients of the elastic law of @ex:sutw-elastic. Find two independent quadratic forms on the symmetric matrices that all rotations keep.
:::

::: exercise exr:sutw-y-turn {level=2}
Find the matrix $D^2(r(\beta))$ from the turn of the functions $x$, $y$, $z$ and @eq:sutw-linear-functions.
:::

::: exercise exr:sutw-casimir-polynomials {level=2}
Prove $L_Sp = -l(l + 1)p$ on $S^2$ for $p \in \mathcal{H}_l$ without the Laplace-Beltrami operator: take $C$ in place of $L_S$, and express $\sum_k Y_k^2$ on the polynomials by $|v|^2$, $L$ and $\mathcal{E} = x\frac{\partial}{\partial x} + y\frac{\partial}{\partial y} + z\frac{\partial}{\partial z}$.
:::

::: exercise exr:sutw-u2 {level=2}
Find all irreducible representations of $U(2)$ of finite dimension.
:::

::: exercise exr:sutw-catalan {level=2}
Show that $\int_{SU(2)} \chi_1^{2n} \, dg = \frac{1}{n+1}\binom{2n}{n}$, a Catalan number. What does this number count in $V_1^{\otimes 2n}$? What is the mean of $(2\cos t)^{2n}$ for uniform $t$?
:::

::: exercise exr:sutw-so4 {level=3}
1. Show that $SU(2) \times SU(2)$ acts irreducibly on $V_m \otimes V_n$ by $(g, h)(v \otimes w) = gv \otimes hw$, and that these are all its irreducible representations of finite dimension.
2. Which of them are representations of $SO(4)$ (@thm:lcor-low-rank)? Which one is $\mathbb{C}^4$?
3. Show that $\Lambda^2\,\mathbb{C}^4$ is a sum of two irreducible representations of dimension $3$.
:::

::: exercise exr:sutw-curvature {level=3}
A curvature tensor on $\mathbb{R}^3$ is a form $R(x, y, z, w)$, linear in each vector, with $R(y, x, z, w) = -R(x, y, z, w)$, $R(z, w, x, y) = R(x, y, z, w)$ and $R(x, y, z, w) + R(y, z, x, w) + R(z, x, y, w) = 0$. Show that these forms are a space of dimension $6$, and that it splits as $1 + 5$ under $SO(3)$.
:::

::: exercise exr:sutw-triple {level=3}
For which $a, b, c$ has $V_a \otimes V_b \otimes V_c$ an invariant vector $v \ne 0$? Show that it is unique up to a factor, and write it as a polynomial in $z, w, u \in \mathbb{C}^2$.
:::

::: exercise exr:sutw-hermite {level=4 source=hermite1854}
Show that $\operatorname{Sym}^n V_m \cong \operatorname{Sym}^m V_n$. This is Hermite's law of reciprocity.
:::

::: exercise exr:sutw-coefficients {level=4 source=racah1942}
Let $M = a + b - 2r$ and $k = j + r - i$. Show that the coefficient of $p_i \otimes p_k$ in the vector $q_j$ of @alg:sutw-cg-coefficient is
$$ \frac{\sqrt{(M-j)!\,j!\,(a-i)!\,i!\,(b-k)!\,k!}}{M!\,\nu} \sum_s (-1)^s \binom rs \binom{a-r}{i-s} \binom{b-r}{j-i+s} , \qquad \nu^2 = \frac{(r!)^2(a-r)!\,(b-r)!}{M!}\binom{a+b-r+1}{r} . $$
Hint: find a $G$-map $V_M \to V_a \otimes V_b$ that takes $\ell(z)^M$ to $(z_1w_2 - z_2w_1)^r\,\ell(z)^{a-r}\ell(w)^{b-r}$ for each linear form $\ell$.
:::

::: exercise exr:sutw-forms-table {level=2 compute=true}
Write a program that finds the irreducible parts of the forms of degree $d$ on $\mathbb{R}^3$ by counting weights. Run it for $d = 1, \dots, 10$, and compare with @thm:sutw-harmonics.
:::

::: exercise exr:sutw-lean {level=1 lean=true}
For $\sin t \ne 0$ the values of the characters satisfy $\chi_1\chi_m = \chi_{m+1} + \chi_{m-1}$. Prove this in Lean as an identity of sines. For $m = 0$ the last term is $0$.

```lean
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Basic

open Real

example (m : ℕ) (t : ℝ) (ht : sin t ≠ 0) :
    sin (2 * t) / sin t * (sin ((m + 1) * t) / sin t) =
      sin ((m + 2) * t) / sin t + sin (m * t) / sin t := by
  sorry
```
:::
