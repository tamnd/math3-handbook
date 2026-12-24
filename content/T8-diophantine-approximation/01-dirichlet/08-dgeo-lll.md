---
title: The LLL algorithm
---

Minkowski's theorem proves that a short vector exists, but it does not find the vector. The algorithm of A. K. Lenstra, H. W. Lenstra and Lovász finds a vector that is nearly as short [@lenstralenstralovasz1982]. It changes a basis step by step until its vectors are nearly orthogonal.

In this section $b_1, \dots, b_n$ are linearly independent vectors of $\mathbb{R}^d$, and $\Lambda = \mathbb{Z}b_1 + \dots + \mathbb{Z}b_n$. For $d > n$ this lattice has full rank only in its span. We write $|x|$ for $|x|_2$, and $\lambda_1$ is the length of a shortest nonzero vector of $\Lambda$.

## Reduced bases

The Gram-Schmidt process (A1, @thm:gram-schmidt) gives orthogonal vectors $\hat b_i = b_i - \sum_{j<i}\mu_{ij}\hat b_j$ with $\mu_{ij} = (b_i \cdot \hat b_j)/|\hat b_j|^2$. The product of the $|\hat b_i|$ is the covolume of $\Lambda$. For $d > n$ we take this product as the definition. Its square is the determinant of the matrix of all $b_i \cdot b_j$, so it does not depend on the basis.

::: definition def:dgeo-lll (LLL-reduced basis) {lean="none: Mathlib has the Gram-Schmidt process but no reduced bases of lattices"}
The basis $b_1, \dots, b_n$ is an **LLL-reduced basis** of $\Lambda$ if

1. $|\mu_{ij}| \leq \frac12$ for $1 \leq j < i \leq n$;
2. $|\hat b_i|^2 \geq \bigl(\frac34 - \mu_{i,i-1}^2\bigr)|\hat b_{i-1}|^2$ for $2 \leq i \leq n$.
:::

An exchange of $b_{i-1}$ and $b_i$ changes $|\hat b_{i-1}|^2$ to $|\hat b_i|^2 + \mu_{i,i-1}^2|\hat b_{i-1}|^2$. So condition 2 says that no exchange makes $|\hat b_{i-1}|^2$ smaller than $\frac34$ of its value.

::: algorithm alg:dgeo-lll (LLL reduction)
Input: a basis $b_1, \dots, b_n$. Output: an LLL-reduced basis of the same lattice. Start with $k = 2$. While $k \leq n$, do one pass:

1. For $j = k - 1, \dots, 1$ replace $b_k$ by $b_k - tb_j$, where $t$ is an integer nearest to $\mu_{kj}$.
2. If condition 2 holds for $i = k$, replace $k$ by $k + 1$. Otherwise exchange $b_{k-1}$ and $b_k$, and replace $k$ by $\max(k - 1, 2)$.

In the program the indices start at $0$. `Gram` gives $\mu_{ij}$ and $|\hat b_i|^2$ as quotients of integers, and `lovasz` tests condition 2.

```go file=examples/T8/lattices/lattices.go region=lll
// LLL replaces the rows of b by an LLL-reduced basis of the same lattice.
// It returns the number of exchanges and the number of passes.
func LLL(b [][]*big.Int) (swaps, passes int) {
    for k := 1; k < len(b); passes++ {
        for j := k - 1; j >= 0; j-- {
            d, l := Gram(b)
            subtract(b[k], nearest(l[k][j], d[j+1]), b[j])
        }
        if d, l := Gram(b); lovasz(d, l, k) {
            k++
            continue
        }
        b[k-1], b[k] = b[k], b[k-1]
        swaps++
        k = max(k-1, 1)
    }
    return swaps, passes
}
```
:::

