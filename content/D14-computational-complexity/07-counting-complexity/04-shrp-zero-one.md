---
title: Entries 0 and 1
---

A matrix with the entries $0$ and $1$ is a bipartite graph. Its permanent counts the perfect matchings, and there is nothing to cancel. The hardness stays.

::: theorem thm:shrp-zero-one (Valiant) {lean="none: Mathlib has the permanent, but no reductions in polynomial time"}
The permanent of matrices with entries $0$ and $1$ is #P-complete. So the number of perfect matchings of a bipartite graph is #P-complete.
:::

This is [[valiant-permanent-theorem|**Valiant's theorem on the permanent**]] [@valiant1979]. The proof changes the matrix $M_\varphi$ in two steps. First we compute modulo a power of $2$ that is larger than the result. Then $-1$ becomes a large positive number. Second, we write large weights in binary and build them from arcs of weight $1$.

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

The program builds the chain from the end $a_0$ upward.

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

*The modulus.* We have $s \leq 2^n \leq 2^{3m}$, so $0 \leq 4^{3m} s \leq 2^{9m}$. Put $N = 9m + 1$. Then $4^{3m} s$ is less than $2^N$. Let $M'$ be the matrix $M_\varphi$ with $2^N - 1$ in the place of each $-1$. A permanent is a sum of products of entries, so
$$ \operatorname{perm} M' \equiv \operatorname{perm} M_\varphi = 4^{3m} s \pmod{2^N} . $$

*The weights.* All entries of $M'$ are at least $0$. Replace each entry $w \geq 2$ with the chain of @lem:shrp-weights. The result is a matrix $M''$ with the entries $0$ and $1$ and $\operatorname{perm} M'' = \operatorname{perm} M'$. An entry $2^N - 1$ needs $2N - 1 = 18m + 1$ new vertices, and an entry $2$ or $3$ needs three. Each of the $3m$ junctions has three entries $-1$, one entry $2$ and one entry $3$. No other entry is more than $1$, since each variable occurs. So $M''$ has at most
$$ 19m + n + 3m \, (3(18m + 1) + 6) $$
rows, a polynomial in $m$.

*The answer.* Ask for $\operatorname{perm} M''$, take the remainder modulo $2^N$, and divide by $4^{3m}$. The result is $s$.
:::

::: example ex:shrp-zero-one (The numbers for one clause)
For $x_1 \vee x_2 \vee x_3$ we have $m = 1$ and $N = 10$. An entry $1023$ needs $19$ new vertices, so $M''$ has $19 + 3 \cdot (3 \cdot 19 + 6) = 208$ rows. Its permanent has $58$ binary digits. The last ten are $0111000000$, which is $448 = 64 \cdot 7$.
:::

This reduction is not parsimonious: the count $s$ stands in the middle of the binary digits of $\operatorname{perm} M''$, and other digits stand before it. If there were a parsimonious reduction from $\mathrm{\#3SAT}$ to the permanent of matrices with entries $0$ and $1$, then $\mathrm{P} = \mathrm{NP}$: a formula would be satisfiable exactly if a bipartite graph has a perfect matching, and this is decided in polynomial time.

## A random line

Hardness means that a few matrices are difficult. R. J. Lipton found that for the permanent modulo a prime an algorithm for most matrices gives one for all [@lipton1991]. Let $\mathbb{F}_p$ be the field with $p$ elements for a prime $p$.

::: theorem thm:shrp-lipton (Lipton) {lean="none: a statement about random matrices; the last step is Lagrange.interpolate in Mathlib"}
Let $n \geq 1$, let $p > n + 1$ be a prime, and let $\beta$ be a function that agrees with the permanent on all $n \times n$ matrices over $\mathbb{F}_p$ except a fraction $\delta$ of them. Let $A$ be any $n \times n$ matrix over $\mathbb{F}_p$. Choose $R$ uniformly among all these matrices, and put $v_t = \beta(A + tR)$ for $t = 1, \dots, n + 1$. Then
$$ \operatorname{perm} A = \sum_{t=1}^{n+1} (-1)^{t-1} \binom{n+1}{t} \, v_t \qquad \text{in } \mathbb{F}_p $$ {#eq:shrp-lipton}
with probability at least $1 - (n+1)\delta$. For $\delta \leq \frac{1}{3(n+1)}$ this is at least $\frac23$.
:::

The matrices $A + tR$ lie on a line through $A$ (@fig:shrp-line). Each point of the line except $A$ is a random matrix. On the line the permanent is a polynomial in one variable of small degree, so its values at the other points determine the value at $A$.

::: figure fig:shrp-line {fig=d14-shrp-line width=0.95}
A line of matrices over $\mathbb{F}_5$ with the permanents of its five points. The point $t = 0$ is the given matrix, and the four others are random.
:::

::: proof
For $t \neq 0$ in $\mathbb{F}_p$ the map $R \mapsto A + tR$ is a bijection of the set of all $n \times n$ matrices. So $A + tR$ is uniform. The numbers $1, \dots, n + 1$ are not $0$ in $\mathbb{F}_p$, since $p > n + 1$. So for each $t$ the value $v_t$ is wrong with probability $\delta$. By the union bound all $n + 1$ values are right with probability at least $1 - (n+1)\delta$. The matrices $A + tR$ for different $t$ are not independent, but the union bound does not need this.

Let all values be right. The function $h(t) = \operatorname{perm}(A + tR)$ is a sum of products of $n$ factors of the form $a + tr$, so it is a polynomial of degree at most $n$. The difference $h(t+1) - h(t)$ of a polynomial of degree $d \geq 1$ has a degree of at most $d - 1$, and the difference of a constant is $0$. So after $n + 1$ differences we get $0$:
$$ \sum_{t=0}^{n+1} (-1)^{n+1-t} \binom{n+1}{t} \, h(t) = 0 . $$
Multiply by $(-1)^{n+1}$ and solve for $h(0) = \operatorname{perm} A$. This is @eq:shrp-lipton.
:::

::: example ex:shrp-lipton (A line modulo 5)
Let $n = 3$ and $p = 5$, so $p > n + 1$. Take
$$ A = \begin{pmatrix} 1 & 1 & 0 \\ 0 & 1 & 1 \\ 1 & 0 & 0 \end{pmatrix} , \qquad R = \begin{pmatrix} 2 & 0 & 3 \\ 3 & 2 & 4 \\ 2 & 2 & 1 \end{pmatrix} . $$
The permanents at $t = 1, 2, 3, 4$ are $2, 1, 3, 3$. The formula gives $4 \cdot 2 - 6 \cdot 1 + 4 \cdot 3 - 3 = 11 \equiv 1$. This is $\operatorname{perm} A = 1$.
:::

The theorem speaks about one prime. Several primes together give the permanent itself.

::: corollary cor:shrp-average (Hard on most matrices) {lean="none: a statement about machines with coins"}
Let $M$ be a probabilistic machine in polynomial time that gets a prime $p$ and an $n \times n$ matrix over $\mathbb{F}_p$. Assume that for all $n \geq 1$ and all primes $p$ with $n + 1 < p \leq 32n^2$, it finds the permanent of a uniformly random matrix with probability at least $1 - \frac{1}{4(n+1)}$. Then a probabilistic machine in polynomial time computes the permanent of each matrix with entries $0$ and $1$ with probability at least $\frac23$.
:::

::: proof
Let $A$ have $n$ rows. *One prime.* If $R$ is uniform and independent of the coins of $M$, then as in the proof above all $n + 1$ values are right with probability at least $\frac34$. A machine with fair coins gets nearly uniform elements of $\mathbb{F}_p$: it reads $L$ coins as a number and takes the remainder modulo $p$. Each remainder then has a probability that differs from $\frac1p$ by less than $2^{-L}$. So the $n^2$ entries of $R$ together change the probability of an event by less than $n^2 p \, 2^{-L}$. With $L = 5 \lceil \log (n+1) \rceil + 9$ this is less than $\frac1{12}$, since $n^2 p \leq 32 n^4$. So @eq:shrp-lipton gives $\operatorname{perm} A$ modulo $p$ with probability at least $\frac23$. Repeat this and take the most frequent answer. By @thm:hoeffding $O(\log n + 1)$ runs make the error at most $\frac{1}{3n}$.

*Enough primes.* Apply @lem:spcx-primes with $16n^2$ in the place of $m$: there are at least $16n^2 / \log (32n^2) = 16n^2 / (5 + 2 \log n)$ primes up to $32n^2$. Since $2 \log n \leq 5(n - 1)$, this is at least $\frac{16}{5} n$. At most $n$ of them are at most $n + 1$. So at least $n$ primes $p_1, \dots, p_n$ are greater than $n + 1$, and we find them by trial division. Their product is more than $n! \geq \operatorname{perm} A$.

The machine finds $\operatorname{perm} A$ modulo each $p_i$, with a total error of at most $n \cdot \frac{1}{3n} = \frac13$. The Chinese remainder theorem (@cor:pc-crt-many) gives $\operatorname{perm} A$.
:::

With @thm:shrp-zero-one this says: if the permanent is easy for most matrices, then each function in $\mathrm{\#P}$ is easy for all inputs, with coins. @exr:shrp-lipton-half shows that much less than most is enough.

The permanent has a second property of this kind. A function is [[downward-self-reducible|**downward self-reducible**]] if a machine computes it in polynomial time from its own values at shorter words. For the permanent we expand along the first row:
$$ \operatorname{perm} M = \sum_{j=1}^{n} m_{1j} \operatorname{perm} M_{1j} , $$ {#eq:shrp-expand}
where $M_{1j}$ is $M$ without the row $1$ and the column $j$. This follows from @eq:shrp-permanent if we sort the permutations by $j = \sigma(1)$. So $n$ questions about matrices with $n - 1$ rows are enough. All $M_{1j}$ have entries of the same kind as $M$. Chapter 10 uses both properties.

## Permanents as determinants

Can one use elimination after a change of the matrix? For two rows it works:
$$ \operatorname{perm} \begin{pmatrix} a & b \\ c & d \end{pmatrix} = ad + bc = \det \begin{pmatrix} a & -b \\ c & d \end{pmatrix} . $$
@ex:shrp-no-signs shows that signs are not enough for three rows. We may take a larger matrix, whose entries are polynomials of degree at most $1$ in the entries $x_{ij}$, and ask for the least number of rows for which its determinant is $\operatorname{perm}(x_{ij})$. If this number were at most a polynomial in $n$, and the matrices were computable in polynomial time, then $\mathrm{P} = \mathrm{NP}$ would follow. We prove no lower bound here.

Three preprints of 2026 claim such bounds. None of them is refereed, and nothing in this book rests on them. The first, dated September 24, claims that over the complex numbers a determinant that equals the permanent of an $n \times n$ matrix needs at least a constant times $n^3$ rows, also if it only approximates the permanent [@openai2026aq]. The other two are dated November 24 and speak about circuits with the gates $+$ and $\times$. One claims that Valiant's classes $\mathrm{VP}$ and $\mathrm{VNP}$, which are models of $\mathrm{P}$ and $\mathrm{\#P}$ for polynomials [@valiant1979a], are different over every field [@openai2026as]. The other claims a lower bound for the circuits of the permanent that is larger than each polynomial, over fields of a characteristic other than $2$ [@openai2026ap].

::: check chk:shrp-zero-one
1. Draw the chain for the weight $w = 5$. How many new vertices does it have? Count the ways from $u$ to $v$.
2. Why must the modulus in the proof of @thm:shrp-zero-one be larger than $4^{3m} s$? What do we know if the modulus is $2^{6m}$?
3. What goes wrong in @thm:shrp-lipton if $p = n + 1$?
:::
