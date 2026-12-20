---
title: Bounded universal quantifiers
---

Conjunction, disjunction and $\exists$ keep a relation Diophantine (@prop:mrdp-closure). A bounded universal quantifier $\forall k \le y$ is a conjunction of $y + 1$ conditions, but $y$ is a variable, so the conjunction has no fixed length. Davis's theorem packs all the witnesses into one number by the Chinese remainder theorem [@davis1973].

::: theorem thm:mrdp-bounded (Bounded quantifier theorem)
Let $P(y, u, k, x_1, \dots, x_m, a_1, \dots, a_n)$ be a polynomial with integer coefficients. Then the relation
$$ R(y, u, a) \iff \forall k \, (1 \le k \le y \to \exists x_1 \le u \cdots \exists x_m \le u \; P(y, u, k, x, a) = 0) $$
on $\mathbb{N}^{2 + n}$ is Diophantine.
:::

::: proof
Let $C$ be the sum of the absolute values of the coefficients of $P$, let $D$ be its degree, and let $Q = C (y + u + a_1 + \cdots + a_n + 1)^D + y + u$. For $k \le y$ and $x_i \le u$, each monomial is at most $(y + u + \sum a_i + 1)^D$ in absolute value, so $|P(y, u, k, x, a)| < Q$. We show that $R(y, u, a)$ holds exactly when there are $c, t, e_1, \dots, e_m$ with

1. $t = Q!$,
2. $1 + c t = \prod_{k = 1}^{y} (1 + k t)$,
3. $1 + c t$ divides $\prod_{j = 0}^{u} (e_i - j)$ for $i = 1, \dots, m$,
4. $1 + c t$ divides $P(y, u, c, e_1, \dots, e_m, a)$.

Suppose (1) to (4) hold, and fix $k$ with $1 \le k \le y$. Let $p$ be a prime factor of $1 + kt$. Then $p \nmid t$, so $p > Q$, since $t = Q!$. By (2), $p \mid 1 + ct$, so $ct \equiv -1 \equiv kt \pmod p$ and $c \equiv k \pmod p$. Let $x_i$ be the remainder of $e_i$ modulo $p$. By (3), $p \mid e_i - j$ for some $j \le u < p$, so $x_i = j \le u$. By (4), $P(y, u, k, x, a) \equiv P(y, u, c, e, a) \equiv 0 \pmod p$. As $|P(y, u, k, x, a)| < Q < p$, $P(y, u, k, x, a) = 0$.

Conversely, suppose $R(y, u, a)$, with witnesses $x_{k, i} \le u$ for each $k$. Let $t = Q!$. Since $\prod_k (1 + kt) \equiv 1 \pmod t$, (2) defines $c$. The moduli $1 + kt$ are pairwise coprime: a prime dividing $1 + kt$ and $1 + lt$ with $k < l$ divides $l(1 + kt) - k(1 + lt) = l - k < Q$, so it divides $t$, which is impossible. Also $ct \equiv kt \pmod{1 + kt}$ and $\gcd(t, 1 + kt) = 1$, so $c \equiv k \pmod{1 + kt}$. By the Chinese remainder theorem choose $e_i$ with $e_i \equiv x_{k, i} \pmod{1 + kt}$ for every $k$. Then $1 + kt$ divides the factor $e_i - x_{k, i}$ of the product in (3), and $P(y, u, c, e, a) \equiv P(y, u, k, x_k, a) = 0 \pmod{1 + kt}$. Since the moduli are pairwise coprime, their product $1 + ct$ divides both, which gives (3) and (4).

Each condition is Diophantine. In (1), $Q$ is a polynomial in $y, u, a$, and $t = Q!$ is Diophantine by @prop:mrdp-binomial. The product in (2) has the form $\prod_{k = 1}^{y} (a + bk)$ with $a = 1$ and $b = t \ge 1$. The product in (3) is $0$ if $e_i \le u$, and $(u + 1)! \binom{e_i}{u + 1}$ if $e_i > u$. Divisibility is Diophantine (@sec:mrdp-problem), and @prop:mrdp-closure combines the parts.
:::

@fig:mrdp-bounded shows the packing for the toy relation $\forall k \le 3 \; \exists x \; x = k^2$, with $t = 6$ in place of $Q!$, which is far too large to draw.

::: figure fig:mrdp-bounded {fig=f5-mrdp-bounded width=1.0}
Packing the witnesses $1, 4, 9$ of $x = k^2$ for $k = 1, 2, 3$, with $t = 6$. The moduli are $7, 13, 19$ and $1 + 6c = 1729$ gives $c = 288$, which is $1, 2, 3$ modulo them. The witness $e = 1681$ is $1, 4, 9$ modulo them, so $1729 \mid e - c^2$, one condition in place of three.
:::

`Pack` computes $c$ and builds $e$ one modulus at a time.

```go file=examples/F5/dioph/bounded.go region=pack
e, m := bi(0), bi(1) // e ≡ w_j (mod 1 + jt) for j < k, m = product
for k, mk := range moduli {
    // e + m h ≡ w_k (mod m_k), with h = (w_k - e) m^{-1} mod m_k
    h := mod(mul(sub(bi(w[k]), e), new(big.Int).ModInverse(m, mk)), mk)
    e = add(e, mul(m, h))
    m = mul(m, mk)
}
```

The bound $u$ on the witnesses can be dropped, and $k$ may start at $0$.

::: corollary cor:mrdp-bounded (Bounded universal quantifiers)
If $R(k, y, a) \subseteq \mathbb{N}^{2 + n}$ is Diophantine, then so is $\{ (y, a) : \forall k \le y \; R(k, y, a) \}$.
:::

::: proof
Let $R(k, y, a) \iff \exists x \, P(k, y, a, x) = 0$. If $\forall k \le y \, R(k, y, a)$, let $u$ be the largest of the least witnesses for $k = 0, \dots, y$. So $\forall k \le y \, R$ holds exactly when $\exists u \, \forall k \le y \, \exists x \le u \, P = 0$. Put $y' = y + 1$ and $k' = k + 1$; then $k'$ runs over $1, \dots, y'$, and $P(k' - 1, y' - 1, a, x)$ is a polynomial in $y', k', x, a$. Apply @thm:mrdp-bounded and project out $u$ and $y'$.
:::

Davis proved in 1953 that every c.e. set has the form $\{ a : \exists y \, \forall k \le y \, \exists x_1 \cdots \exists x_m \, P(a, k, y, x) = 0 \}$, his normal form [@davis1953]. By the corollary, the one bounded $\forall$ left in it is harmless. In 1961 Davis, Putnam and Robinson used exponentiation to remove that $\forall$, and showed that every c.e. set is exponential Diophantine [@davisputnamrobinson1961].
 What remained was Julia Robinson's hypothesis of 1952: some Diophantine relation grows exponentially, and then $m = n^k$ is Diophantine [@robinson1952]. Matiyasevich found such a relation in 1970, $v = F_{2u}$ with $F$ the Fibonacci numbers [@matiyasevich1970]. The Pell sequences of @sec:mrdp-pell play the same part.

::: check chk:mrdp-bounded
1. In the proof, why must every prime factor of $1 + kt$ exceed $Q$?
2. With $t = 6$ and $y = 3$, check that $c = 288$ satisfies $c \equiv 3 \pmod{19}$.
3. Why can the bound $u$ not be dropped from @thm:mrdp-bounded itself?
:::
