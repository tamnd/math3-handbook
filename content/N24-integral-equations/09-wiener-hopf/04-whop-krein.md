---
title: Krein's theorem
---

The factors solve the equation on the half-line if $\kappa = 0$. For the other $\kappa$ there are free constants or conditions on the right side, as in Chapter 8. This section counts them, and it does so for all spaces $L^p(0, \infty)$ with $1 \le p \le \infty$ at once.

## Products of Wiener-Hopf operators

For $\tau = \alpha + \hat f$ in $\mathcal{W}$ let
$$ W_\tau u(x) = \alpha u(x) + \int_0^\infty f(x - y) \, u(y) \, dy , \qquad x > 0 . $$ {#eq:whop-general-operator}
Then $\lVert W_\tau u \rVert_p \le \lVert \tau \rVert \lVert u \rVert_p$ as before. We have $C_{\sigma\tau} = C_\sigma C_\tau$ on the whole line. On the half-line this rule is false in general: in the product $W_\sigma W_\tau$ the function $C_\tau u$ is cut at 0 before $C_\sigma$ acts on it.

::: lemma lem:whop-product (The product rule) {lean="none: rests on eq:whop-general-operator"}
Let $\sigma, \tau \in \mathcal{W}$ and $1 \le p \le \infty$. If $\sigma \in \mathcal{W}_-$ or $\tau \in \mathcal{W}_+$, then $W_{\sigma\tau} = W_\sigma W_\tau$ on $L^p(0, \infty)$.
:::

::: proof
Let $E \colon L^p(0, \infty) \to L^p(\mathbb{R})$ be the extension by 0, let $R$ be the restriction to $(0, \infty)$, and let $Q$ be the multiplication by the indicator function of $(-\infty, 0)$. Then $W_\sigma = R C_\sigma E$ and $ER + Q = I$ on $L^p(\mathbb{R})$. So
$$ W_{\sigma\tau} = R C_\sigma C_\tau E = R C_\sigma (ER + Q) C_\tau E = W_\sigma W_\tau + R C_\sigma Q C_\tau E . $$ {#eq:whop-defect}
If $\tau \in \mathcal{W}_+$, then $C_\tau E u$ is 0 on $(-\infty, 0)$, because the convolution of two functions on $(0, \infty)$ is 0 there. So $Q C_\tau E = 0$. If $\sigma \in \mathcal{W}_-$, then $C_\sigma$ maps a function that is 0 on $(0, \infty)$ to such a function. So $R C_\sigma Q = 0$.
:::

If $\sigma_+$ and $\frac{1}{\sigma_+}$ are in $\mathcal{W}_+$, the lemma gives $W_{1/\sigma_+} W_{\sigma_+} = W_{\sigma_+} W_{1/\sigma_+} = I$. The same holds for $\sigma_-$. So the operators of the two factors are invertible, and the order in $W_\sigma = W_{\sigma_-} W_{\sigma_+}$ is important.

We also need the transpose. For $u \in L^p(0, \infty)$ and $w \in L^q(0, \infty)$ with $\frac1p + \frac1q = 1$, Fubini's theorem gives
$$ \int_0^\infty (W_\tau u) \, w \, dx = \int_0^\infty u \, (W_{\tilde\tau} w) \, dx , \qquad \tilde\tau(\omega) = \tau(-\omega) . $$ {#eq:whop-transpose}

## The powers of t

Let $S = W_t$ and $S' = W_{1/t}$ with the function $t = \frac{\omega - i}{\omega + i}$. From $t = 1 - \frac{2i}{\omega + i}$, $\frac1t = 1 + \frac{2i}{\omega - i}$ and @eq:whop-two-transforms
$$ S u(x) = u(x) - 2 \int_0^x e^{-(x - y)} \, u(y) \, dy , \qquad S' u(x) = u(x) - 2 \int_x^\infty e^{x - y} \, u(y) \, dy . $$ {#eq:whop-shifts}
Here $t \in \mathcal{W}_+$ and $\frac1t \in \mathcal{W}_-$. So $S^n = W_{t^n}$ and $S'^n = W_{t^{-n}}$ by @lem:whop-product. For $n \ge 1$ let
$$ N_n = \{ P(x) \, e^{-x} : P \text{ a polynomial of degree less than } n \} , $$ {#eq:whop-null-space}
a space of dimension $n$ in every $L^p(0, \infty)$.

::: lemma lem:whop-shifts (The operators S and S') {lean="none: rests on eq:whop-shifts"}
Let $1 \le p \le \infty$ and $n \ge 1$. On $L^p(0, \infty)$ the following holds.

1. $S'^n S^n = I$. So $S^n$ is injective, and $S'^n$ is onto.
2. The null space of $S'^n$ is $N_n$.
3. The range of $S^n$ is the set of all $g$ with $\int_0^\infty g(y) \, y^j e^{-y} \, dy = 0$ for $0 \le j < n$. For such $g$ the solution of $S^n u = g$ is $u = S'^n g$.
:::

::: proof
*Part 1.* This is @lem:whop-product with $\sigma = t^{-n} \in \mathcal{W}_-$ and $\tau = t^n$.

*Part 2.* First let $n = 1$. If $S'u = 0$, then $u(x) = 2e^x \int_x^\infty e^{-y} u(y) \, dy$. So $u$ is continuous, then differentiable, and $u' = u - 2u = -u$. Hence $u = ce^{-x}$, and these functions satisfy $S'u = 0$. Now
$$ S'(x^j e^{-x}) = x^j e^{-x} - 2e^x \int_x^\infty y^j e^{-2y} \, dy . $$
Integration by parts gives $\int_x^\infty y^j e^{-2y} \, dy = e^{-2x} \big( \frac12 x^j + P(x) \big)$ with a polynomial $P$ of degree less than $j$. So $S'$ maps $N_n$ into $N_{n-1}$, where $N_0 = \{0\}$. The null space of $S'$ on $N_n$ has the dimension 1, so the image has the dimension $n - 1$, and $S' N_n = N_{n-1}$. This gives $S'^n N_n = \{0\}$. Conversely, let $S'^n u = 0$ with $n \ge 2$. By induction $S'u \in N_{n-1}$, so $S'u = S'w$ with some $w \in N_n$. Then $u - w \in N_1$, and $u \in N_n$.

*Part 3.* Let $g = S^n u$ and $w \in N_n$. The transpose of $S$ is $S'$ by @eq:whop-transpose, so $\int g w \, dx = \int u \, (S'^n w) \, dx = 0$. These are the conditions. Conversely, let $g$ satisfy them, and let $h = g - S^n S'^n g$. Then $S'^n h = S'^n g - S'^n g = 0$ by part 1, so $h \in N_n$. Also $h$ satisfies the conditions, because $g$ and $S^n S'^n g$ do. With $\bar h \in N_n$ we get $\int |h|^2 \, dx = 0$. So $h = 0$ and $g = S^n (S'^n g)$.
:::

The operator $S$ is like the shift of sequences to the right, and $S'$ is like the shift to the left. In @sec:tplz-toeplitz the operators with the symbols $z$ and $z^{-1}$ on the Hardy space are these shifts.

## The theorem

The next result is **Krein's theorem on the half-line**. It is sharper than a count of dimensions, because all functions in it are the same for every $p$.

::: theorem thm:whop-krein (Krein's theorem on the half-line) {lean="none: rests on thm:whop-factorization"}
Let $\sigma = 1 - \hat k$ with $k \in L^1(\mathbb{R})$ have no zero on $\mathbb{R}$. Let $\kappa$ be its winding number, let $\sigma = \sigma_- t^\kappa \sigma_+$ be the factorization @eq:whop-general-factorization, and let $1 \le p \le \infty$. Consider $W_\sigma$ on $L^p(0, \infty)$.

1. If $\kappa = 0$, then $W_\sigma$ is bijective, and $W_\sigma^{-1} = W_{1/\sigma_+} W_{1/\sigma_-}$.
2. If $\kappa < 0$, then $W_\sigma$ is onto. Its null space is $W_{1/\sigma_+} N_{|\kappa|}$. It has the dimension $|\kappa|$, and its functions are in $L^1 \cap L^\infty$.
3. If $\kappa > 0$, then $W_\sigma$ is injective. The equation $W_\sigma u = g$ has a solution if and only if
$$ \int_0^\infty g(x) \, w_j(x) \, dx = 0 \qquad (0 \le j < \kappa) , \qquad w_j = W_\tau (x^j e^{-x}) , \quad \tau(\omega) = \frac{1}{\sigma_-(-\omega)} . $$ {#eq:whop-conditions}
The functions $w_j$ are linearly independent and in $L^1 \cap L^\infty$. The solution is $u = W_{1/\sigma_+} S'^\kappa W_{1/\sigma_-} g$.

In all cases $W_\sigma$ is a Fredholm operator, and its index is $-\kappa$ for every $p$.
:::

::: proof
The plan has four steps. First, the factorization of $\sigma$ gives a factorization of $W_\sigma$ into three operators, two of them invertible. Second, the middle one is $S^\kappa$ or $S'^{|\kappa|}$, and we know its null space and its range. Third, we carry these over to $W_\sigma$. Fourth, a transpose turns the conditions into integrals of $g$.

*Step 1.* Since $\sigma_+ \in \mathcal{W}_+$ and $\sigma_- \in \mathcal{W}_-$, @lem:whop-product gives
$$ W_\sigma = W_{\sigma_- t^\kappa} W_{\sigma_+} = W_{\sigma_-} W_{t^\kappa} W_{\sigma_+} . $$ {#eq:whop-three-factors}
The operators $W_{\sigma_-}$ and $W_{\sigma_+}$ are invertible with the inverses $W_{1/\sigma_-}$ and $W_{1/\sigma_+}$.

*Step 2.* For $\kappa = 0$ the middle factor is $I$, and part 1 is proved. For $\kappa < 0$ it is $S'^{|\kappa|}$, which is onto with the null space $N_{|\kappa|}$ (@lem:whop-shifts). For $\kappa > 0$ it is $S^\kappa$, which is injective.

*Step 3.* Let $\kappa < 0$. Then $W_\sigma$ is onto as a product of operators that are onto. We have $W_\sigma u = 0$ if and only if $W_{\sigma_+} u \in N_{|\kappa|}$, that is, $u \in W_{1/\sigma_+} N_{|\kappa|}$. The operator $W_{1/\sigma_+}$ is injective and maps $L^1$ to $L^1$ and $L^\infty$ to $L^\infty$. This gives the dimension, and the functions are in both spaces.

*Step 4.* Let $\kappa > 0$. Then $W_\sigma$ is injective as a product of injective operators. The equation $W_\sigma u = g$ says $S^\kappa W_{\sigma_+} u = W_{1/\sigma_-} g$. By part 3 of @lem:whop-shifts it has a solution if and only if
$$ \int_0^\infty (W_{1/\sigma_-} g)(x) \, x^j e^{-x} \, dx = 0 \qquad (0 \le j < \kappa) , $$
and then $W_{\sigma_+} u = S'^\kappa W_{1/\sigma_-} g$. By @eq:whop-transpose the integrals are $\int g w_j \, dx$. Here $\tau \in \mathcal{W}_+$, and its inverse is in $\mathcal{W}_+$ too, so $W_\tau$ is invertible on $L^1$ and on $L^\infty$. So the $w_j$ are linearly independent and in $L^1 \cap L^\infty$.

By Hölder's inequality $g \mapsto \int g w_j \, dx$ is a bounded functional on $L^p$ for each $p$. So for $\kappa > 0$ the range is closed and has the codimension $\kappa$. In all cases the dimension of the null space minus the codimension of the range is $-\kappa$ (@def:fred-operator, @def:fred-index).
:::

::: remark rem:whop-index-sign (The sign of the index)
The index of $W_\sigma$ is *minus* the winding number of $\sigma$. The operator $S$ shows why: $t$ has the winding number 1, and $S$ is injective with one condition. The Toeplitz operator with the symbol $z$ in @sec:tplz-toeplitz has these properties too, and Chapter 11 finds the same sign for all Toeplitz operators. In @sec:rhpr-dominant the index of $aI + bS$ is *plus* the index of the coefficient $\frac{a - b}{a + b}$. The reason is the choice of this quotient. With $\frac{a + b}{a - b}$ the sign would be minus there too.
:::

The basis functions and the functions $w_j$ are simple for $\sigma = t^\kappa$, since both factors are 1. @fig:whop-krein shows them.

::: figure fig:whop-krein {fig=n24-whop-krein width=0.95}
What @thm:whop-krein says for $\sigma = t^\kappa$. Left of the middle: the functions in a basis of the null space, for $\kappa = -2$ and $\kappa = -1$. In the middle, for $\kappa = 0$, the operator is bijective. Right of the middle: the functions $w_j$ of the conditions $\int g w_j \, dx = 0$, for $\kappa = 1$ and $\kappa = 2$.
:::

::: example ex:whop-mobius (One condition and one free constant)
*The symbol $\frac{\omega - i}{\omega + i}$.* Here $k(x) = 2e^{-x}$ for $x > 0$ and $k(x) = 0$ for $x < 0$. The winding number is $\kappa = 1$, and the equation $W_\sigma u = g$ is
$$ u(x) - 2 \int_0^x e^{-(x - y)} \, u(y) \, dy = g(x) . $$
This is a Volterra equation, so it has exactly one solution $u$ that is integrable on each bounded interval. But this $u$ is in $L^p(0, \infty)$ only if $\int_0^\infty g(y) e^{-y} \, dy = 0$. For $g = (1 - 2x)e^{-x}$ the integral is $\frac12 - \frac12 = 0$, and $u = e^{-x}$. For $g = e^{-x}$ the integral is $\frac12$. The solution of the Volterra equation is $u = e^{-x} + 2 \int_0^x e^{x - y} e^{-y} \, dy = e^x$, and it is in no $L^p(0, \infty)$.

*The symbol $\frac{\omega + i}{\omega - i}$.* Now $k(x) = 0$ for $x > 0$ and $k(x) = 2e^x$ for $x < 0$, and $\kappa = -1$. The equation is
$$ u(x) - 2 \int_x^\infty e^{x - y} \, u(y) \, dy = g(x) . $$
The null function is $e^{-x}$. For $g = e^{-x}$ one solution is $Sg = (1 - 2x)e^{-x}$ by part 1 of @lem:whop-shifts, and all solutions are $u = (1 - 2x)e^{-x} + ce^{-x}$.
:::

## The resolvent

For $\kappa = 0$ write the inverse factors with functions on $(0, \infty)$:
$$ \frac{1}{\sigma_+(\omega)} = 1 + \int_0^\infty \gamma_+(x) \, e^{i\omega x} \, dx , \qquad \frac{1}{\sigma_-(\omega)} = 1 + \int_0^\infty \gamma_-(x) \, e^{-i\omega x} \, dx . $$ {#eq:whop-gamma}
We put $\gamma_+(x) = \gamma_-(x) = 0$ for $x < 0$. For an even kernel $\gamma_- = \gamma_+$ by @cor:whop-even.

::: corollary cor:whop-resolvent (The resolvent kernel) {lean="none: rests on thm:whop-krein"}
Let $\kappa = 0$. The solution of $W_\sigma u = g$ in $L^p(0, \infty)$ is $u(x) = g(x) + \int_0^\infty r(x, y) \, g(y) \, dy$ with
$$ r(x, y) = \gamma_+(x - y) + \gamma_-(y - x) + \int_0^{\min(x, y)} \gamma_+(x - z) \, \gamma_-(y - z) \, dz . $$ {#eq:whop-resolvent}
:::

::: proof
By @thm:whop-krein $u = W_{1/\sigma_+} v$ with $v = W_{1/\sigma_-} g$. These are
$$ v(z) = g(z) + \int_z^\infty \gamma_-(y - z) \, g(y) \, dy , \qquad u(x) = v(x) + \int_0^x \gamma_+(x - z) \, v(z) \, dz . $$
Insert the first formula in the second one. By Fubini's theorem the double integral is $\int_0^\infty g(y) \int_0^{\min(x, y)} \gamma_+(x - z) \gamma_-(y - z) \, dz \, dy$. Fubini's theorem applies for almost every $x$, because the same formulas with $|\gamma_+|$, $|\gamma_-|$ and $|g|$ give a function in $L^p$.
:::

On the whole line the resolvent kernel depends only on $x - y$. Here the third term depends also on the distance of the points from the edge.

For the right side 1 the factors give the answer without the kernel $r$. This explains the edge value of @sec:whop-opening.

::: proposition prop:whop-constant (The right side 1) {lean="none: rests on thm:whop-krein"}
Let $\kappa = 0$. The solution of $W_\sigma u = 1$ in $L^\infty(0, \infty)$ is
$$ u(x) = \frac{1}{\sigma_-(0)} \Big( 1 + \int_0^x \gamma_+(y) \, dy \Big) . $$ {#eq:whop-constant}
It is continuous, with the value $\frac{1}{\sigma_-(0)}$ at 0 and the limit $\frac{1}{\sigma(0)}$ at $\infty$. If $k$ is real and even, then $u(0) = \frac{1}{\sqrt{\sigma(0)}}$.
:::

::: proof
The function $W_{1/\sigma_-} 1 = 1 + \int_0^\infty \gamma_-(s) \, ds = \frac{1}{\sigma_-(0)}$ is constant. Apply $W_{1/\sigma_+}$ to get @eq:whop-constant. The limit is $\frac{1}{\sigma_-(0)} \cdot \frac{1}{\sigma_+(0)}$. The last claim is @cor:whop-even.
:::

For $k(x) = \lambda e^{-|x|}$ with $\lambda < \frac12$ we have $\sigma(0) = 1 - 2\lambda = b^2$. So $u(0) = \frac1b$ and $u(\infty) = \frac{1}{b^2}$, as in @eq:whop-opening-solution.

::: check chk:whop-krein
1. Let $\sigma(\omega) = \frac{\omega - 2i}{\omega + i}$. Find $\kappa$ and the condition on $g$.
2. How many solutions in $L^2(0, \infty)$ has $W_\sigma u = 0$ for $\sigma = t^{-2}$? Give a basis.
3. Let $\kappa = 0$ and $g \in L^1 \cap L^\infty$. Why is the solution in $L^1(0, \infty)$ the same function as the solution in $L^\infty(0, \infty)$?
:::
