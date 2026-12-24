---
title: A tree in little space
---

A long expression is a tree. To find its value, we find the values of the parts, keep them, and join them. How much memory does this need?

::: definition def:spcx-tree-evaluation (Tree evaluation problem) {lean="none: Mathlib has no such trees"}
Let $b, d \geq 1$ and $h \geq 0$. We take a tree with a root in which each path from the root has at most $h$ edges, and each vertex $u$ has $d_u \leq d$ children $u_1, \dots, u_{d_u}$ in a fixed order. A leaf $u$ has a *value* $v_u \in \{0, 1\}^b$. Each other vertex $u$ has a function $f_u$ of $d_u$ words of length $b$, and its value is
$$ v_u = f_u(v_{u_1}, \dots, v_{u_{d_u}}) \in \{0, 1\}^b . $$
The [[tree-evaluation-problem|**tree evaluation problem**]] asks for the value of the root.
:::

The *name* of a vertex is the list of the numbers of the children on the way from the root to it. The tree can be given in two ways. It can be a part of the input, with a word for each leaf and a table for each function $f_u$. Then the machine reads these data on the input tape and does not store them. Or a machine computes them: from the name of $u$ it finds $d_u$ and the value of a leaf, and from the name and from words $a_1, \dots, a_{d_u}$ it finds $f_u(a_1, \dots, a_{d_u})$. The first case is a special case of the second. The next section needs the second one.

The usual method goes down to the first child, finds its value and keeps it, then goes to the second child, and so on. At each of the $h$ levels up to $d - 1$ values can wait. So it needs up to $h (d - 1) b$ bits, and a little more for the name of the present vertex. J. Cook and I. Mertz found a method in which the values of all levels share the same memory [@cookmertz2024]. A level then costs only $O(\log(db))$ bits.

## Registers that are in use

Let $p$ be a prime number, and let a register hold an element of $\mathbb{F}_p$, the field of the numbers modulo $p$. Suppose that all our registers are in use: they hold data of someone else. We may change them during our work, but at the end each one must have its old content. We call such a register a [[catalytic-register|**catalytic register**]], after the catalyst of chemistry, which takes part in a reaction and is there unchanged at the end [@buhrman2014]. What is it good for?

We can add to it and subtract again. Suppose that a vertex has the values $a$ and $b$ at its two children, two bits. We want to add $f(a, b)$ to a register $Z$. Two other registers $X$ and $Y$ hold unknown numbers $\tau_1$ and $\tau_2$. We add $a$ to $X$ and $b$ to $Y$. Now they hold $\tau_1 + a$ and $\tau_2 + b$, and nobody can read $a$ and $b$ from this without $\tau_1$ and $\tau_2$. The next lemma shows a way. We do it $p - 1$ times, each time with another multiple of $\tau_1$ and $\tau_2$, and the unknown parts cancel.

::: lemma lem:spcx-dirty-sum (The unknown part cancels) {lean="none: Mathlib has the sums of the powers in FiniteField.sum_pow_lt_card_sub_one, but not this form for polynomials"}
Let $p$ be a prime number, and let $P$ be a polynomial in $m$ variables over $\mathbb{F}_p$ with total degree less than $p - 1$. Then for all $\tau, v \in \mathbb{F}_p^m$
$$ \sum_{\lambda = 1}^{p - 1} P(\lambda \tau + v) = -P(v) . $$
:::

::: proof
For fixed $\tau$ and $v$, the value $P(\lambda \tau + v)$ is a polynomial in $\lambda$ of degree at most $p - 2$. We write it as $\sum_{i=0}^{p-2} c_i \lambda^i$. For $\lambda = 0$ we see that $c_0 = P(v)$. So the sum is $\sum_i c_i S_i$ with $S_i = \sum_{\lambda=1}^{p-1} \lambda^i$.

We have $S_0 = p - 1 = -1$. Let $1 \leq i \leq p - 2$. The polynomial $X^i - 1$ has at most $i$ roots in the field $\mathbb{F}_p$, and there are $p - 1 > i$ elements different from $0$. So $g^i \neq 1$ for some $g \neq 0$. When $\lambda$ goes through all elements different from $0$, so does $g \lambda$. So $S_i = g^i S_i$, and this gives $S_i = 0$. Only the term $c_0 S_0 = -P(v)$ remains.
:::

For bits there is always a polynomial that agrees with $f$ on the four pairs of bits, with degree at most $1$ in each variable:
$$ f(0,0)(1 - x)(1 - y) + f(0,1)(1 - x)y + f(1,0)x(1 - y) + f(1,1)xy . $$
Its total degree is at most $2$, so the prime $p = 5$ is large enough.

