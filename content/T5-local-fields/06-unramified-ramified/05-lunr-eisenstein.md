---
title: Totally ramified extensions
---

By @cor:lunr-inertia-field the second step $L/L_0$ of an extension has $f = 1$. We now study this case.

::: definition def:lunr-totally-ramified (Totally ramified extension)
A finite extension $L/K$ of complete fields with a discrete valuation is a **totally ramified extension** if $f(L/K) = 1$. Then $e(L/K) = [L : K]$.
:::

::: lean def:lunr-totally-ramified
:::

In the opening each of the six ramified fields came from a polynomial of the same form.

::: definition def:lunr-eisenstein (Eisenstein polynomial over a valued field)
An **Eisenstein polynomial** over $K$ is a monic polynomial
$$ g(x) = x^n + a_{n - 1}x^{n - 1} + \dots + a_1x + a_0 , \qquad v_K(a_i) \geq 1 \text{ for all } i , \quad v_K(a_0) = 1 . $$ {#eq:lunr-eisenstein}
:::

::: lean def:lunr-eisenstein
:::

For $K = \mathbb{Q}_p$ and integers $a_i$ these are the monic polynomials in [[eisenstein-criterion|Eisenstein's criterion]] (A4, @thm:irrt-eisenstein). There they are a tool to show that a polynomial is irreducible. Here they describe a whole class of extensions.

The Newton polygon of an Eisenstein polynomial has one side, from $(0, 1)$ to $(n, 0)$, as in @fig:lunr-eisenstein. It has no other point with integer coordinates.

::: figure fig:lunr-eisenstein {fig=t5-lunr-eisenstein width=0.95}
Left: the Newton polygon of the Eisenstein polynomial $x^5 + 2x^3 + 4x + 2$ over $\mathbb{Q}_2$. All points except the ends are above the side, whose slope is $-\frac15$. Right: the valuations of the powers of a root $\Pi$. The elements $1, \Pi, \dots, \Pi^4$ fill the levels between $1$ and $\pi$, so they are a basis of the integers.
:::

::: theorem thm:lunr-eisenstein (Totally ramified extensions) {lean="none: this library has only the irreducibility of an Eisenstein polynomial, not the extension and its ring of integers"}
Let $K$ be complete with a discrete valuation, and $n \geq 1$.

1. Let $g(x)$ be an Eisenstein polynomial of degree $n$ over $K$ with a root $\Pi \in \bar K$, and $L = K(\Pi)$. Then $g(x)$ is irreducible, $L/K$ is totally ramified of degree $n$, $\Pi$ is a uniformizer of $L$, and $\mathcal{O}_L = \mathcal{O}_K[\Pi]$.
2. Let $L/K$ be totally ramified of degree $n$, and let $\Pi$ be any uniformizer of $L$. Then $L = K(\Pi)$ and $\mathcal{O}_L = \mathcal{O}_K[\Pi]$, and the minimal polynomial of $\Pi$ is an Eisenstein polynomial of degree $n$.
:::

::: proof
*Part 1.* The Newton polygon has one side with the slope $-\frac1n$, so $v(\Pi) = \frac1n$ (@thm:lext-newton-polygon). The value group of $L$ contains $\frac1n$. Hence
$$ n \leq e(L/K) \leq [L : K] \leq \deg g = n . $$
So $g(x)$ is the minimal polynomial of $\Pi$, and $e(L/K) = n$. The value group is $\frac1n\mathbb{Z}$, so $\Pi$ is a uniformizer. By @thm:lext-ef with $f = 1$ and $w_1 = 1$ the powers $1, \Pi, \dots, \Pi^{n - 1}$ are a basis of $\mathcal{O}_L$ over $\mathcal{O}_K$.

*Part 2.* We have $e(L/K) = n$, so $v(\Pi) = \frac1n$. Again by @thm:lext-ef the powers $1, \dots, \Pi^{n - 1}$ are a basis of $\mathcal{O}_L$ over $\mathcal{O}_K$ and of $L$ over $K$. So $\Pi$ has degree $n$. Let $g(x)$ be its minimal polynomial. All $n$ roots are conjugates of $\Pi$ and have the valuation $\frac1n$. The coefficient $a_{n - i}$ is, up to the sign, a sum of products of $i$ roots. So $v(a_{n - i}) \geq \frac in > 0$ for $i \geq 1$, and this valuation is an integer or $\infty$. The product of all roots is $\pm a_0$, so $v(a_0) = 1$.
:::

Together with the last section this describes every finite extension with a separable residue extension.

::: corollary cor:lunr-structure (Two steps) {lean="none: the proof needs the largest unramified subfield, which Mathlib does not have"}
Let $L/K$ be finite with a separable residue extension. Then $L = K(a, \Pi)$, where $a \in \mathcal{O}_L$ generates $L_0 = K(a)$, its class generates $\ell$ over $k$, and $\Pi$ is a root of an Eisenstein polynomial over $L_0$ of degree $e(L/K)$. We have $\mathcal{O}_L = \mathcal{O}_K[a, \Pi]$.
:::

::: proof
The field $L_0$ is the one of @cor:lunr-inertia-field, and $a$ is as in @thm:lunr-unramified. The extension $L/L_0$ is totally ramified of degree $e(L/K)$, so part 2 of the theorem applies. Finally $\mathcal{O}_L = \mathcal{O}_{L_0}[\Pi]$ and $\mathcal{O}_{L_0} = \mathcal{O}_K[a]$.
:::

::: pitfall pit:lunr-eisenstein (The polynomial is Eisenstein, not the field)
The polynomial $x^2 - 3$ is not an Eisenstein polynomial over $\mathbb{Q}_2$, but $\mathbb{Q}_2(\sqrt3)$ is totally ramified. The root $\sqrt3$ is a unit and not a uniformizer. The uniformizer $\sqrt3 - 1$ has the Eisenstein polynomial $x^2 + 2x - 2$. A shift does not always help: a root of $x^2 - 12$ over $\mathbb{Q}_2$ has the valuation $1$, and here we divide by $2$ first and then shift.
:::

::: example ex:lunr-uniformizer (How to find a uniformizer)
Let $L = \mathbb{Q}_2(\sqrt2, \sqrt3)$. The square classes of $2$, $3$ and $6$ are not the class of $5$, so $L$ contains no unramified quadratic extension. Hence $L$ is totally ramified of degree $4$, and a uniformizer has the valuation $\frac14$. We know two elements of valuation $\frac12$: the numbers $\sqrt2$ and $\sqrt3 - 1$. Their quotient is a unit,
$$ w = \frac{\sqrt3 - 1}{\sqrt2} , \qquad w^2 = 2 - \sqrt3 , \qquad w^4 - 4w^2 + 1 = 0 . $$
The residue field is $\mathbb{F}_2$, so $w \equiv 1$, and $\Pi = w - 1$ has a positive valuation. Its polynomial is
$$ (x + 1)^4 - 4(x + 1)^2 + 1 = x^4 + 4x^3 + 2x^2 - 4x - 2 . $$
This is an Eisenstein polynomial. So $v(\Pi) = \frac14$ and $\mathcal{O}_L = \mathbb{Z}_2[\Pi] = \mathbb{Z}_2[w]$. The method is general: divide two elements of the same valuation, subtract a representative of the class of the quotient, and look at the valuation again.
:::

::: example ex:lunr-splitting (The splitting field of $x^3 - 2$)
Let $\alpha = \sqrt[3]2$ and $\zeta = \zeta_3$. We find $e$ and $f$ of $M = \mathbb{Q}_p(\alpha, \zeta)$ for three primes.

*$p = 3$.* Here $2$ is a unit, and $2^3 \equiv 2 \pmod 3$. So we take $\beta = \alpha - 2$. It is a root of
$$ (x + 2)^3 - 2 = x^3 + 6x^2 + 12x + 6 , $$
an Eisenstein polynomial. So $v(\beta) = \frac13$, and $\mathbb{Q}_3(\alpha)$ is totally ramified of degree $3$. The number $\zeta - 1$ is a root of $(x + 1)^2 + (x + 1) + 1 = x^2 + 3x + 3$, so $v(\zeta - 1) = \frac12$. Then $\frac{\zeta - 1}\beta$ has the valuation $\frac16$. So $e(M/\mathbb{Q}_3) \geq 6$, and $M$ is totally ramified of degree $6$. This element is a uniformizer, and its minimal polynomial is an Eisenstein polynomial of degree $6$.

*$p = 5$.* We have $3^3 = 27 \equiv 2 \pmod 5$, and the derivative $3x^2$ is a unit at $3$. So $\mathbb{Q}_5$ contains exactly one cube root of $2$. The order of $5$ modulo $3$ is $2$, so $M = \mathbb{Q}_5(\zeta)$ is unramified of degree $2$.

*$p = 7$.* The cubes modulo $7$ are $0, 1, -1$. So $x^3 - 2$ is irreducible modulo $7$, and $M = \mathbb{Q}_7(\alpha)$ is unramified of degree $3$. It contains $\zeta$, since $\mathbb{Q}_7$ does.

For $p = 2$ we had $e = 3$ and $f = 2$ in @ex:lext-ef-six. All four pairs $(e, f)$ come from one polynomial over $\mathbb{Q}$.
:::

::: check chk:lunr-eisenstein
1. Which of the polynomials $x^3 + 6x + 3$, $x^3 + 3x + 9$ and $x^3 - 3x + 1$ are Eisenstein polynomials over $\mathbb{Q}_3$? Show that the third one also gives a totally ramified extension.
2. Let $g(x)$ be an Eisenstein polynomial of degree $n$ over $K$. For which finite extensions $M/K$ is it an Eisenstein polynomial over $M$?
3. Let $\Pi$ be a root of $x^3 - 2x + 2$ over $\mathbb{Q}_2$. Write $\frac2\Pi$ in the basis $1, \Pi, \Pi^2$.
:::
