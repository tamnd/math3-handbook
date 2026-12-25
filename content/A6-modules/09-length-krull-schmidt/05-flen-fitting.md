---
title: Fitting's lemma
---

## The decomposition of an endomorphism

Let $f$ be an endomorphism of a module $M$. Its powers give two chains:
$$ \ker f \subseteq \ker f^2 \subseteq \ker f^3 \subseteq \cdots , \qquad f(M) \supseteq f^2(M) \supseteq f^3(M) \supseteq \cdots . $$
If $M$ has finite length, both chains stop, and Fitting showed that $M$ then splits into a part where $f$ is nilpotent and a part where $f$ is invertible [@fitting1933].

::: theorem thm:flen-fitting (Fitting's lemma)
Let $M$ have finite length, and let $f$ be an endomorphism of $M$. There is an $n \geq 0$ with
$$ M = \ker f^n \oplus f^n(M) . $$ {#eq:flen-fitting}
Both summands are mapped into themselves by $f$. On $\ker f^n$, $f$ is nilpotent, and on $f^n(M)$, $f$ is an automorphism.
:::

::: proof
By @thm:flen-finite-length, $M$ is Noetherian and Artinian. So there is an $n$ with $\ker f^m = \ker f^n$ and $f^m(M) = f^n(M)$ for all $m \geq n$. Let $x \in \ker f^n \cap f^n(M)$, say $x = f^n(y)$. Then $f^{2n}(y) = f^n(x) = 0$, so $y \in \ker f^{2n} = \ker f^n$, and $x = f^n(y) = 0$. Next let $m \in M$. Since $f^n(m) \in f^n(M) = f^{2n}(M)$, there is a $y$ with $f^n(m) = f^{2n}(y)$. Then
$$ m = \bigl(m - f^n(y)\bigr) + f^n(y) , $$
with the first term in $\ker f^n$ and the second in $f^n(M)$. So the sum is direct and equal to $M$.

If $f^n(x) = 0$, then $f^n(f(x)) = 0$, and $f(f^n(M)) = f^{n+1}(M) \subseteq f^n(M)$. So $f$ maps both summands into themselves, and $f^n$ is $0$ on $\ker f^n$. On $f^n(M)$, $f$ is onto, since $f(f^n(M)) = f^{n+1}(M) = f^n(M)$, and it is injective, since $\ker f \cap f^n(M) \subseteq \ker f^n \cap f^n(M) = 0$.
:::

::: lean thm:flen-fitting
:::

::: example ex:flen-fitting-matrix (A $3 \times 3$ matrix)
Let $A = \begin{bmatrix} 2 & 1 & 1 \\ 0 & 0 & 1 \\ 0 & 0 & 0 \end{bmatrix}$ act on $\mathbb{Q}^3$. Then $A^2 = \begin{bmatrix} 4 & 2 & 3 \\ 0 & 0 & 0 \\ 0 & 0 & 0 \end{bmatrix}$ and $A^3 = 2A^2$. The ranks of $A, A^2, A^3$ are $2, 1, 1$, so the chains stop at $n = 2$, and
$$ \ker A^2 = \{(a, b, c) : 4a + 2b + 3c = 0\} , \qquad A^2(\mathbb{Q}^3) = \mathbb{Q}e_1 . $$
On the plane $\ker A^2$, with the basis $u = (0, 3, -2)$ and $Au = (1, -2, 0)$, $A$ maps $u \mapsto Au \mapsto 0$. On the line $\mathbb{Q}e_1$, $A$ is multiplication by $2$. In the basis $u, Au, e_1$ the matrix is the block matrix with $\begin{bmatrix} 0 & 0 \\ 1 & 0 \end{bmatrix}$ and $\begin{bmatrix} 2 \end{bmatrix}$.
:::

@fig:flen-fitting shows the two chains. Over a field the chains are read from ranks: $\dim f^k(V)$ is the rank $r_k$ of $A^k$, and $\dim \ker f^k = d - r_k$.

::: figure fig:flen-fitting {fig=a6-flen-fitting width=0.9}
The chains for the matrix $A$ of @ex:flen-fitting-matrix. Left: the dimensions $1, 2, 2, \dots$ of $\ker A^k$ go up and stop at $k = 2$. Right: the dimensions $2, 1, 1, \dots$ of $A^k(\mathbb{Q}^3)$ go down and stop at $k = 2$. From $k = 2$ on, the kernel and the image meet only in $0$, and together they span $\mathbb{Q}^3$.
:::

::: algorithm alg:flen-fitting (The Fitting decomposition by ranks) {lean="none: this library has not stated the loop on the ranks yet"}
Input: a $d \times d$ matrix $A$ over $\mathbb{Q}$. Output: the $n$ of @eq:flen-fitting, and bases of $\ker A^n$ and $A^n(\mathbb{Q}^d)$.

1. $P \gets I$, $r_0 \gets d$, $k \gets 0$
2. repeat: $P \gets PA$, $k \gets k + 1$, $r_k \gets \operatorname{rank} P$, until $r_k = r_{k-1}$
3. $n \gets k - 1$, and $P \gets A^n$
4. return $n$, a basis of the null space of $P$, and a basis of the column space of $P$
:::

If $A^{k+1}(V) = A^k(V)$, then $A^{k+2}(V) = A(A^{k+1}(V)) = A^{k+1}(V)$, so the images stop as soon as two ranks agree, and the kernels stop with them. Since $r_k$ goes down at each step before that, $n \leq d$. The function `Fitting` in `examples/A6/length` follows the algorithm with exact rational numbers:

```go file=examples/A6/length/length.go region=fitting
p := identity(d)
rank := d
for {
    next := mul(p, a)
    r := Rank(next)
    if r == rank {
        break // the images stop, and p is A^n
    }
    n++
    p, rank = next, r
}
```

## Indecomposable modules

::: definition def:flen-indecomposable (Indecomposable module)
A module $M$ is **indecomposable** when $M \neq 0$, and $M = N \oplus K$ implies $N = 0$ or $K = 0$.
:::

::: lean def:flen-indecomposable
:::

By @thm:lmod-summands-idempotents, $M \neq 0$ is indecomposable exactly when $0$ and $1$ are the only idempotents of $\operatorname{End}_R(M)$. A simple module is indecomposable. So is $\mathbb{Z}$, since two nonzero subgroups $a\mathbb{Z}$ and $b\mathbb{Z}$ have a meet that contains $ab \neq 0$. The group $\mathbb{Z}/6 \cong \mathbb{Z}/2 \oplus \mathbb{Z}/3$ is not, and multiplication by $3$ is an idempotent of $\operatorname{End}(\mathbb{Z}/6)$, since $9 = 3$ in $\mathbb{Z}/6$.

::: corollary cor:flen-nilpotent-or-unit (Nilpotent or invertible)
Let $M$ be indecomposable of finite length. Then each endomorphism of $M$ is nilpotent or an automorphism.
:::

::: proof
In @eq:flen-fitting one summand is $0$. If $f^n(M) = 0$, then $f$ is nilpotent. If $\ker f^n = 0$, then $M = f^n(M)$, and $f$ is an automorphism.
:::

::: lean cor:flen-nilpotent-or-unit
:::

The finite length is needed. On the indecomposable module $\mathbb{Z}$, multiplication by $2$ is neither nilpotent nor onto. Its chains never stop: $\ker 2^k = 0$ for all $k$, and the images $2^k\mathbb{Z}$ go down for ever.

::: check chk:flen-fitting
1. Find the Fitting decomposition of $\mathbb{Z}/12$ for multiplication by $2$.
2. Let $A = \begin{bmatrix} 0 & 1 \\ 0 & 1 \end{bmatrix}$ over $\mathbb{Q}$. Find $n$, $\ker A^n$ and $A^n(\mathbb{Q}^2)$.
3. Show that $\mathbb{Q}$, as a $\mathbb{Z}$-module, is indecomposable.
:::
