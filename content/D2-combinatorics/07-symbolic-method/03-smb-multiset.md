---
title: Multisets, sets and cycles
---

A sequence keeps the order of its terms. A partition of an integer is a composition with the order forgotten, and a necklace is a sequence of beads read around a circle, with no first bead. This section gives the constructions for these objects: multisets, sets of different objects and cycles. Their operations on generating functions use the series $B(x^k)$ for all $k$, and the formal exponential and logarithm.

## The formal exponential and logarithm

Let $A(x)$ be a formal power series with the constant term 0. Then $A^k$ has no term below $x^k$, so the sums
$$ \exp A = \sum_{k \ge 0} \frac{A^k}{k!} , \qquad \log \frac{1}{1 - A} = \sum_{k \ge 1} \frac{A^k}{k} $$ {#eq:smb-exp-log}
are formal power series, and the coefficient of $x^n$ in each is a finite sum over $k \le n$. For $A = x$ the first is the series $E(x)$ of @prop:gf-exp-add.

::: lemma lem:smb-exp-log (Rules for exp and log) {lean="none: needs `exp` and `log` of power series under `subst`; `log` is not in Mathlib"}
Let $A$ and $B$ be formal power series with the constant term 0.

1. $\exp(A + B) = \exp A \cdot \exp B$.
2. $(\exp A)' = A' \exp A$.
3. $\exp \bigl( \log \frac{1}{1 - A} \bigr) = \frac{1}{1 - A}$.
:::

::: proof
1. By the binomial theorem in the commutative ring of formal series, $(A + B)^n/n! = \sum_{k=0}^{n} \frac{A^k}{k!} \frac{B^{n-k}}{(n-k)!}$. Sum over $n$, and compare the coefficients of each $x^m$, which are finite sums.
2. By the product rule of @prop:gf-derivative, $(A^k)' = k A^{k-1} A'$. So $(\exp A)' = \sum_{k \ge 1} A^{k-1} A'/(k-1)! = A' \exp A$.
3. Let $L = \log \frac{1}{1 - A}$. Then $L' = \sum_{k \ge 1} A^{k-1} A' = A'/(1 - A)$. Let $G = (1 - A) \exp L$. By part 2, $G' = -A' \exp L + (1 - A) L' \exp L = 0$. A series with the derivative 0 is its constant term, since $n g_n = 0$ for $n \ge 1$. So $G = 1$.
:::

## Multisets

::: definition def:smb-multiset (Multiset construction)
Let $\mathcal{B}$ be a class with $b_0 = 0$. The **multiset construction** $\operatorname{MSET}(\mathcal{B})$ is the class of the finite multisets of objects of $\mathcal{B}$. Such a multiset is a choice of a multiplicity $m_\beta \ge 0$ for each $\beta \in \mathcal{B}$, with only finitely many $m_\beta \ne 0$, and its size is $\sum_\beta m_\beta \lvert \beta \rvert$.
:::

::: lean def:smb-multiset
:::

A multiset is a [[multiset-selection|multiset]] in the sense of D1, a collection in which an object may repeat and the order does not count. @fig:smb-multiset shows a multiset of trees.

::: figure fig:smb-multiset {fig=d2-smb-multiset width=0.85}
A multiset of size 10 from a class of rooted trees, with the size the number of vertices. The trees are grouped by kind, each kind in its own colour, with its multiplicity $m_\beta$ under the group. Each kind $\beta$ gives the factor $1/(1 - x^{\lvert \beta \rvert})$ of @eq:smb-multiset, and the multiset takes the term $x^{m_\beta \lvert \beta \rvert}$ from it.
:::

::: theorem thm:smb-multiset (The multiset construction) {lean="none: needs Euler products over an infinite class, and `exp`/`log`"}
Let $\mathcal{B}$ be a class with $b_0 = 0$. Then $\operatorname{MSET}(\mathcal{B})$ is a class, and its generating function is
$$ \operatorname{MSET}(\mathcal{B})(x) = \prod_{n \ge 1} \frac{1}{(1 - x^n)^{b_n}} = \exp \Bigl( \sum_{k \ge 1} \frac{B(x^k)}{k} \Bigr) . $$ {#eq:smb-multiset}
:::

::: proof
Fix $N$. A multiset of size at most $N$ has $m_\beta = 0$ for each $\beta$ with $\lvert \beta \rvert > N$. So it is a choice of the multiplicities of the finitely many $\beta$ with $\lvert \beta \rvert \le N$, each at most $N$, and there are finitely many multisets of each size.

For one object $\beta$, the choices of $m_\beta$ form a class, isomorphic to $\operatorname{SEQ}(\{\beta\})$, with the series $1/(1 - x^{\lvert \beta \rvert})$. A multiset of size at most $N$ is a tuple of multiplicities, one for each $\beta$ with $\lvert \beta \rvert \le N$. By @thm:smb-sum-product, the series of the multisets agrees with the finite product of the $1/(1 - x^{\lvert \beta \rvert})$ up to $x^N$. There are $b_n$ factors $1/(1 - x^n)$, and the factors with $n > N$ do not change the terms up to $x^N$. As $N$ is arbitrary, this gives the product in @eq:smb-multiset.

For the second form, part 3 of @lem:smb-exp-log with $A = x^n$ gives $1/(1 - x^n) = \exp \bigl( \sum_{k \ge 1} x^{nk}/k \bigr)$. By part 1, the product of these factors up to $n = N$ is the exponential of
$$ \sum_{n=1}^{N} b_n \sum_{k \ge 1} \frac{x^{nk}}{k} = \sum_{k \ge 1} \frac{1}{k} \sum_{n=1}^{N} b_n x^{nk} , $$
which agrees with $\sum_k B(x^k)/k$ up to $x^N$.
:::

The series on the right of @eq:smb-multiset is the [Pólya exponential]{.idx} of $B$. It is not $\exp B(x)$. The terms with $k \ge 2$ correct for the repeated objects, and Chapter 8 shows that the plain series $\exp B(x)$ counts sets of labelled objects. The integer partitions are the first example.

::: corollary cor:smb-partitions-again (Partitions as multisets) {lean="none: rests on the log derivative of the Euler product"}
Let $\mathcal{I}$ be the class of the positive integers. Then $\operatorname{MSET}(\mathcal{I})$ is the class of the integer partitions, and its series is Euler's product @eq:gf-euler-product. Moreover
$$ n \, p(n) = \sum_{k=1}^{n} \sigma(k) \, p(n - k) \qquad (n \ge 1) , $$ {#eq:smb-sigma-recurrence}
where $\sigma(k)$ is the sum of the divisors of $k$.
:::

::: proof
A partition of $n$ is a multiset of positive integers with the sum $n$. Here $b_n = 1$ for all $n \ge 1$, so @eq:smb-multiset is $\prod_n 1/(1 - x^n)$. The recurrence is the case $b_d = 1$ of @alg:smb-polya-exp below, where $c_k = \sum_{d \mid k} d = \sigma(k)$.
:::

For $n = 4$, @eq:smb-sigma-recurrence reads $4 \cdot 5 = 1 \cdot 3 + 3 \cdot 2 + 4 \cdot 1 + 7 \cdot 1$. The product form of @eq:smb-multiset is good for proofs, and the exponential form gives a fast recurrence for the coefficients.

::: algorithm alg:smb-polya-exp (The Pólya exponential)
1. input: the numbers $b_1, \dots, b_N$ of a class $\mathcal{B}$
2. for $k = 1, \dots, N$:
3. | $c_k \gets \sum_{d \mid k} d \, b_d$
4. $a_0 \gets 1$
5. for $n = 1, \dots, N$:
6. | $a_n \gets \frac{1}{n} \sum_{k=1}^{n} c_k \, a_{n-k}$
7. return the numbers $a_0, \dots, a_N$ of $\operatorname{MSET}(\mathcal{B})$
:::

Let $L = \sum_k B(x^k)/k$, so that the multisets have the series $M = \exp L$. Then
$$ x L'(x) = \sum_{k \ge 1} x^k B'(x^k) = \sum_{k \ge 1} \sum_{d \ge 1} d \, b_d \, x^{dk} = \sum_{n \ge 1} c_n x^n , $$
and $x M' = (x L') M$ by part 2 of @lem:smb-exp-log. The coefficient of $x^n$ on both sides is line 6. The algorithm uses about $N^2$ operations on integers, and each $a_n$ comes out as an integer. In `examples/D2/symbolic` the first loop adds $d \, b_d$ to each multiple of $d$:

```go file=examples/D2/symbolic/symbolic.go region=polyaexp
c := zeros(len(b))
for d := 1; d < len(b); d++ {
    db := new(big.Int).Mul(big.NewInt(int64(d)), b[d])
    for k := d; k < len(b); k += d {
        c[k].Add(c[k], db) // c_k is the sum of d b_d over d | k
    }
}
return eulerTransform(c) // n a_n = c_1 a_{n-1} + ... + c_n a_0
```

## Sets of different objects

::: definition def:smb-powerset (Powerset construction)
Let $\mathcal{B}$ be a class with $b_0 = 0$. The **powerset construction** $\operatorname{PSET}(\mathcal{B})$ is the class of the finite subsets of $\mathcal{B}$, with the size of a subset the sum of the sizes of its elements.
:::

::: lean def:smb-powerset
:::

A subset is a multiset with each $m_\beta \in \{0, 1\}$. So the factor of $\beta$ is $1 + x^{\lvert \beta \rvert}$, and the same proof gives the next theorem, as @exr:smb-powerset-proof asks you to check.

::: theorem thm:smb-powerset (The powerset construction) {lean="none: this library has only the product for classes with finitely many objects, not the general formula"}
Let $\mathcal{B}$ be a class with $b_0 = 0$. Then
$$ \operatorname{PSET}(\mathcal{B})(x) = \prod_{n \ge 1} (1 + x^n)^{b_n} = \exp \Bigl( \sum_{k \ge 1} \frac{(-1)^{k-1}}{k} B(x^k) \Bigr) . $$ {#eq:smb-powerset}
:::

For $\mathcal{B} = \mathcal{I}$ this is the series $\prod_n (1 + x^n)$ of the partitions into distinct parts, @eq:gf-distinct-product. With the dictionary, Euler's theorem that odd parts and distinct parts give the same count (@thm:odd-equals-distinct) says that $\operatorname{MSET}$ of the odd integers and $\operatorname{PSET}$ of all integers are isomorphic classes.

## Cycles

::: definition def:smb-cycle (Cycle construction)
Let $\mathcal{B}$ be a class with $b_0 = 0$. A cycle of $\mathcal{B}$ is a sequence $(\beta_1, \dots, \beta_k)$ with $k \ge 1$ up to rotation: the sequences $(\beta_1, \dots, \beta_k)$ and $(\beta_{j+1}, \dots, \beta_k, \beta_1, \dots, \beta_j)$ give the same cycle. The **cycle construction** $\operatorname{CYC}(\mathcal{B})$ is the class of these cycles, with the size of the sequence.
:::

::: lean def:smb-cycle
:::

::: theorem thm:smb-cycle (The cycle construction) {lean="none: needs `log` of power series and the Möbius computation"}
Let $\mathcal{B}$ be a class with $b_0 = 0$, and let $\varphi$ be Euler's function. Then
$$ \operatorname{CYC}(\mathcal{B})(x) = \sum_{k \ge 1} \frac{\varphi(k)}{k} \log \frac{1}{1 - B(x^k)} . $$ {#eq:smb-cycle}
:::

::: proof
Fix $k \ge 1$, and let the rotation $\rho$ send $(\beta_1, \dots, \beta_k)$ to $(\beta_2, \dots, \beta_k, \beta_1)$. The cycles with $k$ terms are the classes of sequences under the powers of $\rho$. For a sequence $s$, the set of $j \in \{0, \dots, k-1\}$ with $\rho^j s = s$ is closed under addition modulo $k$. Let $d$ be the least positive element of this set, or $d = k$ if the set is $\{0\}$. Then $d$ divides $k$, and the set consists of the multiples of $d$. So $s, \rho s, \dots, \rho^{d-1} s$ are different, and the cycle of $s$ has $d$ sequences, each fixed by $k/d$ rotations. So each cycle gives exactly $k$ pairs $(s, j)$ with $\rho^j s = s$, and the cycles with $k$ terms are $1/k$ times these pairs.

Count the pairs by $j$. Let $g = \gcd(j, k)$. A sequence is fixed by $\rho^j$ exactly when $\beta_i = \beta_{i+g}$ for all $i$, with indices modulo $k$, because the multiples of $j$ modulo $k$ are the multiples of $g$. Such a sequence is a block of $g$ terms repeated $k/g$ times, with the series $B(x^{k/g})^g$. The $j$ with $\gcd(j, k) = g$ are $g j'$ with $\gcd(j', k/g) = 1$, and there are $\varphi(k/g)$ of them. With $d = k/g$, the cycles with $k$ terms have the series
$$ \frac{1}{k} \sum_{d \mid k} \varphi(d) \, B(x^d)^{k/d} . $$
Sum over $k$ and put $k = dm$. This gives $\sum_{d \ge 1} \frac{\varphi(d)}{d} \sum_{m \ge 1} \frac{B(x^d)^m}{m}$, which is @eq:smb-cycle by @eq:smb-exp-log.
:::

The first paragraph of the proof is a case of [Burnside's lemma]{.idx}, which Chapter 10 proves for every finite group. For the binary [necklaces]{.idx}, $\operatorname{CYC}(\mathcal{Z} + \mathcal{Z})$ with $B(x) = 2x$, the coefficient of $x^n$ in @eq:smb-cycle is
$$ \frac{1}{n} \sum_{d \mid n} \varphi(d) \, 2^{n/d} , $$ {#eq:smb-necklaces}
which is $(64 + 8 + 2 \cdot 4 + 2 \cdot 2)/6 = 14$ for $n = 6$. Chapter 10 counts necklaces up to rotation and reflection, and with beads of many colours.

::: check chk:smb-multiset
1. Use @alg:smb-polya-exp to find the number of partitions of 5 from $p(0), \dots, p(4)$.
2. A class $\mathcal{B}$ has two objects of size 1 and none of other sizes. How many objects of size 3 has $\operatorname{MSET}(\mathcal{B})$, and how many has $\operatorname{PSET}(\mathcal{B})$?
3. Use @eq:smb-necklaces to count the binary necklaces of length 4, and list them.
:::
