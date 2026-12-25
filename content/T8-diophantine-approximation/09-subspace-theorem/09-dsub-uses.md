---
title: Uses
---

@fig:dsub-uses shows the results of this section and the chapters that use the theorem.

::: figure fig:dsub-uses {fig=t8-dsub-uses width=0.9}
The results that rest on the subspace theorem. Solid boxes rest on the case $n = 3$, which this chapter proves, and dashed boxes on the stated parts.
:::

## Norm forms

Let $K = \mathbb{Q}(\alpha, \beta)$ be a number field of degree $d$ with $1, \alpha, \beta$ linearly independent over $\mathbb{Q}$. Let $\sigma_1, \dots, \sigma_d$ be the embeddings of $K$ into $\mathbb{C}$, $L(x) = x_1 + \alpha x_2 + \beta x_3$, and $L^{(j)}(x) = x_1 + \sigma_j(\alpha)x_2 + \sigma_j(\beta)x_3$. The *norm form* is
$$ N(x) = L^{(1)}(x)\cdots L^{(d)}(x) = N_{K/\mathbb{Q}}(L(x)) , $$
a form with rational coefficients. A **[[norm-form-equation|norm form equation]]** is $N(x) = m$ with $m \in \mathbb{Q}$, $m \neq 0$, for $x \in \mathbb{Z}^3$. Since $L$ is injective on $\mathbb{Q}^3$, $N(x) \neq 0$ for $x \neq 0$.

::: corollary cor:dsub-norm-form (Norm form equations in three variables) {lean="none: rests on the subspace theorem, which is not in Mathlib"}
Let $d \geq 4$, and assume that any three of the forms $L^{(j)}$ are linearly independent. Then the solutions of $N(x) = m$ lie in finitely many planes. If $d \geq 5$, they are finitely many. If $d = 4$, all but finitely many of them lie in finitely many planes on each of which $N$ is a constant times the square of a binary quadratic form.
:::

::: proof
*Planes.* There is $c > 0$ such that any three of the forms satisfy $\max(\lvert L^{(i)}(x)\rvert, \lvert L^{(j)}(x)\rvert, \lvert L^{(k)}(x)\rvert) \geq c\lvert x\rvert$. Let $x$ be a solution, and let $L^{(i)}, L^{(j)}, L^{(k)}$ be the three forms with the smallest values at $x$. All other values are at least $c\lvert x\rvert$, so
$$ \lvert L^{(i)}(x)L^{(j)}(x)L^{(k)}(x)\rvert \leq \lvert m\rvert(c\lvert x\rvert)^{3-d} < \lvert x\rvert^{-1/2} $$
for large $\lvert x\rvert$. For each of the finitely many triples, @thm:dsub-three, with @rem:dsub-complex, puts these $x$ in finitely many proper subspaces. Each of them lies in a plane.

*Lines.* On a line $\mathbb{Q}t$ with a primitive $t$, $N(kt) = k^dN(t)$, so at most two integers $k$ give a solution.

*A plane.* Let $T$ be a plane, $t_1, t_2$ a basis of the lattice $T \cap \mathbb{Z}^3$, and $\gamma = L(t_2)/L(t_1) \in K$. Then $L(at_1 + bt_2) = L(t_1)(a + b\gamma)$, and $\gamma \notin \mathbb{Q}$. Let $e = [K : \mathbb{Q}(\gamma)]$ and $f = d/e$. On $T$ the form $L^{(j)}$ is $\sigma_j(L(t_1))(a + b\sigma_j(\gamma))$. Two of these restrictions are proportional exactly when the $\sigma_j(\gamma)$ agree, and each value $\sigma_j(\gamma)$ occurs for $e$ indices $j$. Three proportional restrictions would come from three dependent forms, since the forms that vanish on $T$ make a space of dimension $1$. So $e \leq 2$, and
$$ N(at_1 + bt_2) = N(L(t_1))\,g(a, b)^e , \qquad g(a, b) = N_{\mathbb{Q}(\gamma)/\mathbb{Q}}(a + b\gamma) , $$
with a binary form $g$ of degree $f$, the product of $f$ forms that are pairwise not proportional.

If $f \geq 3$, the method of the first step works in $T$. The maximum of any two of these $f$ forms is at least $c'\lvert(a, b)\rvert$, and $g(a, b)$ takes at most two values. So the smallest form is at most $C\lvert(a, b)\rvert^{1-f}$, and its product with any other form is less than $\lvert(a, b)\rvert^{-1/2}$ for large $\lvert(a, b)\rvert$. By @prop:dsub-two, with @rem:dsub-complex, the solutions in $T$ lie on finitely many lines, so they are finitely many.

