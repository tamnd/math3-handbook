---
title: Discrete valuation rings
---

When the value group is $\mathbb{Z}$, an element of the valuation ring is a unit times a power of one element. This section shows that such rings appear whenever a Noetherian local domain of dimension $1$ is integrally closed.

::: definition def:dede-dvr (Discrete valuation ring)
A **discrete valuation ring**, or **DVR**, is the valuation ring $V = \{\alpha \in K : v(\alpha) \ge 0\}$ of a discrete valuation $v$ on a field $K$.
:::

::: lean def:dede-dvr
:::

::: definition def:dede-uniformizer (Uniformizer)
Let $V$ be a DVR with discrete valuation $v$. A **uniformizer** of $V$, also called a **uniformizing parameter**, is an element $\pi \in V$ with $v(\pi) = 1$.
:::

::: lean def:dede-uniformizer
:::

By part 3 of @prop:dede-value-group, the ring $V$ determines $v$, since the only automorphism of the ordered group $\mathbb{Z}$ is the identity. A field is not a DVR. The value group is $\mathbb{Z}$ and not $0$, so $v$ takes the value $-1$. So $V \ne K$, while $K$ is the field of fractions of $V$.

Let $\pi$ be a uniformizer and $\alpha \in K^\times$ with $v(\alpha) = n$. Then $v(\alpha\pi^{-n}) = 0$, so
$$ \alpha = u\pi^n \quad\text{with } u \in V^\times \text{ and } n = v(\alpha) , $$ {#eq:dede-unit-power}
and $n$ and $u$ are determined by $\alpha$. In particular $(\pi)$ is the maximal ideal, and the uniformizers are the generators of the maximal ideal.

Let $I$ be a nonzero ideal of $V$, and let $n$ be the smallest value of its nonzero elements. By @eq:dede-unit-power $I$ contains $\pi^n$, and every element of $I$ is a multiple of $\pi^n$. So $I = (\pi^n)$. Hence a DVR is a principal ideal domain. It is Noetherian, its primes are $0$ and $(\pi)$, and its dimension is $1$.

::: example ex:dede-dvrs (Three discrete valuation rings)
- $\mathbb{Z}_{(p)}$ is the DVR of $v_p$ on $\mathbb{Q}$, with uniformizer $p$.
- $k[x]_{(x)}$ is the DVR of the order at $0$ on $k(x)$, with uniformizer $x$. For $c \in k$ the ring $k[x]_{(x - c)}$ is the DVR of the order at $c$.
- $k[[x]]$ is a DVR with uniformizer $x$. A nonzero series is $x^nu$ with $u(0) \ne 0$, and $u$ is a unit (@exr:dede-power-series).
:::

So the ideals of a DVR form one chain, as @fig:dede-dvr shows for $k[[x]]$. The main theorem needs this for a ring where only a generator of the maximal ideal is given, and no valuation.

::: lemma lem:dede-powers (A principal maximal ideal)
Let $A$ be a Noetherian local domain whose maximal ideal is $\mathfrak{m} = (\pi)$ with $\pi \ne 0$. Then every nonzero $a \in A$ is $u\pi^n$ for a unit $u$ and an integer $n \ge 0$, both determined by $a$. The nonzero ideals of $A$ are the ideals $(\pi^n) = \mathfrak{m}^n$ with $n \ge 0$, and they are all different.
:::

::: proof
First we show that $a \ne 0$ does not lie in every $\mathfrak{m}^n$. Suppose $a = \pi^nb_n$ with $b_n \in A$ for all $n \ge 0$. Then $\pi^nb_n = \pi^{n+1}b_{n+1}$, so $b_n = \pi b_{n+1}$. The ascending chain $(b_0) \subseteq (b_1) \subseteq \cdots$ stops, so $b_{n+1} = cb_n$ for some $n$ and $c \in A$. Hence $b_{n+1} = c\pi b_{n+1}$. As $b_{n+1} \ne 0$, we get $1 = c\pi$, which is false.

Now let $n$ be the largest integer with $a \in \mathfrak{m}^n$, and write $a = u\pi^n$. Then $u \notin \mathfrak{m}$, so $u$ is a unit. If $u\pi^n = w\pi^m$ with $w$ a unit and $m \ge n$, then $\pi^{m-n}$ is a unit, so $m = n$ and $w = u$.

As for a DVR, a nonzero ideal is $(\pi^n)$, where $n$ is the smallest exponent of its nonzero elements. These ideals are different, since $\pi^n \in (\pi^m)$ only for $n \ge m$.
:::

::: lean lem:dede-powers
:::

::: figure fig:dede-dvr {fig=a7-dede-dvr width=0.8}
The ideals of $k[[x]]$. They form one chain, $(1) \supset (x) \supset (x^2) \supset (x^3) \supset \cdots \supset 0$, and each quotient of consecutive powers has dimension $1$ over $k$. The ring has two primes, the maximal ideal $(x)$ and $0$, shown with a ring around the point.
:::

## The main theorem

::: theorem thm:dede-dvr (Characterizations of a DVR)
Let $A$ be a Noetherian local domain of dimension $1$ with maximal ideal $\mathfrak{m}$. The following are equivalent.

1. $A$ is a discrete valuation ring.
2. $A$ is integrally closed.
3. $\mathfrak{m}$ is a principal ideal.
4. Every nonzero ideal of $A$ is a power $\mathfrak{m}^n$ with $n \ge 0$.
:::

::: proof
Since $\dim A = 1$, $\mathfrak{m} \ne 0$, and the only primes are $0$ and $\mathfrak{m}$. Let $K$ be the field of fractions.

*1 implies 2.* A valuation ring is integrally closed, by @prop:dede-valuation-local.

*2 implies 3.* The plan is to find $\beta \in K$ with $\beta\mathfrak{m} = A$. Take a nonzero $a \in \mathfrak{m}$. The only prime that contains $a$ is $\mathfrak{m}$, so $\operatorname{rad}((a)) = \mathfrak{m}$, and $\mathfrak{m}^n \subseteq (a)$ for some $n \ge 1$ (@prop:nart-radical-power). Take $n$ as small as possible. Then there is $b \in \mathfrak{m}^{n-1}$ with $b \notin (a)$. Put $\beta = b/a$. Then $\beta \notin A$, and $\beta\mathfrak{m} \subseteq A$ because $b\mathfrak{m} \subseteq \mathfrak{m}^n \subseteq (a)$.

So $\beta\mathfrak{m}$ is an ideal of $A$. Suppose that $\beta\mathfrak{m} \subseteq \mathfrak{m}$. Then $\mathfrak{m}$ is a module over $A[\beta]$. It is finitely generated over $A$, since $A$ is Noetherian. It is faithful, as it is a nonzero subset of the field $K$. By @thm:intx-integral-criteria, $\beta$ is integral over $A$, so $\beta \in A$, a contradiction. Hence $\beta\mathfrak{m} = A$. So $\beta \neq 0$ and $\mathfrak{m} = \beta^{-1}A$, which is generated by $\beta^{-1} \in \mathfrak{m}$.

*3 implies 4.* This is @lem:dede-powers.

*4 implies 1.* If $\mathfrak{m} = \mathfrak{m}^2$, then $\mathfrak{m} = 0$ by Nakayama's lemma (A6, @thm:jrad-nakayama), which is false. Take $\pi \in \mathfrak{m}$ with $\pi \notin \mathfrak{m}^2$. By 4, $(\pi) = \mathfrak{m}^n$ for some $n$. As $\pi$ is not a unit, $n \ge 1$, and $n \ge 2$ is excluded by the choice of $\pi$. So $\mathfrak{m} = (\pi)$, and @lem:dede-powers applies. For nonzero $a = u\pi^n$ in $A$ put $v(a) = n$. Then $v(ab) = v(a) + v(b)$, and $a, b \in (\pi^n)$ gives $a + b \in (\pi^n)$. So $v(a/b) = v(a) - v(b)$ is well defined and is a valuation on $K$, with $v(\pi) = 1$. An element $u\pi^n$ of $K$ with $u \in A^\times$ and $n \in \mathbb{Z}$ lies in $A$ exactly when $n \ge 0$. Indeed, if $n < 0$ and $u\pi^n \in A$, then $\pi^{-1} = u^{-1}\pi^{-n-1} \cdot u\pi^n \in A$, which is false, as $\pi$ is not a unit. So $A$ is the ring of $v$.
:::

::: lean thm:dede-dvr
:::

The steps from 3 to 1 use only that $\mathfrak{m}$ is principal and not zero. Therefore a Noetherian valuation ring $V$ that is not a field is a DVR: its maximal ideal is finitely generated, so it is principal by @prop:dede-valuation-local.

::: example ex:dede-cusp (The hypotheses are needed)
- The cusp. Let $R = k[x^2, x^3]$, $\mathfrak{n} = (x^2, x^3)$ and $A = R_{\mathfrak{n}}$. This is a Noetherian local domain of dimension $1$, since $R \subset k[x]$ is integral. It is not a DVR: $x = x^3/x^2$ is integral over $A$ and is not in $A$. If $x = f/s$ with $f, s \in R$ and $s(0) \ne 0$, then $f = sx$ has a nonzero coefficient at $x$, which no element of $R$ has. The maximal ideal needs two generators, because $\mathfrak{n}/\mathfrak{n}^2$ has the basis $x^2, x^3$ over $k$.
- Dimension $2$. The ring $k[x, y]_{(x, y)}$ is Noetherian, local and integrally closed, and it is not a DVR.
- Not Noetherian. The valuation ring of @ex:dede-lex has the principal maximal ideal $(y)$, and it is not a DVR.
:::

::: check chk:dede-dvr
1. Which elements of $\mathbb{Z}_{(3)}$ are uniformizers: $3$, $6$, $18$, $3/2$, $12/5$?
2. In $k[[x]]$, find $n$ with $(x^2 + x^5, x^3) = (x^n)$.
3. Why is $0$ not a power of the maximal ideal in a DVR?
:::
