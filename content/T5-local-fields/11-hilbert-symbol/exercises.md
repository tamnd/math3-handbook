---
title: Exercises
---

::: exercise exr:lqfm-six-fifteen {level=1}
Compute $(6, 15)_v$ at each place $v$ of $\mathbb{Q}$. How many of the signs are $-1$?
:::

::: exercise exr:lqfm-two-three-five {level=1}
Does $2x^2 + 3y^2 = 5z^2$ have a nontrivial zero over $\mathbb{Q}_2$, over $\mathbb{Q}_3$ and over $\mathbb{Q}_5$? Do the same for $2x^2 + 3y^2 = z^2$.
:::

::: exercise exr:lqfm-invariants-three {level=1}
Find $d$ and $\varepsilon$ of $\langle 1, 2, 3 \rangle$ over $\mathbb{Q}_3$. Is the form isotropic?
:::

::: exercise exr:lqfm-steinberg {level=1}
Show that $(a, -a) = 1$ for $a \in K^\times$, and that $(a, 1 - a) = 1$ for $a \neq 0, 1$, by writing down solutions. Conclude that $(a, b) = (a + b, -ab)$ if $a + b \neq 0$.
:::

::: exercise exr:lqfm-forms-five {level=2}
List the quadratic forms of rank $2$ over $\mathbb{F}_5$ up to equivalence. For each one find the number of $(x, y) \in \mathbb{F}_5^2$ with $Q(x, y) = c$, for each $c \in \mathbb{F}_5$.
:::

::: exercise exr:lqfm-two-squares {level=2}
Which numbers in $\mathbb{Q}_p^\times$ are a sum of two squares of $\mathbb{Q}_p$? Treat $p \equiv 1$ and $p \equiv 3$ modulo $4$, and $p = 2$.
:::

::: exercise exr:lqfm-real {level=2}
1. Find the symbol $(a, b)$ over $\mathbb{C}$ and over $\mathbb{R}$. Is @thm:lqfm-symbol true for these fields?
2. Let $Q$ be a real form with $s$ negative entries in a diagonal form. We define $\varepsilon(Q)$ by @eq:lqfm-epsilon with the symbol of $\mathbb{R}$. By part 1 the proof of @thm:lqfm-hasse-invariant holds for $\mathbb{R}$ too. Express $\varepsilon(Q)$ by $s$. For which $n$ do rank, $d$ and $\varepsilon$ decide the class over $\mathbb{R}$?
:::

::: exercise exr:lqfm-infinitely-many {level=2}
Let $K$ be an infinite field of characteristic not $2$. Let $Q$ be a nondegenerate isotropic form of rank $n \geq 2$ over $K$. We count two zeros as the same if they are multiples of each other. Show that $Q$ has exactly two zeros for $n = 2$, and infinitely many for $n \geq 3$.
:::

::: exercise exr:lqfm-ones-threes {level=2}
For which $p$ are $\langle 1, 1 \rangle$ and $\langle 3, 3 \rangle$ equivalent over $\mathbb{Q}_p$?
:::

::: exercise exr:lqfm-quaternary-three {level=2}
Find a diagonal form of rank $4$ over $\mathbb{Q}_3$ with no nontrivial zero. Prove it with congruences, and check it with $d$ and $\varepsilon$.
:::

::: exercise exr:lqfm-cancellation-integers {level=2}
Two forms over $\mathbb{Z}$ are equivalent if a matrix with entries in $\mathbb{Z}$ and determinant $\pm1$ changes one into the other.

1. Show that $2xy + z^2$ and $x^2 + y^2 - z^2$ are equivalent over $\mathbb{Z}$.
2. Show that $2xy$ and $x^2 - y^2$ are not equivalent over $\mathbb{Z}$.
3. Why does this show that @thm:lqfm-cancellation is false over $\mathbb{Z}$?
:::

::: exercise exr:lqfm-gaussian {level=3}
Let $K = \mathbb{Q}_2(i)$ with $i^2 = -1$, $\pi = 1 + i$ and $\eta = 3 + 2i$.

1. Show that $5$, $i$, $\eta$ and $\pi$ are a basis of the vector space $K^\times/K^{\times 2}$. Hint: the norm from $K$ to $\mathbb{Q}_2$ maps squares to squares.
2. Show that $(5, b) = (-1)^{v_K(b)}$ and $(a, a) = 1$ for all $a, b$.
3. Use $\pi = 1 - i^3$ and $\eta = 1 - i\pi^3$ to find $(i, \pi)$ and $(i\pi, \eta)$. Find the table of the symbol for the basis.
:::

