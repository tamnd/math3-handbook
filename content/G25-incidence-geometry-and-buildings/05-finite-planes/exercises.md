---
title: Exercises
---

::: exercise exr:fnpl-det-three {level=1}
Use @prop:fnpl-matrix to compute $|\det A|$ for the incidence matrix $A$ of the plane of order $3$ and of the plane of order $4$. Which primes divide each number?
:::

::: exercise exr:fnpl-excluded-sixty {level=1}
1. List the orders $n \le 60$ that @thm:fnpl-bruck-ryser excludes.
2. List the orders $n \le 60$ that are not prime powers and that the theorem does not exclude. For which of them does this chapter give the answer?
:::

::: exercise exr:fnpl-four-squares {level=1}
1. Write $7$, $23$ and $2026$ as sums of four squares of integers.
2. Show that $7$ and $23$ are not sums of three squares. Use the squares modulo $8$.
:::

::: exercise exr:fnpl-difference-31 {level=1}
Let $D = \{1, 5, 11, 24, 25, 27\}$ in $\mathbb{Z}/31$.

1. Show that $D$ is a planar difference set. What is its order?
2. Compute $5 D$, and find $s$ with $5 D = D + s$, as in @thm:fnpl-multiplier.
:::

::: exercise exr:fnpl-nucleus-four {level=1}
Take the conic $C_0 = \{ [x : y : z] : y^2 = x z \}$ in $\mathbf{P}^2(\mathbb{F}_4)$, where $\mathbb{F}_4 = \{0, 1, \omega, \omega^2\}$ with $\omega^2 = \omega + 1$.

1. List its five points.
2. Find the tangent at each point with @eq:fnpl-conic-tangent, and find the nucleus.
3. Which hyperoval contains $C_0$?
:::

::: exercise exr:fnpl-frobenius-fixed {level=2}
Let $\phi$ be the map $[x_1 : x_2 : x_3] \mapsto [x_1^2 : x_2^2 : x_3^2]$ of $\mathbf{P}^2(\mathbb{F}_4)$.

1. Show that $\phi$ is a collineation.
2. Find the points and the lines that $\phi$ fixes, and compare the numbers with @cor:fnpl-orbits.
3. Show that the fixed points and the fixed lines form a subplane of order $2$.
:::

::: exercise exr:fnpl-cyclic-six {level=2}
Suppose that there is a planar difference set $D$ of order $6$ modulo $43$.

1. Compute the order of $2$ modulo $43$ by hand. Hint: compute $2^7$.
2. Find the sizes of the orbits of $i \mapsto 2 i$ on $\mathbb{Z}/43$.
3. Use @thm:fnpl-multiplier to show that $D$ does not exist.
:::

::: exercise exr:fnpl-rank-coprime {level=2}
Let $\Pi$ be a projective plane of order $n$ with the incidence matrix $A$, and let $v = n^2 + n + 1$. Let $p$ be a prime.

1. If $p$ does not divide $n (n + 1)$, show that the rank of $A$ over $\mathbb{F}_p$ is $v$.
2. If $p$ divides $n + 1$, show that the rank of $A$ over $\mathbb{F}_p$ is $v - 1 = n (n + 1)$.
3. Use part 2 to find the rank of the matrix of $\mathbf{P}^2(\mathbb{F}_2)$ over $\mathbb{F}_3$, and the rank of the matrix of $\mathbf{P}^2(\mathbb{F}_3)$ over $\mathbb{F}_2$.
:::

::: exercise exr:fnpl-conic-seven {level=2}
In $\mathbf{P}^2(\mathbb{F}_7)$ take the five points
$$ [1 : 0 : 0], \quad [0 : 1 : 0], \quad [0 : 0 : 1], \quad [1 : 1 : 1], \quad [1 : 2 : 3] . $$

1. Show that no three of them are on a line.
2. Find the conic through them. Write its equation as $a x^2 + b y^2 + c z^2 + d x y + e x z + f y z = 0$.
3. List all points of this conic.
:::

::: exercise exr:fnpl-polarity-odd {level=2}
Let $\pi$ be a polarity of a plane of order $n$. A line $L$ is absolute if $\pi(L) \in L$.

1. Show that an absolute line contains exactly one absolute point.
2. Let $L$ be a line that is not absolute. For a point $X \in L$ let $f(X) = L \cap \pi(X)$. Show that $f$ is a map from $L$ to $L$ with $f(f(X)) = X$, and that its fixed points are the absolute points on $L$.
3. Now let $n$ be odd, and let $\pi$ have exactly $n + 1$ absolute points. Show that they form an oval.
:::

::: exercise exr:fnpl-polarity-even {level=2}
Let $\pi$ be a polarity of a plane of order $n$, where $n$ is even, and let $\pi$ have exactly $n + 1$ absolute points. Use parts 1 and 2 of @exr:fnpl-polarity-odd.

