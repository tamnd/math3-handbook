---
title: The theorem
---

Let $I_1, \dots, I_k$ be ideals of a commutative ring $R$. Each quotient map $R \to R/I_i$ is a homomorphism. Put them side by side to get the map
$$ \varphi \colon R \to R/I_1 \times R/I_2 \times \dots \times R/I_k , \qquad r \mapsto (r + I_1, r + I_2, \dots, r + I_k) . $$ {#eq:rcrt-map}
The target is the product of the $k$ rings, with the operations in each place, as for two rings in Chapter 1. @sec:rcrt-products studies it in detail. The map $\varphi$ is a ring homomorphism, since each place is one. An element $r$ goes to $0$ exactly when $r$ lies in every $I_i$. So
$$ \ker \varphi = I_1 \cap I_2 \cap \dots \cap I_k . $$
The first isomorphism theorem (@thm:rquo-first-isomorphism) makes $R/(I_1 \cap \dots \cap I_k)$ isomorphic to the image of $\varphi$. The **Chinese remainder theorem for rings** says when the image is everything.

## The Chinese remainder theorem

::: theorem thm:rcrt-crt (Chinese remainder theorem for rings)
Let $I_1, \dots, I_k$ be pairwise coprime ideals of a commutative ring $R$. Then the map $\varphi$ of @eq:rcrt-map is onto, and it induces an isomorphism of rings
$$ R / (I_1 I_2 \cdots I_k) \;\cong\; R/I_1 \times R/I_2 \times \dots \times R/I_k . $$
Here $I_1 \cdots I_k = I_1 \cap \dots \cap I_k$.
:::

::: proof
Fix $i$. By @lem:rcrt-coprime-product, $I_i$ is coprime to the product $P_i = \prod_{j \neq i} I_j$ of the other ideals. So there are $a_i \in I_i$ and $e_i \in P_i$ with $a_i + e_i = 1$. Then
$$ e_i \equiv 1 \pmod{I_i}, \qquad e_i \equiv 0 \pmod{I_j} \text{ for } j \neq i , $$ {#eq:rcrt-ei}
since $e_i = 1 - a_i$, and $e_i$ lies in $P_i \subseteq I_j$ for $j \neq i$. So $\varphi(e_i)$ has $1$ in place $i$ and $0$ in every other place.

Let $(r_1 + I_1, \dots, r_k + I_k)$ be any element of the product. Put
$$ r = r_1 e_1 + r_2 e_2 + \dots + r_k e_k . $$
Modulo $I_i$ every term except $r_i e_i$ is $0$, and $r_i e_i \equiv r_i$. So $\varphi(r) = (r_1 + I_1, \dots, r_k + I_k)$, and $\varphi$ is onto. Its kernel is $I_1 \cap \dots \cap I_k$, which is $I_1 \cdots I_k$ by @prop:rcrt-product-inter. The first isomorphism theorem gives the isomorphism.
:::

::: lean thm:rcrt-crt
:::

The elements $e_i$ do all the work. Their classes modulo $I = I_1 \cdots I_k$ satisfy
$$ e_i^2 = e_i, \qquad e_i e_j = 0 \text{ for } i \neq j, \qquad e_1 + e_2 + \dots + e_k = 1 $$ {#eq:rcrt-idempotents}
in $R/I$. Each equation holds modulo every $I_j$ by @eq:rcrt-ei, so it holds modulo $I$, since $\varphi$ induces a one-to-one map on $R/I$. So the $e_i$ are idempotent elements of $R/I$ (@def:rng-idempotent). In $\mathbb{Z}/15$ they are the numbers $10$ and $6$ of @fig:rcrt-opening.

The elements $e_i$ are unique modulo $I$, since the isomorphism fixes their images. The elements $a_i$ and $e_i$ of $R$ are not unique, but any choice works.

::: example ex:rcrt-x2-minus-1 (A quotient of the rational polynomials)
In $\mathbb{Q}[x]$ the ideals $(x - 1)$ and $(x + 1)$ are coprime, since
$$ \tfrac12 (x + 1) - \tfrac12 (x - 1) = 1 . $$
Their product is $(x^2 - 1)$. Evaluation at $1$ and at $-1$ gives $\mathbb{Q}[x]/(x - 1) \cong \mathbb{Q}$ and $\mathbb{Q}[x]/(x + 1) \cong \mathbb{Q}$ (@prop:pring-factor-theorem). So the theorem gives
$$ \mathbb{Q}[x]/(x^2 - 1) \cong \mathbb{Q} \times \mathbb{Q}, \qquad f \mapsto (f(1), f(-1)) . $$
The elements are $e_1 = \tfrac12 (x + 1)$, with values $(1, 0)$, and $e_2 = \tfrac12 (1 - x)$, with values $(0, 1)$. The class of $a + bx$ goes to $(a + b, a - b)$, and $(s, t)$ comes from $s e_1 + t e_2$.
:::

## The integers

For $R = \mathbb{Z}$ the theorem is the Chinese remainder theorem of F1, now as an isomorphism of rings.

::: corollary cor:rcrt-f1 (The Chinese remainder theorem for the integers)
Let $m_1, \dots, m_k$ be pairwise coprime positive integers, and let $M = m_1 m_2 \cdots m_k$. Then
$$ \mathbb{Z}/M \cong \mathbb{Z}/m_1 \times \mathbb{Z}/m_2 \times \dots \times \mathbb{Z}/m_k $$
as rings, by $x \mapsto (x \bmod m_1, \dots, x \bmod m_k)$. For any integers $a_1, \dots, a_k$ the system
$$ x \equiv a_1 \pmod{m_1}, \quad \dots, \quad x \equiv a_k \pmod{m_k} $$
has a solution, and any two solutions differ by a multiple of $M$.
:::

::: proof
The ideals $m_i \mathbb{Z}$ are pairwise coprime by @ex:rcrt-coprime-z, and their product is $M\mathbb{Z}$. Apply @thm:rcrt-crt. A solution of the system is an $x$ with $\varphi(x) = (a_1, \dots, a_k)$. It exists since $\varphi$ is onto, and two solutions differ by an element of the kernel $M\mathbb{Z}$.
:::

::: lean cor:rcrt-f1
:::

This contains @thm:chinese-remainder and @cor:pc-crt-many of F1. It also contains the isomorphism of groups $\mathbb{Z}/mn \cong \mathbb{Z}/m \times \mathbb{Z}/n$ of A3 (@thm:sdp-crt), since a ring isomorphism respects the addition. The proof gives a method. Since $M_i = M / m_i$ is coprime to $m_i$, it has an inverse $u_i$ modulo $m_i$, and $e_i = u_i M_i$ lies in $M_i \mathbb{Z}$, the product of the other ideals.

::: algorithm alg:rcrt-integers (Rebuild an integer from its remainders)
1. $M \gets m_1 m_2 \cdots m_k$, $x \gets 0$
2. for $i = 1, \dots, k$
3. | $M_i \gets M / m_i$
4. | $u_i \gets$ the inverse of $M_i$ modulo $m_i$, by the extended Euclidean algorithm
5. | if no inverse exists, stop: the moduli are not pairwise coprime
6. | $e_i \gets u_i M_i$
7. | $x \gets x + a_i e_i$
8. return $x \bmod M$
:::

The package `crt` computes with `math/big`, so the products never overflow. A modulus $1$ is skipped, since every integer is $0$ modulo $1$:

```go file=examples/A4/crt/crt.go region=integers
M := big.NewInt(1)
for _, mi := range m {
    M.Mul(M, mi)
}
x := new(big.Int)
for i, mi := range m {
    if mi.Cmp(one) == 0 {
        continue // modulo 1 every number is 0
    }
    Mi := new(big.Int).Quo(M, mi)        // the product of the other moduli
    u := new(big.Int).ModInverse(Mi, mi) // u Mi = 1 mod m_i
    if u == nil {
        return nil, ErrNotCoprime // gcd(Mi, m_i) > 1
    }
    e := u.Mul(u, Mi) // e_i: 1 mod m_i and 0 mod m_j for j != i
    x.Add(x, e.Mul(e, a[i]))
}
return x.Mod(x, M), nil
```

::: example ex:rcrt-sunzi (The problem of Sunzi)
Find $x$ with $x \equiv 2 \pmod 3$, $x \equiv 3 \pmod 5$ and $x \equiv 2 \pmod 7$. Here $M = 105$.

- $M_1 = 35 \equiv 2 \pmod 3$, with inverse $u_1 = 2$, so $e_1 = 70$.
- $M_2 = 21 \equiv 1 \pmod 5$, so $u_2 = 1$ and $e_2 = 21$.
- $M_3 = 15 \equiv 1 \pmod 7$, so $u_3 = 1$ and $e_3 = 15$.

Then $x = 2 \cdot 70 + 3 \cdot 21 + 2 \cdot 15 = 233$, and $233 - 210 = 23$. The numbers $70$, $21$ and $15$ do not depend on the remainders $2$, $3$, $2$, so they solve every system with the moduli $3$, $5$ and $7$.
:::

## The moduli must be coprime

Without the condition $I + J = R$ the map can fail to be onto. @fig:rcrt-not-coprime shows the smallest case, with $R = \mathbb{Z}$ and $I = J = 2\mathbb{Z}$. Then $IJ = 4\mathbb{Z}$, while $I \cap J = 2\mathbb{Z}$.

::: figure fig:rcrt-not-coprime {fig=a4-rcrt-not-coprime width=0.8}
The map $\mathbb{Z}/4 \to \mathbb{Z}/2 \times \mathbb{Z}/2$, $k \mapsto (k \bmod 2, k \bmod 2)$, for the ideals $I = J = 2\mathbb{Z}$, which are not coprime. The classes $0$ and $2$ go to $(0, 0)$, and $1$ and $3$ go to $(1, 1)$. The cells $(0, 1)$ and $(1, 0)$ get nothing.
:::

The map is neither one-to-one nor onto. No other map helps: the two rings are not isomorphic. In $\mathbb{Z}/2 \times \mathbb{Z}/2$ every element $y$ has $y + y = 0$, while in $\mathbb{Z}/4$ the element $1$ has $1 + 1 = 2 \neq 0$. @exr:rcrt-needs-coprime shows that the map $R/(I \cap J) \to R/I \times R/J$ is onto only when $I + J = R$.

::: pitfall pit:rcrt-same-order (Equal sizes are not enough)
The rings $\mathbb{Z}/4$ and $\mathbb{Z}/2 \times \mathbb{Z}/2$ have four elements each, and they are not isomorphic. The theorem needs coprime ideals. For integers, $\mathbb{Z}/mn \cong \mathbb{Z}/m \times \mathbb{Z}/n$ holds exactly when $\gcd(m, n) = 1$. Even the additive groups differ otherwise, since $\mathbb{Z}/mn$ is cyclic and $\mathbb{Z}/m \times \mathbb{Z}/n$ is not.
:::

::: check chk:rcrt-theorem
1. Find the elements $e_1$ and $e_2$ for the moduli $4$ and $9$, and solve $x \equiv 3 \pmod 4$, $x \equiv 7 \pmod 9$.
2. Use the elements of @ex:rcrt-x2-minus-1 to find the polynomial $f$ of degree at most $1$ with $f(1) = 5$ and $f(-1) = 1$.
3. Show that $6 \cdot 10 \cdot 15 = 0$ in $\mathbb{Z}/30$, and explain it with the ideals $2\mathbb{Z}$, $3\mathbb{Z}$ and $5\mathbb{Z}$.
:::
