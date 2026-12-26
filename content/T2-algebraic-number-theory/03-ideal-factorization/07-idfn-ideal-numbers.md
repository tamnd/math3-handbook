---
title: Ideal numbers
---

Kummer met the failure of unique factorization before ideals existed, in the rings $\mathbb{Z}[\zeta]$ with a root of unity $\zeta$ of prime order. T1 said that he repaired his proofs with ideal numbers. He added divisors that are not in the ring, and he described each by the numbers that it divides [@kummer1847]. In this section we find such a divisor for every ideal with a principal power. It is a true number, but it lies in a larger field.

## Ideals in a larger field

Let $K \subseteq L$ be number fields. An ideal $\mathfrak{a}$ of $\mathcal{O}_K$ generates the [[extended-ideal|extended ideal]] $\mathfrak{a}\mathcal{O}_L$ of $\mathcal{O}_L$, the set of finite sums $\sum x_iy_i$ with $x_i \in \mathfrak{a}$ and $y_i \in \mathcal{O}_L$. We use the same words for fractional ideals. The generators show that $(\mathfrak{a}\mathfrak{b})\mathcal{O}_L = \mathfrak{a}\mathcal{O}_L \cdot \mathfrak{b}\mathcal{O}_L$ and $(\alpha\mathcal{O}_K)\mathcal{O}_L = \alpha\mathcal{O}_L$. The next lemma says that nothing is lost.

::: lemma lem:idfn-extension (Extension loses nothing) {lean="none: this library has it only for integral ideals, not for fractional ideals"}
Let $K \subseteq L$ be number fields and $\mathfrak{a}$ a nonzero fractional ideal of $\mathcal{O}_K$. Then $\mathfrak{a}\mathcal{O}_L \cap K = \mathfrak{a}$. So different ideals of $\mathcal{O}_K$ generate different ideals of $\mathcal{O}_L$.
:::

The proof is @exr:idfn-extension. For an arbitrary extension of rings the lemma is false: every nonzero ideal of $\mathbb{Z}$ generates the whole ring $\mathbb{Q}$.

## A number for each ideal

::: definition def:idfn-ideal-number (Ideal number)
Let $\mathfrak{a}$ be a nonzero ideal of $\mathcal{O}_K$. An **ideal number** for $\mathfrak{a}$ is an integer $\beta$ of a number field $L$ that contains $K$, such that $\mathfrak{a}\mathcal{O}_L = \beta\mathcal{O}_L$.
:::

::: lean def:idfn-ideal-number
:::

