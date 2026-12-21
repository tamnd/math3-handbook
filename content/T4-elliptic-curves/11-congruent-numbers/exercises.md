---
title: Exercises
---

::: exercise exr:cnum-area-six {level=1}
The point $(12, 36)$ lies on $E_6 : y^2 = x^3 - 36x$. Find its triple by @eq:cnum-to-triangle, and check that it is a triangle of area 6. Then map the triple back by @eq:cnum-to-point.
:::

::: exercise exr:cnum-four {level=1}
Is 4 a congruent number? Answer in two ways: by scaling a triangle, and by an isomorphism between $E_4$ and $E_1$.
:::

::: exercise exr:cnum-tunnell-one {level=1}
Compute Tunnell's counts $A(1)$ and $B(1)$, and $C(1)$ and $D(1)$, by hand. What do they say about the numbers 1 and 2?
:::

::: exercise exr:cnum-lean {level=1 lean=true}
Prove in Lean that $(-3, 9)$ lies on $y^2 = x^3 - 36x$. First prove the identity $9^2 = (-3)^3 - 36 \cdot (-3)$ in $\mathbb{Q}$ by `norm_num`. Then define `E6 : WeierstrassCurve ℚ := ⟨0, 0, 0, -36, 0⟩` and prove `E6.toAffine.Equation (-3) 9`, using `WeierstrassCurve.Affine.equation_iff` and `norm_num`.
:::

::: exercise exr:cnum-thirty-four {level=1}
Check that $(-2, 48)$ lies on $E_{34}$. Find the triangle of area 34 that it gives, and check its area and its hypotenuse.
:::

::: exercise exr:cnum-area-seven {level=2}
The point $(25, 120)$ lies on $E_7$. Find its triangle, and compare it with @fig:cnum-opening. Then find the point of the triple $(35/12, 24/5, 337/60)$, with the legs in this order, and compare it with the output of @alg:cnum-search in @sec:cnum-torsion.
:::

::: exercise exr:cnum-counts-five-eleven {level=2}
Compute $A(5)$, $B(5)$, $A(11)$ and $B(11)$ by hand, listing the solutions. Decide what @thm:cnum-tunnell says about 5 and 11.
:::

::: exercise exr:cnum-progression {level=2}
Show that $n$ is a congruent number if and only if there is a rational $r$ such that $r^2 - n$, $r^2$ and $r^2 + n$ are all squares of rationals. Use it to find three squares with common difference 6 and three with common difference 7.
:::

::: exercise exr:cnum-torsion-five {level=2}
(a) List the points of $\tilde{E}_5(\mathbb{F}_3)$, and deduce $E_5(\mathbb{Q})_{\mathrm{tors}}$ from @thm:tors-reduction-injective without Dirichlet's theorem. (b) Deduce that $P = (-4, 6)$ has infinite order. (c) Compute $2P$ and its triangle, and check that the area is 5.
:::

::: exercise exr:cnum-twist-five {level=2}
Count the points of $E_n$ over $\mathbb{F}_5$ for $n = 1, 2, 3, 4$ by listing them. Compare with @eq:cnum-twist-count, using $5 = 1^2 + 2^2$.
:::

::: exercise exr:cnum-scaling {level=2}
Let $k \geq 1$ be an integer. Show that the isomorphism $(x, y) \mapsto (k^2x, k^3y)$ from $E_n$ to $E_{nk^2}$ sends the point of a triple $(a, b, c) \in \mathcal{T}_n$ to the point of $(ka, kb, kc) \in \mathcal{T}_{nk^2}$. Check it on $(3, 4, 5)$ with $k = 2$.
:::

::: exercise exr:cnum-compute {level=2 compute=true}
(a) With `Counts` of `examples/T4/congruent`, list the squarefree $n < 1000$ where the criterion of @thm:cnum-tunnell fails, and count them in each class modulo 8. (b) Check the result for $n \leq 50$ against the 2-descent of Chapter 5: which $n$ have Selmer rank $s = 0$, and which number fails the criterion although $s > 0$? (c) For which $n < 1000$ with $n \equiv 1, 2, 3 \pmod 8$ does the criterion hold?
:::

