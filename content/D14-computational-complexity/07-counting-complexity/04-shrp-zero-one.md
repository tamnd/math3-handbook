---
title: Entries 0 and 1
---

For a matrix with the entries $0$ and $1$ nothing cancels in the permanent. The hardness stays.

::: theorem thm:shrp-zero-one (Valiant) {lean="none: Mathlib has the permanent, but no reductions in polynomial time"}
The permanent of matrices with entries $0$ and $1$ is #P-complete. So the number of perfect matchings of a bipartite graph is #P-complete.
:::

This is [[valiant-permanent-theorem|**Valiant's theorem on the permanent**]] [@valiant1979]. The proof changes the matrix $M_\varphi$ in two steps. Modulo a large power of $2$ the entry $-1$ becomes a large positive number. Then large weights are built from arcs of weight $1$.

## Weights from single arcs

Let $w \geq 2$ be a number with the binary digits $w = \sum_{i=0}^{k} w_i 2^i$ and $w_k = 1$. Let an arc from $u$ to $v$ have the weight $w$; here $u = v$ is allowed. Replace it as follows (@fig:shrp-weights). Take a chain of new vertices $a_k, \dots, a_0$. From $a_i$ to $a_{i-1}$ there are two ways: a direct arc, and a way through one more new vertex $b_i$. Add an arc $a_0 \to v$, and an arc $u \to a_i$ for each digit $w_i = 1$. All arcs have the weight $1$, and each of the $2k + 1$ new vertices has a loop of weight $1$.

::: figure fig:shrp-weights {fig=d14-shrp-weights width=0.85}
Six ways from $u$ to $v$. The number at a vertex $a_i$ is the number of ways from there to $v$. All vertices except $u$ and $v$ have loops, which are drawn small.
:::

::: lemma lem:shrp-weights (A weight in binary) {lean="none: a statement about cycle covers of graphs with weights"}
This replacement does not change the total weight of the cycle covers.
:::

::: proof
Look at the covers of the new graph. No cycle lies completely in the new vertices, except the loops, because all other arcs between new vertices lead toward $a_0$. So if a cover does not use an arc from $u$ to a new vertex, all new vertices use their loops. These covers correspond to the old covers without the arc from $u$ to $v$ of weight $w$. Otherwise the cover contains one path from $u$ through some of the new vertices to $v$. The new vertices that are not on the path use their loops. There are $2^i$ ways from $a_i$ to $a_0$, so there are $\sum_i w_i 2^i = w$ paths. These covers together have the same weight as the old covers with the arc.
:::

The program builds the chain from the end $a_0$ upward. A value of the type `graph` is a square matrix of weights that can grow. The method `add` gives it new vertices and returns the first of them, and `arc` adds a weight to one entry.

```go file=examples/D14/counting/valiant.go region=weight
// weight joins u to v with the weight w by arcs of the weight 1. The vertices a_k, ..., a_0 form a
// chain with two ways from a_i to a_(i-1), so there are 2^i ways from a_i to a_0.
func (g *graph) weight(u, v int, w uint64) {
    if w <= 1 {
        g.arc(u, v, int64(w))
        return
    }
    a := g.add(1) // a_0
    g.arc(a, a, 1)
    g.arc(a, v, 1)
    for ; w > 0; w >>= 1 {
        if w&1 == 1 {
            g.arc(u, a, 1)
        }
        if w > 1 {
            b := g.add(2) // the next vertex of the chain, and one for the second way
            g.arc(b, b, 1)
            g.arc(b+1, b+1, 1)
            g.arc(b, a, 1)
            g.arc(b, b+1, 1)
            g.arc(b+1, a, 1)
            a = b
        }
    }
}
```

::: proof {of=thm:shrp-zero-one}
By @ex:shrp-members the function is in $\mathrm{\#P}$. By @thm:shrp-sharp-sat it is enough to find the number $s$ of satisfying assignments of a formula $\varphi$ with $m \geq 1$ clauses of three literals. If $d$ variables occur in no clause, remove them and multiply the result by $2^d$ at the end. So let each of the $n$ variables occur in a clause, and $n \leq 3m$.

*The modulus.* We have $s \leq 2^n \leq 2^{3m}$, so $0 \leq 4^{3m} s \leq 2^{9m}$. Put $N = 9m + 1$. Then $4^{3m} s$ is less than $2^N$. Let $M'$ be the matrix $M_\varphi$ with $2^N - 1$ in the place of each $-1$. A permanent is a sum of products of entries, so $\operatorname{perm} M' \equiv \operatorname{perm} M_\varphi = 4^{3m} s$ modulo $2^N$.

*The weights.* All entries of $M'$ are at least $0$. Replace each entry $w \geq 2$ with the chain of @lem:shrp-weights. The result is a matrix $M''$ with the entries $0$ and $1$ and $\operatorname{perm} M'' = \operatorname{perm} M'$. An entry $2^N - 1$ needs $2N - 1 = 18m + 1$ new vertices, and an entry $2$ or $3$ needs three. Each of the $3m$ junctions has three entries $-1$, one entry $2$ and one entry $3$. No other entry is more than $1$, since each variable occurs. So $M''$ has at most $19m + n + 3m \, (3(18m + 1) + 6)$ rows, a polynomial in $m$.

*The answer.* Ask for $\operatorname{perm} M''$, take the remainder modulo $2^N$, and divide by $4^{3m}$. The result is $s$.
:::

::: example ex:shrp-zero-one (The numbers for one clause)
For $x_1 \vee x_2 \vee x_3$ we have $m = 1$ and $N = 10$. An entry $1023$ needs $19$ new vertices, so $M''$ has $19 + 3 \cdot (3 \cdot 19 + 6) = 208$ rows. Its permanent has $58$ binary digits. The last ten are $0111000000$, which is $448 = 64 \cdot 7$.
:::

This reduction is not parsimonious, since other digits stand before the count $s$. Let there be a parsimonious reduction from $\mathrm{\#3SAT}$ to the permanent of matrices with entries $0$ and $1$. Then a formula is satisfiable exactly if a bipartite graph has a perfect matching. This is decided in polynomial time, so $\mathrm{P} = \mathrm{NP}$ would follow.

## A random line

For the permanent modulo a prime an algorithm for most matrices gives one for all. This is due to R. J. Lipton [@lipton1991]. Let $\mathbb{F}_p$ be the field with $p$ elements for a prime $p$.

::: theorem thm:shrp-lipton (Lipton) {lean="none: a statement about random matrices; the last step is Lagrange.interpolate in Mathlib"}
Let $n \geq 1$, let $p > n + 1$ be a prime, and let $\beta$ be a function that agrees with the permanent on all $n \times n$ matrices over $\mathbb{F}_p$ except a fraction $\delta$ of them. Let $A$ be any $n \times n$ matrix over $\mathbb{F}_p$. Choose $R$ uniformly among all these matrices, and put $v_t = \beta(A + tR)$ for $t = 1, \dots, n + 1$. Then
$$ \operatorname{perm} A = \sum_{t=1}^{n+1} (-1)^{t-1} \binom{n+1}{t} \, v_t \qquad \text{in } \mathbb{F}_p $$ {#eq:shrp-lipton}
with probability at least $1 - (n+1)\delta$. For $\delta \leq \frac{1}{3(n+1)}$ this is at least $\frac23$.
:::

The matrices $A + tR$ lie on a line through $A$ (@fig:shrp-line).

::: figure fig:shrp-line {fig=d14-shrp-line width=0.95}
A line of matrices over $\mathbb{F}_5$ with the permanents of its five points. The point $t = 0$ is the given matrix, and the four others are random.
:::

::: proof
For $t \neq 0$ in $\mathbb{F}_p$ the map $R \mapsto A + tR$ is a bijection of the set of all $n \times n$ matrices. So $A + tR$ is uniform. The numbers $1, \dots, n + 1$ are not $0$ in $\mathbb{F}_p$, since $p > n + 1$. So for each $t$ the value $v_t$ is wrong with probability $\delta$. By the union bound all $n + 1$ values are right with probability at least $1 - (n+1)\delta$.

Let all values be right. The function $h(t) = \operatorname{perm}(A + tR)$ is a sum of products of $n$ factors of the form $a + tr$, so it is a polynomial of degree at most $n$. The difference $h(t+1) - h(t)$ of a polynomial of degree $d \geq 1$ has a degree of at most $d - 1$, and the difference of a constant is $0$. So after $n + 1$ differences we get $0$:
$$ \sum_{t=0}^{n+1} (-1)^{n+1-t} \binom{n+1}{t} \, h(t) = 0 . $$
Multiply by $(-1)^{n+1}$ and solve for $h(0) = \operatorname{perm} A$. This is @eq:shrp-lipton.
:::

::: example ex:shrp-lipton (A line modulo 5)
Let $n = 3$ and $p = 5$, so $p > n + 1$. Take
$$ A = \begin{pmatrix} 1 & 1 & 0 \\ 0 & 1 & 1 \\ 1 & 0 & 0 \end{pmatrix} , \qquad R = \begin{pmatrix} 2 & 0 & 3 \\ 3 & 2 & 4 \\ 2 & 2 & 1 \end{pmatrix} . $$
The permanents at $t = 1, 2, 3, 4$ are $2, 1, 3, 3$. The formula gives $4 \cdot 2 - 6 \cdot 1 + 4 \cdot 3 - 3 = 11 \equiv 1$. This is $\operatorname{perm} A = 1$.
:::

::: corollary cor:shrp-average (Hard on most matrices) {lean="none: a statement about machines with coins"}
Let $M$ be a probabilistic machine in polynomial time that gets a prime $p$ and an $n \times n$ matrix over $\mathbb{F}_p$. Assume that for all $n \geq 1$ and all primes $p$ with $n + 1 < p \leq 32n^2$, it finds the permanent of a uniformly random matrix with probability at least $1 - \frac{1}{4(n+1)}$. Then a probabilistic machine in polynomial time computes the permanent of each matrix with entries $0$ and $1$ with probability at least $\frac23$.
:::

::: proof
Use @eq:shrp-lipton modulo several primes whose product is more than $n! \geq \operatorname{perm} A$, and put the remainders together. This is only the idea. The complete proof is @exr:shrp-average. It has three more points: fair coins give only nearly uniform matrices, there must be enough primes between $n + 1$ and $32 n^2$, and all remainders must be right at the same time.
:::

With @thm:shrp-zero-one this says: if the permanent is easy for most matrices, then each function in $\mathrm{\#P}$ is easy for all inputs, with coins. @exr:shrp-lipton-half shows that much less than most is enough.

The permanent has a second property of this kind. A function is [[downward-self-reducible|**downward self-reducible**]] if a machine computes it in polynomial time from its own values at shorter words. For the permanent we expand along the first row:
$$ \operatorname{perm} M = \sum_{j=1}^{n} m_{1j} \operatorname{perm} M_{1j} , $$ {#eq:shrp-expand}
where $M_{1j}$ is $M$ without the row $1$ and the column $j$. This follows from @eq:shrp-permanent if we sort the permutations by $j = \sigma(1)$. So $n$ questions about matrices with $n - 1$ rows are enough. Chapter 10 uses polynomials on a line in a similar way.

## Permanents as determinants

For two rows a permanent becomes a determinant if we change one sign, and @ex:shrp-no-signs shows that signs are not enough for three rows. We may take a larger matrix, whose entries are polynomials of degree at most $1$ in the $x_{ij}$ with rational coefficients, and ask for the least number of rows for which its determinant is $\operatorname{perm}(x_{ij})$. If this number were at most a polynomial in $n$, and the matrices were computable in polynomial time, then $\mathrm{P} = \mathrm{NP}$ would follow.

Three preprints of 2026 claim such bounds. None of them is refereed, and nothing in this book rests on them. The first, dated September 24, is about determinants over the complex numbers that equal the permanent of an $n \times n$ matrix or only approximate it. It claims that they need at least a constant times $n^3$ rows [@openai2026aq]. The other two are dated November 24 and speak about circuits with the gates $+$ and $\times$. One claims that Valiant's classes $\mathrm{VP}$ and $\mathrm{VNP}$, which are models of $\mathrm{P}$ and $\mathrm{\#P}$ for polynomials [@valiant1979b], are different over every field [@openai2026as]. The other claims a lower bound for the circuits of the permanent that is larger than each polynomial, over fields of a characteristic other than $2$ [@openai2026ap].

::: check chk:shrp-zero-one
1. Draw the chain for the weight $w = 5$. How many new vertices does it have? Count the ways from $u$ to $v$.
2. Why must the modulus in the proof of @thm:shrp-zero-one be larger than $4^{3m} s$? What do we know if the modulus is $2^{6m}$?
3. What goes wrong in @thm:shrp-lipton if $p = n + 1$?
:::