::: theorem thm:idfn-ideal-numbers (Ideals become numbers) {lean="none: the proof adjoins an m-th root of an element, bounds the degree of the extension and factors the ideal in the larger ring of integers, a long argument that Mathlib does not have"}
Let $\mathfrak{a}$ be a nonzero ideal of $\mathcal{O}_K$ and let $\mathfrak{a}^m = \alpha\mathcal{O}_K$ with $m \geq 1$. Let $\beta$ be a root of $x^m - \alpha$ in an extension of $K$, and let $L = K(\beta)$. Then $[L : K] \leq m$, and $\beta$ is an ideal number for $\mathfrak{a}$. Moreover
$$ \mathfrak{a} = \{x \in \mathcal{O}_K : \beta \text{ divides } x \text{ in } \mathcal{O}_L\} . $$ {#eq:idfn-divisible}
:::

::: proof
The minimal polynomial of $\beta$ over $K$ divides $x^m - \alpha$, so $[L : K] \leq m$. The number $\beta$ is integral over $\mathcal{O}_K$, so it is in $\mathcal{O}_L$ by A7, @prop:intx-tower. In $\mathcal{O}_L$ we have
$$ (\mathfrak{a}\mathcal{O}_L)^m = \mathfrak{a}^m\mathcal{O}_L = \alpha\mathcal{O}_L = (\beta\mathcal{O}_L)^m . $$
For each prime $\mathfrak{P}$ of $L$ this gives $m\,v_{\mathfrak{P}}(\mathfrak{a}\mathcal{O}_L) = m\,v_{\mathfrak{P}}(\beta)$. So the two ideals have the same exponents, and $\mathfrak{a}\mathcal{O}_L = \beta\mathcal{O}_L$. By @lem:idfn-extension an $x \in \mathcal{O}_K$ is in $\mathfrak{a}$ exactly when it is in $\mathfrak{a}\mathcal{O}_L = \beta\mathcal{O}_L$, and this is @eq:idfn-divisible.
:::

By @eq:idfn-divisible the ideal is the set of all numbers of $\mathcal{O}_K$ that $\beta$ divides. So Kummer's divisor and Dedekind's ideal are two descriptions of one object. The larger field depends on choices, and the ideal does not.

::: example ex:idfn-sqrt-2 (The number behind $\mathfrak{p}_2$)
In $\mathbb{Z}[\sqrt{-5}]$ we have $\mathfrak{p}_2^2 = (2)$. So $\sqrt 2$ is an ideal number for $\mathfrak{p}_2$, in the field $L = \mathbb{Q}(\sqrt{-5}, \sqrt 2)$. A number $x \in \mathbb{Z}[\sqrt{-5}]$ is in $\mathfrak{p}_2$ exactly when $x/\sqrt 2$ is an algebraic integer. For $x = 1 + \sqrt{-5}$ the quotient $\gamma = (1 + \sqrt{-5})/\sqrt 2$ has the square $-2 + \sqrt{-5}$, so it is a root of $x^4 + 4x^2 + 9$. With $\gamma' = (1 - \sqrt{-5})/\sqrt 2$ we get $\gamma\gamma' = 3$ and $\sqrt 2\,\gamma = 1 + \sqrt{-5}$. So the two factorizations of $6$ have a common refinement in $\mathcal{O}_L$,
$$ 6 = \sqrt 2 \cdot \sqrt 2 \cdot \gamma \cdot \gamma' . $$
The numbers $\gamma$ and $\gamma'$ are ideal numbers for $\mathfrak{p}_3$ and $\mathfrak{p}_3'$, since $\mathfrak{p}_2\mathfrak{p}_3 = (1 + \sqrt{-5})$. @fig:idfn-ideal-number shows $\mathfrak{p}_2$ and its quotient by $\sqrt 2$.
:::

::: figure fig:idfn-ideal-number {fig=t2-idfn-ideal-number width=0.95}
Left: the ideal $\mathfrak{p}_2 = (2, 1 + \sqrt{-5})$ among the points of $\mathbb{Z}[\sqrt{-5}]$. Right: the numbers $x/\sqrt 2$ for $x \in \mathfrak{p}_2$, at the same scale. All are algebraic integers, and the lattice on the right has a cell of the same area as $\mathbb{Z}[\sqrt{-5}]$.
:::

::: example ex:idfn-cube-root (The number behind $\mathfrak{q}$)
In $\mathbb{Z}[\sqrt{-26}]$ we have $\mathfrak{q}^3 = (1 + \sqrt{-26})$. So $\mathfrak{q}$ has an ideal number $\rho$ with $\rho^3 = 1 + \sqrt{-26}$. We take $K$ and $\rho$ inside $\mathbb{C}$. Let $\rho'$ be the complex conjugate of $\rho$, with $\rho'^3 = 1 - \sqrt{-26}$. Then $(\rho\rho')^3 = 27$ and $\rho\rho' = \lvert \rho \rvert^2 > 0$, so $\rho\rho' = 3$. The two factorizations of $27$ are both groupings of $\rho\rho\rho\rho'\rho'\rho'$, now with numbers. The sum $\theta = \rho + \rho'$ satisfies
$$ \theta^3 = \rho^3 + \rho'^3 + 3\rho\rho'\theta = 2 + 9\theta . $$ {#eq:idfn-theta}
It returns in @sec:idfn-equations.
:::

::: remark rem:idfn-all-ideals (One field for all ideals)
Let $\operatorname{Cl}(K)$ be finite, and let $\mathfrak{a}_1, \dots, \mathfrak{a}_h$ be ideals of $\mathcal{O}_K$ that represent the classes. Adjoin to $K$ an ideal number for each of them. In the resulting field $L$ every ideal of $\mathcal{O}_K$ becomes principal, since $\mathfrak{a} = \lambda\mathfrak{a}_i$ gives $\mathfrak{a}\mathcal{O}_L = \lambda\mathfrak{a}_i\mathcal{O}_L$. But $\mathcal{O}_L$ may have new ideals without a generator. Also, any two integers of $K$, not both $0$, get a greatest common divisor in $\mathcal{O}_L$, and it is a combination of them (@exr:idfn-gcd).
:::

::: check chk:idfn-ideal-numbers
1. Find an ideal number for the ideal $(2, \sqrt{-6})$ of $\mathbb{Z}[\sqrt{-6}]$.
2. Use @eq:idfn-divisible to decide if $7 + 3\sqrt{-5}$ is in $\mathfrak{p}_2$. Find the quotient by $\sqrt 2$ and its square.
3. Is an ideal number for $\mathfrak{a}$ determined by $\mathfrak{a}$ and $L$?
:::