::: exercise exr:cnum-triangles-points-proof {level=3}
This exercise gives a second proof of @thm:cnum-triangles-points through the rational points of the circle (@prop:dio-rational-circle). Let $(a, b, c) \in \mathcal{T}_n$ and put $t = (c - a)/b$. (a) Show that $a/c = (1 - t^2)/(1 + t^2)$ and $b/c = 2t/(1 + t^2)$, the point of the circle with parameter $t$. (b) Write $ab = 2n$ in terms of $t$ and $c$, and deduce that $x = n/t$ and $y = n^2(1 + t^2)/(t^2c)$ satisfy $y^2 = x^3 - n^2x$. (c) Show that this is the point of @eq:cnum-to-point. (d) Reverse the steps to find the inverse map.
:::

::: exercise exr:cnum-torsion-proof {level=3}
This exercise gives a second proof of @thm:cnum-torsion through Mazur's theorem (@thm:tors-mazur). (a) Show that if $E_n(\mathbb{Q})_{\mathrm{tors}}$ has order greater than 4, then $E_n$ has a rational point of order 3 or of order 4. (b) Show that a point $P$ with $2P = (n, 0)$ has $x^2 - 2nx - n^2 = 0$, and that $2P = (0, 0)$ and $2P = (-n, 0)$ are impossible. (c) Use the division polynomial @eq:tors-psi3 to show that no rational $x$ is the $x$-coordinate of a point of order 3. (d) Conclude.
:::

::: exercise exr:cnum-twist-count-proof {level=3}
This exercise gives a second proof of @prop:cnum-twist-count without character sums. Let $p$ be an odd prime with $p \nmid n$, and $f(x) = x^3 - x$. (a) If $n \equiv m^2 \pmod p$, show that $E_n$ and $E_1$ are isomorphic over $\mathbb{F}_p$. (b) If $n$ is not a square modulo $p$, show that for each $x \in \mathbb{F}_p$ the equations $y^2 = f(x)$ and $ny^2 = f(x)$ have 2 solutions in all. (c) Deduce $\#E_1(\mathbb{F}_p) + \#E_n(\mathbb{F}_p) = 2p + 2$ in case (b), and conclude.
:::

::: exercise exr:cnum-congruent-rank-proof {level=3}
(a) Use @thm:cnum-torsion to give a second proof that a congruent number $n$ gives a curve $E_n$ of positive rank. (b) The proof of @thm:cnum-congruent-rank in @sec:cnum-curve assumed $n$ squarefree. Find the step that fails for $n = 24$ and the triangle $(6, 8, 10)$, and explain why the reduction to squarefree $n$ repairs it.
:::

::: exercise exr:cnum-fermat1670 {level=4 source=fermat1670}
Fermat's note on Diophantus VI.26 proves that the area of a right triangle with integer sides is never a square [@fermat1670]. (a) Show that a solution of $X^4 - Y^4 = Z^2$ in nonzero integers gives the point $(X^2/Y^2, XZ/Y^3)$ of $E_1$. (b) Show that a triangle of area 1 gives such a solution, through @eq:cnum-to-point and @thm:cnum-triangles-points. (c) Read the note, in a translation if needed, and say which step of his descent matches the halving of a point of $E_1$ in Section 11.2.
:::

::: exercise exr:cnum-tunnell1983 {level=4 source=tunnell1983}
Tunnell's proof uses two modular forms of weight $3/2$ [@tunnell1983]. One of them is the product
$$ g = q \prod_{k \geq 1} (1 - q^{8k})(1 - q^{16k}) \sum_{m \in \mathbb{Z}} q^{2m^2} = \sum_{n \geq 1} g_n q^n . $$
(a) Compute $g_n$ for odd $n < 40$ from the product, and check that $A(n) - 2B(n) = -2g_n$. (b) Replace $q^{2m^2}$ by $q^{4m^2}$, and find the relation with $C(n) - 2D(n)$ for odd $n$. (c) Read the statement of Tunnell's main theorem, and match its parts to the parts of @thm:cnum-tunnell.
:::

## Talk about it

1. Why does the map of @eq:cnum-to-point need $c \neq a$, and why does that never fail for a triple of $\mathcal{T}_n$?
2. @prop:cnum-tunnell-table proves the list up to 50 without any conjecture. Which part of the proof becomes hard for a large $n$ that passes the criterion, and why?
3. Teach it: explain with @fig:cnum-ellipsoid why Tunnell's counts are finite and how a computer finds them.
4. Project: find a point on $E_{53}$ or $E_{79}$. The search of @alg:cnum-search with a larger bound, or a search over the curves $ny^2 = x^3 - x$ written as quartics, are two ways to start.