::: example ex:spcx-registers (Three registers)
Let $p = 5$. The children have the bits $1$ and $0$, and $f(x, y) = x + y - 2xy$, which is $1$ if the two bits are different. The registers hold $X = 3$, $Y = 1$ and $Z = 2$. For each $\lambda = 1, 2, 3, 4$ we multiply $X$ and $Y$ by $\lambda$, add the bits, subtract $f(X, Y)$ from $Z$, and go back. The values $f(X, Y)$ are $2, 1, 3, 3$ with sum $9 = -1$. So $Z$ goes through $2, 0, 4, 1, 3$, and at the end it holds $2 + 1 = 3$. The registers $X$ and $Y$ again hold $3$ and $1$ (@fig:spcx-registers).
:::

::: figure fig:spcx-registers {fig=d14-spcx-registers width=0.95}
The three registers of @ex:spcx-registers modulo $5$. Each column is one moment, and time goes from left to right. In each round, $X$ and $Y$ are multiplied by $\lambda$, get the bits $1$ and $0$, and go back to their old values. Only $Z$ changes from round to round.
:::

For a larger tree we do not have the values of the children. But we can *add* them to $X$ and $Y$ by the same method, one level lower. For the child whose value goes to $X$, the target is $X$, and the other two registers $Y$ and $Z$ are in use. This is no problem, because the method gives them back. In Go:

```go file=examples/D14/space/space.go region=add
// Add adds s times the value of t to the register z, modulo P. The other two
// registers x and y are in use. At the end they have their old values.
func (m *Registers) Add(t *Tree, s, x, y, z int) {
    m.Calls++
    if t.Left == nil {
        m.R[z] = m.mod(m.R[z] + s*t.Bit)
        return
    }
    oldX, oldY := m.R[x], m.R[y] // for a check only, the method does not use them
    for l := 1; l < m.P; l++ {
        m.R[x], m.R[y] = m.mod(l*m.R[x]), m.mod(l*m.R[y])
        m.Add(t.Left, 1, y, z, x)
        m.Add(t.Right, 1, x, z, y)
        m.R[z] = m.mod(m.R[z] - s*t.poly(m.R[x], m.R[y]))
        m.Add(t.Right, -1, x, z, y)
        m.Add(t.Left, -1, y, z, x)
        m.R[x], m.R[y] = m.mod(m.inverse(l)*m.R[x]), m.mod(m.inverse(l)*m.R[y])
    }
    if m.R[x] != oldX || m.R[y] != oldY {
        panic("a register does not have its old value")
    }
}
```

The whole tree uses three registers, whatever its height. Each level that is open needs only the number $\lambda$ and the place in the loop. The price is time. Each call at an inner vertex makes $4 \cdot 4 = 16$ calls for its children. So a full tree of height $2$ takes $1 + 16 + 16^2 = 273$ calls, and height $3$ takes $4369$. The usual method takes $7$ and $15$.

## A small prime

For larger $b$ and $d$ the degree grows, so we need larger primes. We must know that a prime of a good size exists.

::: lemma lem:spcx-primes (Many small primes) {lean="none: Mathlib has the bound for the binomial coefficient in Nat.four_pow_le_two_mul_self_mul_centralBinom, but not this count"}
For each integer $m \geq 1$ there are at least $\frac{m}{\log(2m)}$ prime numbers up to $2m$.
:::

::: proof
Look at the binomial coefficient $\binom{2m}{m} = \prod_{i=1}^{m} \frac{m+i}{i}$. Each factor is at least $2$, so $\binom{2m}{m} \geq 2^m$.

Let $q$ be a prime and let $q^e$ be the largest power of $q$ that divides $\binom{2m}{m} = \frac{(2m)!}{m! \, m!}$. Among $1, \dots, N$ there are $\lfloor N / q^i \rfloor$ multiples of $q^i$. So $q$ divides $N!$ exactly $\sum_{i \geq 1} \lfloor N/q^i \rfloor$ times, and
$$ e = \sum_{i \geq 1} \Bigl( \Bigl\lfloor \frac{2m}{q^i} \Bigr\rfloor - 2 \Bigl\lfloor \frac{m}{q^i} \Bigr\rfloor \Bigr) . $$
Each term is $0$ or $1$, and it is $0$ if $q^i > 2m$. So $e$ is at most the number of the $i \geq 1$ with $q^i \leq 2m$, and this gives $q^e \leq 2m$. For $q > 2m$ we have $e = 0$.