::: theorem thm:dgeo-lll (The LLL algorithm) {lean="none: Mathlib has no lattice reduction"}
1. If $b_1, \dots, b_n$ is LLL-reduced, then
$$ |b_1| \leq 2^{(n-1)/2}\lambda_1 , \qquad |b_1| \leq 2^{(n-1)/4}\operatorname{covol}(\Lambda)^{1/n} . $$ {#eq:dgeo-lll-bounds}
2. Let the input be vectors in $\mathbb{Z}^d$ with $|b_i|^2 \leq B$ for all $i$, where $B \geq 1$. Then @alg:dgeo-lll stops with an LLL-reduced basis. It makes at most $\frac{n(n-1)}2 \cdot \frac{\log B}{\log(4/3)}$ exchanges. With $S$ exchanges it makes at most $2S + n - 1$ passes.
:::

::: proof
1\. By the two conditions $|\hat b_i|^2 \geq (\frac34 - \frac14)|\hat b_{i-1}|^2$. So
$$ |b_1|^2 = |\hat b_1|^2 \leq 2^{i-1}|\hat b_i|^2 \qquad (i = 1, \dots, n) . $$ {#eq:dgeo-lll-chain}
Let $x = t_1b_1 + \dots + t_kb_k$ be a vector of $\Lambda$ with $t_k \neq 0$. Its component in the direction $\hat b_k$ is $t_k\hat b_k$, and $t_k$ is an integer. So $|x| \geq |\hat b_k| \geq 2^{-(n-1)/2}|b_1|$. This is the first bound. The product of @eq:dgeo-lll-chain over all $i$ is $|b_1|^{2n} \leq 2^{n(n-1)/2}\operatorname{covol}(\Lambda)^2$, which gives the second one.

2\. Every step keeps the lattice, and at the start of each pass $b_1, \dots, b_{k-1}$ is LLL-reduced. So if the algorithm stops, then the basis is reduced.

For $1 \leq i \leq n$ let $d_i$ be the determinant of the matrix of all $b_j \cdot b_l$ with $j, l \leq i$. It is an integer, and $d_i = |\hat b_1|^2 \cdots |\hat b_i|^2 > 0$. So $d_i \geq 1$. Step 1 changes no $\hat b_i$ and so no $d_i$. An exchange of $b_{k-1}$ and $b_k$ keeps all $d_i$ with $i \neq k - 1$, since the vectors $b_1, \dots, b_i$ generate the same lattice as before. It multiplies $d_{k-1}$ by the quotient of the new and the old $|\hat b_{k-1}|^2$, which is less than $\frac34$ because condition 2 failed. Let $D = d_1 \cdots d_{n-1}$. At the start $d_i \leq B^i$, because $|\hat b_j| \leq |b_j|$. So $D \leq B^{n(n-1)/2}$. After $S$ exchanges $1 \leq D \leq (\frac34)^SB^{n(n-1)/2}$, and this is the bound for $S$.

A pass with no exchange raises $k$ by $1$, and an exchange lowers $k$ by at most $1$. As $k$ goes from $2$ to $n + 1$, at most $S + n - 1$ passes have no exchange.
:::

::: example ex:dgeo-lll-plane (A basis in the plane)
Let $b_1 = (11, 2)$ and $b_2 = (15, 4)$, with covolume $14$. In the first pass $\mu_{21} = \frac{173}{125}$, so $b_2$ becomes $(4, 2)$, and there is an exchange. In the second pass $\mu_{21} = \frac{48}{20}$, so $(11, 2)$ becomes $(3, -2)$, and there is another exchange. In the third pass $\mu_{21} = \frac8{13}$, so $(4, 2)$ becomes $(1, 4)$. The reduced basis is $(3, -2), (1, 4)$ (@fig:dgeo-lll).
:::

::: figure fig:dgeo-lll {fig=t8-dgeo-lll width=0.98}
The bases of @ex:dgeo-lll-plane at the start, after two passes and at the end. The parallelograms have the same area $14$.
:::

## Two uses

::: proposition prop:dgeo-lll-denominator (A common denominator by LLL) {lean="none: Mathlib has no lattice reduction"}
Let $\alpha \in \mathbb{R}^n$ and $0 < \varepsilon < 1$, and let $\delta = 2^{-n(n+1)/4}\varepsilon^{n+1}$. Let $\Lambda$ be the lattice of all $(\delta q, q\alpha - p)$ with $q \in \mathbb{Z}$ and $p \in \mathbb{Z}^n$. The first vector of an LLL-reduced basis of $\Lambda$ has $1 \leq |q| \leq 2^{n(n+1)/4}\varepsilon^{-n}$ and $|q\alpha_i - p_i| \leq \varepsilon$ for all $i$.
:::

::: proof
The lattice has the rank $n + 1$ and the covolume $\delta$. By @eq:dgeo-lll-bounds the vector has at most the length $2^{n/4}\delta^{1/(n+1)} = \varepsilon$. So all errors are at most $\varepsilon$, and $|q| \leq \varepsilon/\delta$. If $q = 0$, then $|p_i| \leq \varepsilon < 1$ for all $i$. So the vector is $0$, a contradiction.
:::

Dirichlet's theorem gives $q \leq \varepsilon^{-n}$. LLL loses the factor $2^{n(n+1)/4}$, but it needs no search. For exact integers we multiply by a large number and round.

::: example ex:dgeo-lll-4109 (Three square roots)
Take the row $(1, 14142136, 17320508, 22360680)$ with $\sqrt2, \sqrt3, \sqrt5$ times $10^7$, and the rows $10^7e_2, 10^7e_3, 10^7e_4$. After $23$ exchanges and $41$ passes the first vector is $-(4109, 36824, -32628, 34120)$. So $q = 4109$. The nearest integers to $q\sqrt2, q\sqrt3, q\sqrt5$ are $5811, 7117, 9188$, with errors below $0.0036$.
:::

The second use is an integer relation. Let $x_1, \dots, x_n$ be real numbers. The rows $(e_i, \lfloor 10^sx_i \rceil)$ generate a lattice in $\mathbb{Z}^{n+1}$, where $\lfloor y \rceil$ is an integer nearest to $y$. A vector of it is $(a, \sum a_i\lfloor 10^sx_i \rceil)$. If it is short, then $a_1x_1 + \dots + a_nx_n$ is close to $0$.

::: example ex:dgeo-lll-polynomial (A polynomial from six decimals)
Is $x = 3.146264$ near a root of a polynomial of degree $4$ with small coefficients? Take $x_i = x^i$ for $i = 0, \dots, 4$ and $s = 6$. The first vector of the reduced basis is $(1, 0, -10, 0, 1, -21)$. So $x^4 - 10x^2 + 1$ is about $-21 \cdot 10^{-6}$. This is a guess and not a proof. The number $\sqrt2 + \sqrt3 = 3.1462643\ldots$ is a root, since its square is $5 + 2\sqrt6$ and $(x^2 - 5)^2 = 24$ is the equation $x^4 - 10x^2 + 1 = 0$.
:::

::: pitfall pit:dgeo-lll-guess (A short vector proves nothing about the numbers)
The algorithm gives an answer for every input, also for numbers with no relation. By Minkowski's theorem some vector has a size of about $(10^s|x|)^{1/n}$ with $x = (x_1, \dots, x_n)$. In @ex:dgeo-lll-polynomial this is about $40$, and the vector found has the length $23.3\ldots$, so six decimals say little. A relation is believable only if the vector is much shorter, and then it still needs a proof.
:::

::: check chk:dgeo-lll
1. Is the basis $(2, 0), (1, 1)$ LLL-reduced?
2. For $n = 2$, which factor does @thm:dgeo-lll allow between $|b_1|$ and $\lambda_1$?
3. In the relation lattice, what do the first $n$ coordinates of a vector do?
:::