If $d \geq 5$, then $f \geq 3$ in all cases: $d = 5$ forces $e = 1$, and $d \geq 6$ gives $f \geq d/2 \geq 3$. If $d = 4$, the planes with $e = 1$ hold finitely many solutions, and on the others $f = 2$ and $N = N(L(t_1))g^2$.
:::

For $L = x + y\sqrt2 + z\sqrt3$ the four forms $x \pm \sqrt2\,y \pm \sqrt3\,z$ satisfy the hypothesis: each triple has determinant $\pm4\sqrt6$. On $z = 0$ we have $\gamma = \sqrt2$, $e = 2$ and $N = (x^2 - 2y^2)^2$. So $N = 1$ at $(3, 2, 0)$, $(17, 12, 0)$ and at all solutions of Pell's equation. The planes $y = 0$ and $x = 0$ behave in the same way, with the points $(2, 0, 1)$ and $(0, 1, 1)$.

::: example ex:dsub-cube-root (Degree three)
Let $\theta = \sqrt[3]2$ and $L = x + \theta y + \theta^2z$, so $d = 3$ and the corollary does not apply. The norm form is $x^3 + 2y^3 + 4z^3 - 6xyz$, and it is $1$ at $(1, 1, 1)$. So $\varepsilon = 1 + \theta + \theta^2$ is a unit, and its powers give the solutions $(5, 4, 3)$, $(19, 15, 12)$, $(73, 58, 46)$, $\dots$ of $N(x) = 1$. They lie in no finite set of planes. Indeed, the other two conjugates of $\varepsilon$ have absolute value $\varepsilon^{-1/2} < 1$. So for $a \in \mathbb{Z}^3$, $a \neq 0$, the value $a \cdot x$ at the point of $\varepsilon^k$ is $\varepsilon^k(\frac{a_1}3 + \frac{a_2\theta^2}6 + \frac{a_3\theta}6) + O(1)$, with a bracket that is not $0$, and it is $0$ for finitely many $k$ only.
:::

## Digits of algebraic numbers

Let $b \geq 2$ and $0 < \xi < 1$ with the base-$b$ digits $0.a_1a_2a_3\ldots$. Let $p(n)$ be the number of different blocks $a_{k+1}\cdots a_{k+n}$ of length $n$. A rational number has a bounded $p(n)$. It is believed that $p(n) = b^n$ for every irrational algebraic $\xi$, but on 2026-12-25, in the refereed literature that we know, this is proved for no such number.

::: theorem thm:dsub-adamczewski-bugeaud (Adamczewski and Bugeaud) {lean="none: rests on the p-adic subspace theorem, which is not in Mathlib"}
If $\xi$ is algebraic and irrational, then $p(n)/n \to \infty$.
:::

This is the **[[subword-complexity-algebraic|theorem of Adamczewski and Bugeaud]]** [@adamczewskibugeaud2007]. We prove the step that uses @thm:dsub-p-adic. A word $UV^w$, with a real $w > 1$, is $U$ followed by $\lfloor w\rfloor$ copies of $V$ and the first $\lceil(w - \lfloor w\rfloor)\lvert V\rvert\rceil$ letters of $V$. Their combinatorial lemma [@adamczewskibugeaud2007] says the following. Let $\xi$ be irrational and $p(n) \leq \kappa n$ for infinitely many $n$. Then there are $w > 1$ and $C$ such that the digits of $\xi$ begin with $UV^w$ for infinitely many pairs of words, with $\lvert V\rvert \to \infty$ and $\lvert U\rvert \leq C\lvert V\rvert$.

::: proposition prop:dsub-repetitions (Repeated blocks near the start) {lean="none: rests on the p-adic subspace theorem, which is not in Mathlib"}
Let $\xi$ be irrational, $w > 1$ and $C \geq 0$. If the digits of $\xi$ begin with $UV^w$ for infinitely many pairs with $\lvert V\rvert \to \infty$ and $\lvert U\rvert \leq C\lvert V\rvert$, then $\xi$ is transcendental.
:::