1. Show that each line contains at least one absolute point.
2. Let $a_i$ be the number of lines with exactly $i$ absolute points. Compute $\sum_i a_i$, $\sum_i i a_i$ and $\sum_i i (i - 1) a_i$.
3. Show that the absolute points form a line. Hint: compute $\sum_i (i - 1)(n + 1 - i) a_i$.
:::

::: exercise exr:fnpl-ovals-five {level=2 compute=true}
1. Show that each set of five points of $\mathbf{P}^2(\mathbb{F}_5)$ with no three on a line is on exactly one conic. Count these sets of five points, and find the number of conics.
2. Count the ovals of $\mathbf{P}^2(\mathbb{F}_5)$ with the program, and compare. What does @thm:fnpl-segre say about the two numbers?
:::

::: exercise exr:fnpl-lean-six {level=2 lean=true}
The proof of @ex:fnpl-br-six needs that $6$ is not a sum of two squares of rational numbers. Prove this in Lean. First show that $x^2 + y^2 = 6 z^2$ in integers forces $z = 0$. If $3$ divides $x^2 + y^2$, then $3$ divides $x$ and $y$, and then $3$ divides $z$. So you can use induction on $|z|$.

```lean
import Mathlib

theorem six_sq (x y z : ℤ) (h : x ^ 2 + y ^ 2 = 6 * z ^ 2) : z = 0 := by
  sorry

theorem six_not_sum_two_sq (a b : ℚ) : a ^ 2 + b ^ 2 ≠ 6 := by
  sorry
```

For the second theorem, write $a$ and $b$ with the denominators `a.den` and `b.den`. The lemma `Rat.num_div_den` says that `a.num / a.den` is equal to $a$.
:::

::: exercise exr:fnpl-blocking {level=3}
A blocking set of a projective plane of order $n$ is a set $B$ of points that meets every line. Let $B$ be a blocking set that contains no line, and let $|B| = n + k$.

1. Show that each line meets $B$ in at most $k$ points.
2. Show that $k \ge 1 + \sqrt{n}$, so $|B| \ge n + \sqrt{n} + 1$.
3. Let $n = q^2$. Show that the points of a subplane $\mathbf{P}^2(\mathbb{F}_q)$ of $\mathbf{P}^2(\mathbb{F}_{q^2})$ form a blocking set with $n + \sqrt{n} + 1$ points that contains no line.
:::

::: exercise exr:fnpl-unital {level=3}
Let $q = s^2$, and let $\pi$ be the polarity of $\mathbf{P}^2(\mathbb{F}_q)$ that maps the point $[x]$ to the line with the coordinates $(x_1^s, x_2^s, x_3^s)$, as in @ex:fnpl-absolute-counts.

1. Show that $[x]$ is absolute if and only if $x_1^{s + 1} + x_2^{s + 1} + x_3^{s + 1} = 0$.
2. Show that $N(t) = t^{s + 1}$ maps $\mathbb{F}_q$ to $\mathbb{F}_s$, and that each $c \ne 0$ in $\mathbb{F}_s$ is $N(t)$ for exactly $s + 1$ elements $t$.
3. Show that $\pi$ has exactly $s^3 + 1$ absolute points.
:::

::: exercise exr:fnpl-cyclic-twelve {level=3 compute=true}
Show that there is no cyclic plane of order $12$, $14$ or $15$. For each order $n$ and each prime $p$ that divides $n$, compute the sizes of the orbits of $i \mapsto p i$ on $\mathbb{Z}/(n^2 + n + 1)$, by hand or with the program. Which of these orders does @thm:fnpl-bruck-ryser already exclude?
:::

::: exercise exr:fnpl-order-three {level=3}
Let $\Pi$ be a projective plane of order $3$.

1. Count the ordered quadruples $(A, B, C, D)$ of points of $\Pi$ with no three on a line.
2. Use the proof of @thm:fnpl-small to show that for two such quadruples there is exactly one collineation that maps the first to the second.
3. Find the order of the collineation group of $\Pi$, and compare it with the order of $\mathrm{PGL}_3(\mathbb{F}_3)$.
:::

## Talk about it

- The theorem of Bruck and Ryser uses only the matrix equation $A^{\mathsf T} A = n I + J$. Which property of a plane does it forget? Find a property of planes that this equation cannot see.
- The search for the plane of order $10$ ended with a computer proof, and later with certificates that another program can check. What would make you trust such a proof? Compare with a proof on paper that is $200$ pages long.
- For odd $q$ each oval of $\mathbf{P}^2(\mathbb{F}_q)$ is a conic, but from $q = 8$ on there are other ovals (@prop:fnpl-pointed-conic). A plane that is not $\mathbf{P}^2(\mathbb{F}_q)$ has no conics. Which notion is the better one for such a plane, and why?
- *Teach it.* Draw the circle of @fig:fnpl-singer with the set $\{0, 1, 3, 9\}$ on transparent paper. Turn it step by step over a second copy, and let your listeners count the common points at each step.
- Project: Write a program that looks for a projective plane of order $6$ line by line, with a search that goes back when a line fails. Count the partial planes at each depth, and compare the effort with the one for the order $5$.