::: exercise exr:lqfm-nine-variables {level=3}
A theorem of Chevalley and Warning [@serre1973, Chapter I] says: polynomials $f_1, \dots, f_r$ over $\mathbb{F}_q$ in $n$ variables without constant terms have a common zero other than $0$ if $\sum \deg f_i < n$. Let $Q_1$ and $Q_2$ be quadratic forms in $9$ variables over $K = \mathbb{F}_q((t))$. Show that they have a common nontrivial zero. Hint: first let the coefficients be polynomials in $t$, and look for a zero whose coordinates are polynomials of degree less than $m$.
:::

::: exercise exr:lqfm-class-count {level=3}
Let $K$ be an extension of $\mathbb{Q}_2$ of degree $d$. Find the number of classes of quadratic forms of rank $n$ over $K$ for each $n \geq 1$, and the number of all anisotropic classes of rank $n \geq 1$.
:::

::: exercise exr:lqfm-other-convention {level=3}
Let $\tilde\varepsilon(\langle a_1, \dots, a_n \rangle) = \prod_{i \leq j}(a_i, a_j)$. Show that $\tilde\varepsilon(Q) = \varepsilon(Q) \cdot (-1, d(Q))$. Write @eq:lqfm-hasse-sum and the conditions of @thm:lqfm-isotropy for $n = 2, 3, 4$ with $\tilde\varepsilon$.
:::

::: exercise exr:lqfm-even-clifford {level=4 source=lam2005}
Let $K$ be a field of characteristic not $2$, and let $Q$ and $Q'$ be forms of rank $3$ with discriminant $1$. Show that $Q \cong Q'$ if and only if the even parts $\operatorname{Cl}^0(Q)$ and $\operatorname{Cl}^0(Q')$ of the Clifford algebras are isomorphic (@exr:talg-even-clifford).
:::

::: exercise exr:lqfm-compute-random {level=2 compute=true}
Choose $1000$ forms $\langle a, b, c \rangle$ whose entries are random whole numbers from $-1000$ to $1000$ without $0$. Find the class of each form over $\mathbb{Q}_2$, and count how often each class occurs. How many of the forms are isotropic? Explain the shares that you expect.
:::

::: exercise exr:lqfm-lean-three-squares {level=2 lean=true}
Prove in Lean that $\langle 1, 1, 1 \rangle$ has no nontrivial zero over $\mathbb{Q}_2$. Divide by the coordinate with the largest absolute value, and look at the residues modulo $4$ with the map `PadicInt.toZModPow 2`.

```lean
import Mathlib.NumberTheory.Padics.RingHoms

example (x y z : ℚ_[2]) (h : x ^ 2 + y ^ 2 + z ^ 2 = 0) :
    x = 0 ∧ y = 0 ∧ z = 0 := by
  sorry
```
:::

::: lean exr:lqfm-lean-three-squares
:::

## Talk about it

- Three people decide if $\langle 1, 2, 5, 10 \rangle$ has a zero over $\mathbb{Q}_5$. One uses congruences, one uses $d$ and $\varepsilon$, and one uses quaternions. What does each of them write down? Who can also answer for $\mathbb{Q}_2$?
- Over a finite field one number and the rank decide the class of a form. Over $\mathbb{Q}_p$ we need two, and over $\mathbb{R}$ the signature. What would you expect over $\mathbb{Q}$?
- Look at the row of $5$ in @fig:lqfm-table for $\mathbb{Q}_2$ and at the line of $\mathbb{Q}_2(\sqrt5)$ in @fig:lqfm-norms. Which property of the field do both show?
- A friend finds $x$ with $x_1^2 + x_2^2 + x_3^2 \equiv 0 \pmod{2^{20}}$ and says that the form is isotropic over $\mathbb{Q}_2$. Which question do you ask?
- *Teach it.* Explain in five minutes why $x^2 + y^2 = 3z^2$ has no zero over $\mathbb{Q}_2$ and $\mathbb{Q}_3$, first with congruences and then with the symbol. Let your listener do $x^2 + y^2 = 7z^2$.
- Project: extend the program to the field $\mathbb{Q}_2(i)$ with the table of @exr:lqfm-gaussian. How do you find the exponents of a number in this basis from finitely many digits?