Let $\pi$ be the number of primes up to $2m$. Then $2^m \leq \binom{2m}{m} \leq (2m)^{\pi}$. Taking logarithms gives $m \leq \pi \log(2m)$.
:::

For $m = 1000$ the lemma promises at least $92$ primes up to $2000$, since $1000 / \log 2000 \approx 91.2$. In fact there are $303$. The lemma is far from the truth by a constant factor, but it is enough here. In Chapters 5 and 10 it gives many primes at once: for each $k \geq 1$ and all large $n$, at least $n$ primes lie between $n^k$ and $n^{k+2}$. For even $n^{k+2} = 2m$ it counts $\frac{n^{k+2}}{2(k+2)\log n}$ primes, and at most $n^k$ of these are up to $n^k$. For odd $n$ take $2m = n^{k+2} - 1$.

## The theorem

The method of the example works for all trees. A short account of it is in [@goldreich2025].

::: theorem thm:spcx-cook-mertz (Cook and Mertz) {lean="none: Mathlib has no space classes"}
Let a machine $F$ compute the data of a tree from an input $x$ in space $\sigma$: the numbers $b$, $h$ and $d \geq 2$ as in @def:spcx-tree-evaluation, from the name of a vertex $u$ the number $d_u$ and the value of a leaf, and from the name and $a_1, \dots, a_{d_u} \in \{0, 1\}^b$ the word $f_u(a_1, \dots, a_{d_u})$. Then a deterministic machine computes the value of the root in space
$$ O(db + h \log(db) + \sigma) . $$
If the tree is given as an input of length $N$, with a table for each $f_u$, then the space is $O(db + h \log(db) + \log N)$.
:::

The plan has four steps:

1. Write all values as vectors over $\mathbb{F}_p$ with about $\log(db)$ bits in each entry.
2. Replace each function $f_u$ by polynomials with degree less than $p - 1$, where $p$ is a prime of size polynomial in $db$.
3. Take two blocks of registers for the whole tree. A procedure adds the value of $u$ to one block and gives the other one back, by @lem:spcx-dirty-sum.
4. Count: the blocks have $O(db)$ bits once, and each level has $O(\log(db))$ bits.

::: proof
*Step 1, vectors.* Let $a = \lceil \log(db) \rceil$ and $M = \lceil db / a \rceil$. Since $db \geq 2$, we have $a \geq 1$, $M \leq db$ and $2^a \leq 2db$. We cut a word of $db$ bits into $M$ pieces of $a$ bits, the last one filled up with zeros. We read each piece as a number in $H = \{0, 1, \dots, 2^a - 1\}$. So a word becomes a vector in $H^M$, and we see it as a vector in $\mathbb{F}_p^M$. For $y \in \{0, 1\}^b$ and $1 \leq j \leq d$ let $e_j(y) \in H^M$ be the vector of the word that has $y$ in the $j$-th part of $b$ bits and zeros in all other places. Then the vector of the word $a_1 a_2 \dots a_d$ is the sum $e_1(a_1) + \dots + e_d(a_d)$, because no two terms have a $1$ at the same place.

*Step 2, polynomials.* Let $u$ be a vertex with children, let $1 \leq j \leq d$ and $1 \leq r \leq M$. For $z \in H^M$, take the words $a_1, \dots, a_{d_u}$ from the first $d_u$ parts of the word of $z$. Let $F_{u,j,r}(z)$ be the entry $r$ of $e_j(f_u(a_1, \dots, a_{d_u}))$. If $u$ has fewer than $d$ children, the other parts of $z$ have no influence. The polynomial
$$ P_{u,j,r}(Z_1, \dots, Z_M) = \sum_{z \in H^M} F_{u,j,r}(z) \prod_{i=1}^{M} \; \prod_{c \in H, \, c \neq z_i} \frac{Z_i - c}{z_i - c} $$
agrees with $F_{u,j,r}$ on $H^M$, since for $Z \in H^M$ the product is $1$ if $z = Z$ and $0$ otherwise. It has degree at most $2^a - 1$ in each variable. So its total degree is at most $M (2^a - 1) < 2 (db)^2$.

We need a prime $p$ with $p - 1 \geq 2(db)^2$. Let $K = 2(db)^2 + 1 \geq 9$. By @lem:spcx-primes with $m = K^2$ there are at least $\frac{K^2}{1 + 2 \log K}$ primes up to $2K^2$. This is more than $K$, because $1 + 2 \log K < K$ for $K \geq 9$. So there is a prime $p$ with $K < p \leq 2K^2$. We take the smallest one, and find it by trial division with numbers of $O(\log(db))$ bits. Also $p > 2^a$, so different numbers in $H$ are different in $\mathbb{F}_p$, and the fractions make sense.

