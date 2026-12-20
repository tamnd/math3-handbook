---
title: Coprime ideals
---

In F1 two integers $m$ and $n$ are coprime when $\gcd(m, n) = 1$. Bézout's identity then gives integers $u$ and $v$ with $um + vn = 1$. In the language of ideals, $um$ lies in $m\mathbb{Z}$, $vn$ lies in $n\mathbb{Z}$, and their sum is $1$. So $m\mathbb{Z} + n\mathbb{Z}$ contains $1$, and it is all of $\mathbb{Z}$. This form of the condition makes sense in every ring.

## The definition

::: definition def:rcrt-coprime (Coprime ideals)
Let $R$ be a commutative ring. Two ideals $I$ and $J$ of $R$ are **coprime ideals** when $I + J = R$. Ideals $I_1, \dots, I_k$ are pairwise coprime when $I_i + I_j = R$ for all $i \neq j$.
:::

::: lean def:rcrt-coprime
:::

The sum $I + J$ is an ideal (@prop:rng-ideal-operations), and an ideal that contains $1$ is the whole ring. So $I$ and $J$ are coprime exactly when there are elements $a \in I$ and $b \in J$ with
$$ a + b = 1 . $$ {#eq:rcrt-one}
The elements $a$ and $b$ are the tools of the whole chapter. Modulo $I$ the element $b = 1 - a$ is $1$, and modulo $J$ it is $0$. In the same way $a$ is $0$ modulo $I$ and $1$ modulo $J$.

::: example ex:rcrt-coprime-z (Coprime ideals of the integers)
In $\mathbb{Z}$ the sum $m\mathbb{Z} + n\mathbb{Z}$ is $d\mathbb{Z}$ with $d = \gcd(m, n)$ (@prop:rng-ideal-operations). So $m\mathbb{Z}$ and $n\mathbb{Z}$ are coprime exactly when $\gcd(m, n) = 1$, and the definition agrees with F1. For $m = 6$ and $n = 35$ we can take $a = 36$ and $b = -35$, since $36 - 35 = 1$.
:::

@fig:rcrt-coprime draws the two ideals of the example and their sum on the number line.

::: figure fig:rcrt-coprime {fig=a4-rcrt-coprime width=0.95}
The ideals $6\mathbb{Z}$ and $35\mathbb{Z}$ on the top two lines, and their sum on the bottom line, between $-6$ and $42$. The dashed lines start at $36$ in $6\mathbb{Z}$ and at $35$ in $35\mathbb{Z}$, and they meet at $36 - 35 = 1$. Since the sum contains $1$, it contains every integer.
:::

::: example ex:rcrt-coprime-poly (Coprime ideals of polynomial rings)
1. Let $F$ be a field, and let $a \neq b$ in $F$. The ideals $(x - a)$ and $(x - b)$ of $F[x]$ are coprime, since $(x - a) - (x - b) = b - a$ is a unit of $F$. Divide by $b - a$ to get the form @eq:rcrt-one.
2. More generally, $F[x]$ is a PID, and $(f) + (g) = (\gcd(f, g))$ by @prop:ufd-pid-bezout. So $(f)$ and $(g)$ are coprime exactly when $f$ and $g$ have no common factor of positive degree.
3. In $\mathbb{Z}[x]$ the ideals $(x)$ and $(x - 1)$ are coprime, since $x - (x - 1) = 1$. The ideals $(x)$ and $(x - 2)$ are not coprime. Their sum is $(x, 2)$, and every element of $(x, 2)$ has an even constant term.
:::

Part 3 shows a difference between rings. The polynomials $x$ and $x - 2$ have no common factor in $\mathbb{Z}[x]$ except $\pm 1$, but the ideals they generate are not coprime.

::: pitfall pit:rcrt-gcd (A gcd of 1 is not enough)
In a PID, $(a) + (b) = (\gcd(a, b))$, so coprime ideals are the same as elements with gcd $1$. In other rings this fails. In $\mathbb{Z}[x]$ the elements $2$ and $x$ have gcd $1$, since $\mathbb{Z}[x]$ is a UFD and they share no irreducible factor. But $(2) + (x) = (2, x)$ is not all of $\mathbb{Z}[x]$. No polynomials $u$ and $v$ give $2u + xv = 1$, since the constant term of the left side is even.
:::

## Coprime to a product

Maximal ideals give many coprime pairs. A product of ideals that are each coprime to $I$ is again coprime to $I$.

::: lemma lem:rcrt-coprime-product (Sums and products of coprime ideals)
Let $I$, $J$, $J_1, \dots, J_k$ be ideals of a commutative ring $R$.

1. Two different maximal ideals are coprime.
2. If $I$ is coprime to each of $J_1, \dots, J_k$, then $I$ is coprime to the product $J_1 J_2 \cdots J_k$ and to the intersection $J_1 \cap \dots \cap J_k$.
3. If $I$ and $J$ are coprime, then $I^m$ and $J^n$ are coprime for all $m, n \geq 1$.
:::

::: proof
1. Let $M \neq N$ be maximal. Then $M \subseteq M + N$. If $M + N = M$, then $N \subseteq M$, and $N = M$ since $N$ is maximal. So $M + N$ is an ideal that contains $M$ and is larger than $M$, and $M + N = R$ by the definition of a maximal ideal (@def:rquo-maximal-ideal).
2. For each $i$ write $1 = a_i + b_i$ with $a_i \in I$ and $b_i \in J_i$. Multiply the $k$ equations:
   $$ 1 = (a_1 + b_1)(a_2 + b_2) \cdots (a_k + b_k) . $$
   Expand the product. Each term except $b_1 b_2 \cdots b_k$ has a factor $a_i$, so it lies in $I$. The term $b_1 \cdots b_k$ lies in $J_1 \cdots J_k$. So $1 \in I + J_1 \cdots J_k$. The product lies in the intersection (@prop:rng-ideal-operations), so $1 \in I + (J_1 \cap \dots \cap J_k)$ as well.
3. Apply part 2 to $I$ and $n$ copies of $J$: then $I$ and $J^n$ are coprime. Apply part 2 again to $J^n$ and $m$ copies of $I$.
:::

::: lean lem:rcrt-coprime-product
:::

## Products and intersections

For any ideals, $IJ \subseteq I \cap J$ (@prop:rng-ideal-operations). The inclusion can be strict. In $\mathbb{Z}$, $4\mathbb{Z} \cdot 6\mathbb{Z} = 24\mathbb{Z}$, while $4\mathbb{Z} \cap 6\mathbb{Z} = 12\mathbb{Z}$, the multiples of the least common multiple. For coprime ideals the two are equal.

::: proposition prop:rcrt-product-inter (Product and intersection of coprime ideals)
Let $I$ and $J$ be coprime ideals of a commutative ring $R$. Then $IJ = I \cap J$. More generally, if $I_1, \dots, I_k$ are pairwise coprime, then
$$ I_1 I_2 \cdots I_k = I_1 \cap I_2 \cap \dots \cap I_k . $$
:::

::: proof
We know $IJ \subseteq I \cap J$. Let $c \in I \cap J$, and write $1 = a + b$ with $a \in I$ and $b \in J$. Then
$$ c = c \cdot 1 = ca + cb . $$
The term $ca = ac$ lies in $IJ$, since $a \in I$ and $c \in J$. The term $cb$ lies in $IJ$, since $c \in I$ and $b \in J$. So $c \in IJ$.

For $k$ ideals we use induction on $k$. The case $k = 2$ is done. Let $k \geq 3$, and assume $I_1 \cdots I_{k-1} = I_1 \cap \dots \cap I_{k-1}$. By @lem:rcrt-coprime-product, $I_k$ is coprime to the product $I_1 \cdots I_{k-1}$. The case $k = 2$ gives
$$ I_1 \cdots I_{k-1} I_k = (I_1 \cdots I_{k-1}) \cap I_k = I_1 \cap \dots \cap I_k . $$
:::

::: lean prop:rcrt-product-inter
:::

In $\mathbb{Z}$ the proposition says that $\operatorname{lcm}(m, n) = mn$ when $\gcd(m, n) = 1$. In $F[x]$ it says that if $f$ and $g$ have no common factor, then every common multiple of $f$ and $g$ is a multiple of $fg$.

::: check chk:rcrt-coprime
1. Find $a \in 15\mathbb{Z}$ and $b \in 22\mathbb{Z}$ with $a + b = 1$.
2. Are the ideals $(x^2 + 1)$ and $(x + 1)$ of $\mathbb{Q}[x]$ coprime? Are the ideals $(x^2 - 1)$ and $(x + 1)$ coprime?
3. In $\mathbb{Z}$, compute $IJ$ and $I \cap J$ for $I = 10\mathbb{Z}$ and $J = 15\mathbb{Z}$, and for $I = 10\mathbb{Z}$ and $J = 21\mathbb{Z}$.
:::
