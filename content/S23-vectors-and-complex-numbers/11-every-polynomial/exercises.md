---
title: Exercises
---

::: exercise exr:fta-degree {level=1}
Give the degree, the leading coefficient and the constant term of each polynomial.

(a) $3z^4 - iz + 2$ (b) $(z - i)^3$ (c) $(1 + i)z^2 - (1 + i)z^2 + 5z - 1$ (d) $(2z + i)(iz - 1)$
:::

::: exercise exr:fta-is-root {level=1}
Decide whether the number is a root of the polynomial.

(a) $i$ and $z^3 - z^2 + z - 1$ (b) $1 + i$ and $z^2 - 2z + 2$ (c) $-1 + i$ and $z^2 + 2z - 2$ (d) $2i$ and $z^4 - 16$
:::

::: exercise exr:fta-factor {level=1}
Write each polynomial as a product of factors of degree $1$.

(a) $z^2 + 9$ (b) $z^2 - 4z + 5$ (c) $z^4 - 16$ (d) $z^3 + z^2 + z + 1$
:::

::: exercise exr:fta-conjugate-given {level=1}
The number $1 + 2i$ is a root of $z^3 - 3z^2 + 7z - 5$. Without a computation, name a second root. Then find the third root with the sum of the roots.
:::

::: exercise exr:fta-sum-product {level=1}
Give the sum and the product of the roots of each polynomial.

(a) $z^2 - (3 + i)z + 4$ (b) $2z^3 - 4z^2 + iz + 6$ (c) $z^5 - 1$
:::

::: exercise exr:fta-build-roots {level=2}
Find a polynomial with the leading coefficient $1$ and the given roots, and multiply it out.

(a) $2$, $i$ and $-i$ (b) $i$ and $2 + i$ (c) the smallest degree, real coefficients, and the roots $3i$ and $1$
:::

::: exercise exr:fta-multiplicity {level=2}
Show that $1$ is a root of $z^3 - 3z + 2$, and write the polynomial as a product of factors of degree $1$. Give the multiplicity of each root, and check that the sum of the roots, counted with multiplicity, is $0$.
:::

::: exercise exr:fta-real-sixth {level=2}
Write $x^6 - 1$ as a product of real factors of degree $1$ and $2$, as in @cor:fta-real-factors. Use the sixth roots of unity.
:::

::: exercise exr:fta-odd {level=2}
(a) Give a polynomial of degree $4$ with real coefficients and no real root.

(b) Explain why a polynomial of degree $5$ with real coefficients has $1$, $3$ or $5$ real roots, counted with multiplicity.
:::

::: exercise exr:fta-symmetric {level=2}
Let $z_1, z_2, z_3$ be the roots of $z^3 - 2z^2 + 3z - 4$. Compute $z_1 + z_2 + z_3$, $z_1 z_2 + z_1 z_3 + z_2 z_3$, $z_1 z_2 z_3$ and $z_1^2 + z_2^2 + z_3^2$. Why does the last answer show that not all roots are real?
:::

::: exercise exr:fta-two-circles {level=2}
Let $p(z) = z^2 + 2$. Use @lem:fta-small and @lem:fta-large to find the winding numbers of the images of $|z| = 1$ and of $|z| = 3$. Compare with the roots of $p$.
:::

::: exercise exr:fta-unity-vieta {level=2}
Let $\omega = \cos\frac{2\pi}{5} + i\sin\frac{2\pi}{5}$. Use @thm:fta-vieta for $z^5 - 1$ to compute $\sum_{0 \le j < k \le 4} \omega^j \omega^k$, the sum of the products of two different fifth roots of unity.
:::

::: exercise exr:fta-diagonals {level=3}
Let $n \ge 2$, and let $1, \omega, \dots, \omega^{n - 1}$ be the $n$-th roots of unity, the vertices of a regular polygon in the unit circle. Prove that the product of the distances from the vertex $1$ to the other $n - 1$ vertices is $n$:
$$ |1 - \omega|\,|1 - \omega^2| \cdots |1 - \omega^{n - 1}| = n. $$
:::

::: exercise exr:fta-equal {level=3}
Let $p$ and $q$ be polynomials of degree at most $n$, and suppose that $p(c) = q(c)$ for $n + 1$ different complex numbers $c$. Prove that $p$ and $q$ have the same coefficients.
:::

::: exercise exr:fta-root-bound {level=3}
Let $p$ have degree $n \ge 1$, and let $M = |a_0| + \dots + |a_{n - 1}|$. Prove that every root $c$ of $p$ has $|c| \le \max\left(1, \frac{M}{|a_n|}\right)$. Apply it to $z^3 - z + 1$, and compare with the roots.
:::

::: exercise exr:fta-cubes {level=3}
Let $z_1, z_2, z_3$ be the roots of $z^3 - z + 1$. Compute $z_1^3 + z_2^3 + z_3^3$ and $\frac{1}{z_1} + \frac{1}{z_2} + \frac{1}{z_3}$ without finding the roots.
:::

::: exercise exr:fta-real-roots-pair {level=3}
A polynomial $p$ has real coefficients, and $c$ is a root of $p$ of multiplicity $2$ that is not real. Prove that $p$ has degree at least $4$, and that $(z^2 - 2\operatorname{Re} c\; z + |c|^2)^2$ is a factor of $p$.
:::

::: exercise exr:fta-min-modulus {level=4 source=fefferman1967}
This exercise gives the idea of another proof of @thm:fta-fundamental, which goes back to d'Alembert and Argand. Let $p$ have degree $n \ge 1$, and let $p(c) \ne 0$. Prove that there is a number $z$ with $|p(z)| < |p(c)|$. So $|p|$ can have a smallest value only at a root.
:::

::: exercise exr:fta-real-enough {level=4 source=fine1997}
For a polynomial $p$ with complex coefficients, let $\overline{p}$ be the polynomial whose coefficients are the conjugates of those of $p$. Prove that $p\,\overline{p}$ has real coefficients. Deduce: if every polynomial of degree at least $1$ with real coefficients has a complex root, then every polynomial of degree at least $1$ with complex coefficients has a complex root.
:::

## Talk about it

1. A friend says: "The equation $z^2 = i$ needs a new number, as $x^2 = -1$ needed $i$." What does the fundamental theorem of algebra answer?
2. The theorem says that a root exists, but it does not give a formula for it. Is a statement of this kind useful? How would you find the roots of $z^5 + z + 1$ to four digits?
3. Explain the dog on the leash of @fig:fta-leash to a friend. Why can the dog not pass the tree?
4. Project: with a computer, draw the images of $|z| = r$ under $z^4 - 2z + 2$ for many values of $r$. For which $r$ does the winding number change, and what are the moduli of the roots?