*Step 3, the procedure.* The machine has two blocks $V$ and $W$ of $M$ registers each. The procedure $\operatorname{Add}(u, j, s, V, W)$ with $s = 1$ or $s = -1$ has this effect: it adds $s \, e_j(v_u)$ to $W$, and at the end $V$ has its old content. If $u$ is a leaf, it adds $s \, e_j(v_u)$ to $W$ and does not use $V$. If $u$ has the children $u_1, \dots, u_{d_u}$, it does the following for each $\lambda = 1, \dots, p - 1$:

- (a) replace $V$ by $\lambda V$;
- (b) for $i = 1, \dots, d_u$ call $\operatorname{Add}(u_i, i, 1, W, V)$;
- (c) for $r = 1, \dots, M$ subtract $s \, P_{u,j,r}(V)$ from the register $W_r$;
- (d) for $i = 1, \dots, d_u$ call $\operatorname{Add}(u_i, i, -1, W, V)$;
- (e) replace $V$ by $\lambda^{-1} V$.

In the calls the blocks change their roles: the children add to $V$, and $W$ is the block in use.

We show the effect by induction on the height of the tree below $u$. Let $\tau$ be the content of $V$ at the start, and let $v = \sum_i e_i(v_{u_i})$ be the vector of the values of the children. After (a) and (b), $V$ holds $\lambda \tau + v$, and $W$ has the same content as before (b). In (c) the block $V$ does not change. After (d) it holds $\lambda \tau$, and after (e) it holds $\tau$ again. So over all rounds the register $W_r$ gets
$$ -s \sum_{\lambda=1}^{p-1} P_{u,j,r}(\lambda \tau + v) = s \, P_{u,j,r}(v) , $$
by @lem:spcx-dirty-sum, because the degree is less than $p - 1$. Since $v \in H^M$, this is $s$ times the entry $r$ of $e_j(v_u)$, as we want.

The machine starts with zeros in both blocks and calls $\operatorname{Add}(\text{root}, 1, 1, V, W)$. Then $W$ holds $e_1(v_{\text{root}})$, and its bits are the answer.

*Step 4, the count.* The two blocks have $2M$ registers with $O(\log p) = O(\log(db))$ bits each. Since $M \leq \frac{db}{a} + 1$ and $a \geq \log(db)$, this is $O(db)$ bits. A stack holds for each open call the number $\lambda$, the number $i$ of the child, and a sign for (b) or (d). This is $O(\log p + \log d) = O(\log(db))$ bits, for at most $h + 1$ open calls. All other data follow from the stack: the numbers $i$ form the name of the present vertex, the number $j$ and the sign $s$ stand one level higher, and the level says which block is the target.

In (c) the machine goes through all $z \in H^M$, with $Ma = O(db)$ bits for $z$. For each $z$ it calls $F$ with the name of $u$ and the parts of $z$, in space $\sigma$. It keeps one running product and one running sum, and a few counters, with $O(\log(db))$ bits. It finds an inverse modulo $p$ by trying all numbers. Together this is $O(db + h \log(db) + \sigma)$. The machine halts, because each loop is finite and the depth is at most $h$.

If the tree is given as an input of length $N$, then the machine follows the name of $u$ from the root on, with a pointer to the input. It looks up a bit or an entry of a table. This takes $\sigma = O(\log N)$ cells for pointers, besides the name and the words $a_1, \dots, a_{d_u}$, which are counted already.
:::

The usual method has a product of $h$ and $db$. Here it is a sum, up to a logarithm. For a tree with $d$ children at each inner vertex, a table has $2^{db}$ entries, so $db \leq \log N$. If all leaves have the depth $h$, then also $h \leq \log N$. So such a tree of size $N$ takes space $O(\log N \cdot \log \log N)$, and not $\log^2 N$ as with the usual method. S. Cook and others had proposed the problem as a candidate for a set in $\mathrm{P}$ that is not in $\mathrm{L}$ [@cook2012]. On 24 December 2026 it was not known if it is in $\mathrm{L}$.

::: check chk:spcx-tree
1. Take $p = 5$ and $P(x) = x^3$. Check @lem:spcx-dirty-sum for $\tau = 1$ and $v = 1$. Why does it fail for $P(x) = x^4$ with $\tau = 1$ and $v = 0$?
2. A tree has $d = 2$ and $b = 8$. Find $a$, $M$, and the bound $2(db)^2$ for the degree.
3. Why does the procedure need a call with $s = -1$ in (d)? Could it keep a copy of $V$?
:::
