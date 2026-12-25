---
title: The norm of an ideal
---

The norm $\operatorname{N}(\alpha)$ measures the size of a number and is multiplicative. It proved in Chapter 1 that factors are irreducible. In this section we give each ideal a size with the same property.

## The number of residue classes

::: definition def:idfn-norm (Norm of an ideal)
The **norm of an ideal** $\mathfrak{a} \neq 0$ of $\mathcal{O}_K$ is the number $\operatorname{N}\mathfrak{a}$ of elements of $\mathcal{O}_K/\mathfrak{a}$.
:::

::: lean def:idfn-norm
:::

It is finite by @cor:nfld-ideal-rank. For example $\operatorname{N}\mathfrak{p} = p^f$ in @prop:idfn-primes, and $\operatorname{N}\mathfrak{a} = 1$ only for $\mathfrak{a} = \mathcal{O}_K$. @fig:idfn-norm shows an ideal of norm $6$.

::: figure fig:idfn-norm {fig=t2-idfn-norm width=0.75}
The ideal $\mathfrak{a} = (1 + \sqrt{-5})$ of $\mathbb{Z}[\sqrt{-5}]$ and its six cosets. The point $a + b\sqrt{-5}$ carries the remainder of $a - b$ modulo $6$. Equal digits are one coset, and the digit $0$ marks $\mathfrak{a}$. A cell of $\mathfrak{a}$ has six times the area of a cell of the ring.
:::

A basis of the ideal gives the norm as a determinant.

::: proposition prop:idfn-norm-determinant (The norm from a basis)
Let $\omega_1, \dots, \omega_n$ be an integral basis of $K$, let $\alpha_1, \dots, \alpha_n$ be a basis of the ideal $\mathfrak{a} \neq 0$ as an abelian group, and let $\alpha_i = \sum_j a_{ij}\omega_j$. Then $\operatorname{N}\mathfrak{a} = \lvert \det(a_{ij}) \rvert$.

Moreover there are an integral basis $\eta_1, \dots, \eta_n$ and positive integers $d_1 \mid d_2 \mid \dots \mid d_n$ such that $d_1\eta_1, \dots, d_n\eta_n$ is a basis of $\mathfrak{a}$. Then $\mathcal{O}_K/\mathfrak{a} \cong \mathbb{Z}/d_1 \oplus \dots \oplus \mathbb{Z}/d_n$ as groups, and $\operatorname{N}\mathfrak{a} = d_1 \cdots d_n$.
:::

::: proof
In the coordinates of the basis $\omega_j$, the ideal $\mathfrak{a}$ is the subgroup of $\mathbb{Z}^n$ that the rows of the matrix span. It has finite index, so the determinant is not $0$. By A3, @prop:fab-index-det, the index is the absolute value of the determinant. The second part is A4, @prop:snf-stacked and @cor:snf-quotient-of-stacked, with $r = n$, because $\mathfrak{a}$ has rank $n$ (@cor:nfld-ideal-rank).
:::

::: lean prop:idfn-norm-determinant
:::

::: proposition prop:idfn-norm-principal (The norm of a principal ideal)
For every nonzero $\alpha \in \mathcal{O}_K$, $\operatorname{N}(\alpha\mathcal{O}_K) = \lvert \operatorname{N}(\alpha) \rvert$.
:::

::: proof
The numbers $\alpha\omega_1, \dots, \alpha\omega_n$ are a basis of $\alpha\mathcal{O}_K$. Their coordinates form the matrix of the map $x \mapsto \alpha x$ in the basis $\omega_1, \dots, \omega_n$, or its transpose. Its determinant is $\operatorname{N}(\alpha)$ by A5, @def:fext-norm-trace. Now use @prop:idfn-norm-determinant.
:::

::: lean prop:idfn-norm-principal
:::

So the norm of ideals extends the absolute value of the norm of numbers, as A5 announced. In particular $\operatorname{N}(m\mathcal{O}_K) = m^n$ for a positive integer $m$. A generator of $\mathfrak{a}$ is an element of $\mathfrak{a}$ with norm $\pm\operatorname{N}\mathfrak{a}$, and the converse holds too. If $\alpha \in \mathfrak{a}$ has such a norm, then $\alpha\mathcal{O}_K \subseteq \mathfrak{a}$ have the same index in $\mathcal{O}_K$, so they are equal. We use this test many times. In $\mathbb{Z}[\sqrt{-26}]$ the ideal $\mathfrak{q}$ has norm $3$ by A7, @prop:dede-quadratic-primes. And $a^2 + 26b^2 = 3$ has no solution, so $\mathfrak{q}$ is not principal.

## The norm is multiplicative

::: theorem thm:idfn-norm-multiplicative (The norm is multiplicative)
For all nonzero ideals $\mathfrak{a}$ and $\mathfrak{b}$ of $\mathcal{O}_K$, $\operatorname{N}(\mathfrak{a}\mathfrak{b}) = \operatorname{N}\mathfrak{a} \cdot \operatorname{N}\mathfrak{b}$.
:::

::: lean thm:idfn-norm-multiplicative
:::

A7, @lem:dede-norm, has a proof with one prime factor at a time. The following proof compares the two quotients by one map.