::: proof
Let $r = \lvert U\rvert$ and $s = \lvert V\rvert$. The number $\rho$ with the digits $UVVV\ldots$ is $p/(b^{r+s} - b^r)$ with an integer $p$, and $\xi$ and $\rho$ share at least the first $r + ws$ digits. So
$$ \bigl\lvert(b^{r+s} - b^r)\xi - p\bigr\rvert \leq b^{r+s}\,b^{-r-ws} = b^{-(w-1)s} . $$
Take $K = \mathbb{Q}$, $S = \{\infty\}\cup\{\ell : \ell \mid b\}$ and $x = (b^{r+s}, b^r, p)$. At $\infty$ take the forms $x_1$, $x_2$ and $\xi x_1 - \xi x_2 - x_3$, and at each prime $\ell \mid b$ the forms $x_1$, $x_2$, $x_3$. Each system is independent. Since $\lvert p\rvert_\ell \leq 1$ and $\prod_{\ell\mid b}\lvert b\rvert_\ell = b^{-1}$, the product in @eq:dsub-p-adic is at most
$$ b^{r+s}\,b^r\,b^{-(w-1)s}\cdot b^{-(r+s)}b^{-r} = b^{-(w-1)s} . $$
Also $H(x) \leq \lvert x\rvert \leq b^{r+s} \leq b^{(C+1)s}$, so the product is less than $H(x)^{-\delta}$ with $\delta = (w-1)/(2(C+1))$. If $\xi$ were algebraic, @thm:dsub-p-adic would put infinitely many of these points in one plane $z_1x_1 + z_2x_2 + z_3x_3 = 0$. Divide by $b^{r+s}$ and let $s \to \infty$. Since $p/b^{r+s} \to \xi$, we get $z_1 + z_3\xi = 0$, so $z_1 = z_3 = 0$, and then $z_2 = 0$. This is a contradiction.
:::

With the combinatorial lemma this proves @thm:dsub-adamczewski-bugeaud.

::: example ex:dsub-thue-morse (The Thue-Morse number)
Let $\mu$ be the map $0 \mapsto 01$, $1 \mapsto 10$ on words, and $t = 0110100110010110\ldots$ the Thue-Morse sequence, so that $\mu(t) = t$. Let $\xi = 0.0110100110\ldots$ in base $2$, $\xi = 0.41245\ldots$. Since $t$ begins with $0110$ and $\mu^j(t) = t$, it begins with $\mu^j(0)\mu^j(1)\mu^j(1)$. This is $UV^2$ with $\lvert U\rvert = \lvert V\rvert = 2^j$. Below we show that $\xi$ is irrational, so @prop:dsub-repetitions with $w = 2$, $C = 1$ shows that $\xi$ is transcendental.

Here $t_{2n} = t_n$ and $t_{2n+1} = 1 - t_n$. Let $P$ be the least eventual period. If $P = 2Q$, then $t_n = t_{2n+2Q} = t_{n+Q}$ for large $n$, against the choice of $P$. If $P = 2Q + 1$, then $t_{2n+1+P} = t_{2n+1}$ and $t_{2n+P} = t_{2n}$ give $t_{n+Q+1} = 1 - t_n = t_{n+Q}$ for large $n$. So $t$ is eventually constant, against $t_{2n+1} = 1 - t_{2n}$.
:::

## Quotients of recurrences

Corvaja and Zannier [@corvajazannier2002] studied a quotient $F(n)/G(n)$ of two linear recurrences that takes values in a finitely generated ring for infinitely many $n$. In a *linear recurrence* each term is a fixed linear combination of a fixed number of terms before it. Under a condition on the roots, they proved that it agrees with a linear recurrence up to a polynomial factor. A special case follows.

::: theorem thm:dsub-corvaja-zannier (Corvaja and Zannier) {lean="none: rests on the p-adic subspace theorem, which is not in Mathlib"}
Let $a, b \geq 2$ be integers. If $a^n - 1$ divides $b^n - 1$ for infinitely many $n \geq 1$, then $b$ is a power of $a$.
:::

Their proof applies @thm:dsub-p-adic, with the places $\infty$ and the primes that divide $ab$, to the expansion of $(b^n - 1)\sum_{k\geq1}a^{-kn}$.

::: check chk:dsub-uses
1. Compute $N(5, 4, 3)$ for the norm form of @ex:dsub-cube-root.
2. In the proof of @cor:dsub-norm-form, why does $d = 5$ force $e = 1$?
3. Write $\xi = 0.\overline{01}$ in base $2$ as a fraction, and say why @prop:dsub-repetitions does not apply to it.
:::
