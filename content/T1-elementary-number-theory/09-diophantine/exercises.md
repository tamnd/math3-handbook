---
title: Exercises
---

::: exercise exr:dio-factor {level=1}
Find all solutions of $x^2 - y^2 = 45$ in positive integers. Then find all solutions of $xy = 2x + 3y$ in positive integers.
:::

::: exercise exr:dio-leg {level=1}
Find all Pythagorean triples with a leg equal to 12. Then find all primitive triples with a leg equal to 15.
:::

::: exercise exr:dio-4n3 {level=1}
Show that $x^2 + y^2 = 4n + 3$ has no integer solution. Then show that $x^2 + y^2 + z^2 = 8n + 7$ has no integer solution.
:::

::: exercise exr:dio-cubes-mod-9 {level=1}
Show that $x^3 + y^3 + z^3 = 9n \pm 4$ has no integer solution.
:::

::: exercise exr:dio-hyp-leg {level=2}
Find all primitive triples $(a, b, c)$, with $b$ even, in which $c - b = 1$. Then find all Pythagorean triples in which $c - a = 2$, and decide which of them are primitive.
:::

::: exercise exr:dio-sum-cube {level=2}
Show that $x^2 + y^2 = z^3$ has infinitely many solutions in positive integers with $\gcd(x, y) = 1$. Hint: expand $(a + bi)^3$.
:::

::: exercise exr:dio-ellipse-points {level=2}
Find all rational points of the ellipse $x^2 + 3y^2 = 1$ by the method of @prop:dio-conic-line. Which point corresponds to $t = 1$?
:::

::: exercise exr:dio-congruent {level=2}
Check that the triangles of @fig:dio-right-triangle have the stated hypotenuses and areas. Show that $n$ and $nk^2$ are both congruent or both not. Then explain why 1, 4 and 9 are not congruent numbers.
:::

::: exercise exr:dio-legendre-apply {level=2}
Use @thm:dio-legendre to decide which of $x^2 + y^2 = 13z^2$, $x^2 + y^2 = 7z^2$ and $x^2 + 2y^2 = 11z^2$ have a nonzero solution. Find a solution where one exists.
:::

::: exercise exr:dio-rational-slope {level=2}
Use the lines through $(-1, 0)$ to find all rational points of $x^2 - 2y^2 = 1$. Show that $t = p/q$ with $q^2 - 2p^2 = \pm 1$ gives an integer point, and find the points for $t = 2/3$ and $t = 5/7$.
:::

::: exercise exr:dio-three-z {level=3}
Prove by descent, without @thm:dio-legendre, that $x^2 + y^2 = 3z^2$ has no solution in integers other than $(0, 0, 0)$.
:::

::: exercise exr:dio-cube-plus-one {level=3}
Use the unique factorization of $\mathbb{Z}[i]$ (@sec:sqs-gaussian) to show that $y^2 = x^3 - 1$ has the single integer solution $(1, 0)$. This is the case $m = 3$ of Lebesgue's theorem.
:::

::: exercise exr:dio-berggren {level=3}
Let $(a, b, c)$ be a primitive triple with $a$ odd, other than $(3, 4, 5)$. Put $a' = a + 2b - 2c$, $b' = 2a + b - 2c$ and $c' = 3c - 2a - 2b$.

1. Show that $A(a, b, c) = B(a, -b, c)$ and $C(a, b, c) = B(-a, b, c)$, and that $B(a', b', c') = (a, b, c)$.
2. Show that $a'^2 + b'^2 = c'^2$ and $0 < c' < c$.
3. Show that $a'$ is odd, that $b' \neq 0$, and that $a'$ and $b'$ are not both negative.
4. Conclude that every primitive triple with $a$ odd appears in the tree exactly once.
:::

::: exercise exr:dio-sqrt-minus-two {level=3}
Prove division with remainder in $\mathbb{Z}[\sqrt{-2}]$ with $N(\rho) \leq \frac34 N(\beta)$. Then prove Euclid's lemma and unique factorization in $\mathbb{Z}[\sqrt{-2}]$, and that a product of two coprime elements is a cube only if each is a cube up to sign.
:::

::: exercise exr:dio-catalan {level=4 source=mihailescu2004}
State Catalan's conjecture in the form proved by Mihăilescu. Explain how the case where one exponent is 2 reduces to equations like those of @sec:dio-cubic, and describe the main tool of Mihăilescu's proof.
:::

::: exercise exr:dio-wiles {level=4 source=wiles1995}
State the main theorem of Wiles's paper on semistable elliptic curves. Explain how it implies Fermat's last theorem through the curve of Frey, and what the paper of Taylor and Wiles contributes.
:::

::: exercise exr:dio-mordell-table {level=2 compute=true}
Use `Search` to list the integer points of $y^2 = x^3 + k$ for $0 < |k| \leq 50$ and $|x| \leq 10^4$. For how many $k$ is the list empty? Which $k$ has the most points, and which has the point with the largest $x$?
:::