::: proof
By A7, @prop:dede-two-generators, applied to $\mathfrak{a}$ and a nonzero element of $\mathfrak{a}\mathfrak{b} \subseteq \mathfrak{a}$, there is $\alpha \in \mathfrak{a}$ with
$$ \mathfrak{a} = \alpha\mathcal{O}_K + \mathfrak{a}\mathfrak{b} . $$ {#eq:idfn-one-generator}
Consider the homomorphism of groups $\mathcal{O}_K \to \mathfrak{a}/\mathfrak{a}\mathfrak{b}$ that sends $x$ to the coset of $\alpha x$. It is surjective by @eq:idfn-one-generator. Its kernel contains $\mathfrak{b}$, because $\alpha\mathfrak{b} \subseteq \mathfrak{a}\mathfrak{b}$. Conversely let $\alpha x \in \mathfrak{a}\mathfrak{b}$. Multiply @eq:idfn-one-generator by $x$. Then $x\mathfrak{a} \subseteq \mathfrak{a}\mathfrak{b}$, and multiplication by $\mathfrak{a}^{-1}$ gives $x \in \mathfrak{b}$. So the kernel is $\mathfrak{b}$, and $\mathfrak{a}/\mathfrak{a}\mathfrak{b}$ has $\operatorname{N}\mathfrak{b}$ elements. The index of $\mathfrak{a}\mathfrak{b}$ in $\mathcal{O}_K$ is the index of $\mathfrak{a}$ times the index of $\mathfrak{a}\mathfrak{b}$ in $\mathfrak{a}$, which is $\operatorname{N}\mathfrak{a} \cdot \operatorname{N}\mathfrak{b}$.
:::

So $\operatorname{N}\mathfrak{a}$ is the product of the $\operatorname{N}\mathfrak{p}^{v_{\mathfrak{p}}(\mathfrak{a})}$, and the same formula defines the norm of a fractional ideal, a positive rational number. It is multiplicative there too, and $\operatorname{N}(\alpha\mathcal{O}_K) = \lvert \operatorname{N}(\alpha) \rvert$ for all nonzero $\alpha \in K$, as one sees by writing $\alpha$ as a quotient of integers.

The norms limit the primes over $p$. Their norms are powers of $p$ greater than $1$, and their product, each with its exponent in $p\mathcal{O}_K$, is $\operatorname{N}(p\mathcal{O}_K) = p^n$. So at most $n$ primes of $K$ lie over $p$.

::: pitfall pit:idfn-norm-generators
The norm of $(\alpha, \beta)$ divides $\operatorname{N}(\alpha)$ and $\operatorname{N}(\beta)$, but it need not be their greatest common divisor. In $\mathbb{Z}[i]$ the numbers $1 + 2i$ and $1 - 2i$ both have norm $5$, and the ideal that they generate contains $5$ and their sum $2$, so it is $(1)$. Also, ideals with equal norms can differ, as $\mathfrak{p}_3$ and $\mathfrak{p}_3'$ do.
:::

## Finitely many ideals of each norm

::: proposition prop:idfn-finite (Finitely many ideals of bounded norm)
For every $X > 0$ only finitely many ideals $\mathfrak{a}$ of $\mathcal{O}_K$ have $\operatorname{N}\mathfrak{a} \leq X$.
:::

::: lean prop:idfn-finite
:::

The proof is @exr:idfn-finite. Its reason is that $\mathfrak{a}$ contains the number $\operatorname{N}\mathfrak{a}$ (@exr:idfn-norm-inside). For numbers the same statement fails: $\mathbb{Z}[\sqrt 2]$ has infinitely many units, all of norm $\pm 1$.

::: example ex:idfn-cubic-norms (Ideals of small norm in a cubic field)
Let $\theta = \sqrt[3]{2}$ and $K = \mathbb{Q}(\theta)$. Then $\mathcal{O}_K = \mathbb{Z}[\theta]$ by @ex:nrmd-cube-root-10. An ideal of prime norm $p$ is the kernel of a surjective ring homomorphism $\mathbb{Z}[\theta] \to \mathbb{F}_p$, which sends $\theta$ to a root of $x^3 - 2$ in $\mathbb{F}_p$. Each root gives one ideal. Modulo $2$ the only root is $0$, modulo $3$ it is $2$, and modulo $5$ it is $3$. The cubes modulo $7$ are $0, 1, 6$, so no ideal has norm $7$. For the other norms up to $10$ a program finds exactly one ideal each, so there are $9$ ideals of norm at most $10$. @fig:idfn-counting continues the count up to norm $100$.
:::

::: figure fig:idfn-counting {fig=t2-idfn-counting width=0.8}
The number of ideals of norm at most $X$ in $\mathbb{Z}[\sqrt[3]{2}]$ for $X \leq 100$. There are $9$ at $X = 10$, $43$ at $X = 50$ and $82$ at $X = 100$.
:::

The staircase stays near a line through the origin. Chapter 10 proves that this holds for every number field, and it computes the slope.

::: check chk:idfn-norm
1. Find $\operatorname{N}\mathfrak{p}_2$, $\operatorname{N}\mathfrak{p}_3$ and $\operatorname{N}(\mathfrak{p}_2^3\mathfrak{p}_3)$ in $\mathbb{Z}[\sqrt{-5}]$.
2. Find the integers $d_1 \mid d_2$ of @prop:idfn-norm-determinant for the ideals $(2)$ and $(1 + \sqrt{-5})$ of $\mathbb{Z}[\sqrt{-5}]$.
3. Can the ideal $(5, 1 + 2i)$ of $\mathbb{Z}[i]$ have norm $25$?
:::
