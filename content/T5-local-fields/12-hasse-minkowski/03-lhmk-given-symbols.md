---
title: A number with given symbols
---

In the proof of the theorem for four variables we will need a rational number $x$ that has a given symbol with some fixed numbers at every place. The local field $\mathbb{Q}_v$ says which signs we want at $v$. Is there one $x$ for all places at once? The product formula is an obstruction. It turns out that it is the only one.

::: theorem thm:lhmk-given-symbols (Given symbols) {lean="none: the proof needs the product formula for the Hilbert symbol, which this library has not stated yet"}
Let $a_1, \dots, a_m \in \mathbb{Q}^\times$, and for each $i = 1, \dots, m$ and each place $v$ let $s_{i,v} \in \{1, -1\}$ be a sign. There is an $x \in \mathbb{Q}^\times$ with
$$ (a_i, x)_v = s_{i,v} \qquad \text{for all } i \text{ and all } v $$ {#eq:lhmk-given-symbols}
if and only if the following three conditions hold:

1. almost all signs $s_{i,v}$ are $1$, that is, all except finitely many;
2. $\prod_v s_{i,v} = 1$ for each $i$;
3. for each place $v$ there is an $x_v \in \mathbb{Q}_v^\times$ with $(a_i, x_v)_v = s_{i,v}$ for $i = 1, \dots, m$.
:::

::: proof
If $x$ exists, then conditions 1 and 2 are the product formula, and $x_v = x$ shows condition 3. Now let the three conditions hold.

*Plan.* Let $T$ be the set of places with some sign $-1$. If no place in $T$ makes trouble, then we take the product of the primes in $T$, times one more prime. We choose this prime with Dirichlet's theorem so that $x$ is a square at the difficult places. The product formula takes care of the new prime. In the general case weak approximation brings us back to this case.

We may multiply each $a_i$ by a square, so let all $a_i$ be integers. Let $S$ be the finite set of places that contains $\infty$, $2$ and all primes that divide some $a_i$. Let $T$ be the set of the places $v$ with $s_{i,v} = -1$ for some $i$. It is finite by condition 1.

*Case 1: $S$ and $T$ have no common place.* Then $T$ consists of odd primes. We put
$$ t = \prod_{\ell \in T} \ell , \qquad M = 8\prod_{\ell \in S,\ \ell \neq 2, \infty} \ell . $$
These numbers have no common factor. By @thm:dzet-dirichlet there is a prime $r \equiv t \pmod M$ that is not in $S \cup T$. We claim that $x = tr$ has all the given symbols.

- *Places in $S$.* Here the given signs are $1$. As $x > 0$, we have $(a_i, x)_\infty = 1$. For the primes in $S$ we use $x \equiv t^2 \pmod M$. So $x \equiv 1 \pmod 8$, because $t$ is odd, and for odd $\ell \in S$ the number $x$ is a square modulo $\ell$ and not $0$. By @prop:padl-squares $x$ is a square in $\mathbb{Q}_2$ and in $\mathbb{Q}_\ell$, and all its symbols are $1$ there.
- *Primes $\ell \notin S \cup T$, $\ell \neq r$.* The numbers $a_i$ and $x$ are units at $\ell$, and $\ell$ is odd. So $(a_i, x)_\ell = 1 = s_{i,\ell}$.
- *Primes $\ell \in T$.* The numbers $a_i$ are units at $\ell$, and $v_\ell(x) = 1$. So $(a_i, x)_\ell = \left(\frac{a_i}\ell\right)$ by @eq:lqfm-odd. Condition 3 gives an $x_\ell$ with $s_{i,\ell} = (a_i, x_\ell)_\ell = \left(\frac{a_i}\ell\right)^{v_\ell(x_\ell)}$ for all $i$. For one $i$ this is $-1$, because $\ell \in T$. So $v_\ell(x_\ell)$ is odd, and $s_{i,\ell} = \left(\frac{a_i}\ell\right) = (a_i, x)_\ell$ for each $i$.
- *The prime $r$.* We know @eq:lhmk-given-symbols at all other places. By the product formula and condition 2
$$ (a_i, x)_r = \prod_{v \neq r} (a_i, x)_v = \prod_{v \neq r} s_{i,v} = s_{i,r} . $$

*Case 2: the general case.* For $v \in S$ take $x_v$ from condition 3. The squares form an open subgroup of $\mathbb{Q}_v^\times$: for $v = \infty$ these are the positive numbers, and for $v = p$ all numbers in $1 + 8p\mathbb{Z}_p$ are squares by @prop:padl-squares. So $x_v\mathbb{Q}_v^{\times 2}$ is open, and it contains rational numbers. By @thm:labs-weak-approximation there is an $x' \in \mathbb{Q}^\times$ with $x'/x_v \in \mathbb{Q}_v^{\times 2}$ for all $v \in S$. We put
$$ s'_{i,v} = s_{i,v} \cdot (a_i, x')_v . $$
These signs satisfy conditions 1 and 2, by the product formula. They satisfy condition 3 with $x_vx'$. For $v \in S$ we have $(a_i, x')_v = (a_i, x_v)_v = s_{i,v}$, so $s'_{i,v} = 1$. This is Case 1. So there is a $y \in \mathbb{Q}^\times$ with $(a_i, y)_v = s'_{i,v}$ for all $i$ and $v$, and $x = yx'$ has the symbols $s_{i,v}$.
:::

In Case 1 the prime $r$ is a helper. We do not control its symbols by hand, but the product formula leaves them no choice.

::: example ex:lhmk-given-symbols (Dirichlet's prime at work)
Let $m = 1$ and $a_1 = 3$. We look for an $x$ with $(3, x)_v = -1$ exactly for $v = 5$ and $v = 7$. The conditions hold: there are two signs $-1$, and $3$ is not a square modulo $5$ or modulo $7$. Here $S = \{\infty, 2, 3\}$ and $T = \{5, 7\}$ have no common place, $t = 35$ and $M = 24$.

The first idea is $x = 35$. But then $(3, 35)_2 = -1$ and $(3, 35)_3 = \left(\frac{35}3\right) = -1$. There are two new places with the sign $-1$. The proof takes a prime $r \equiv 35 \equiv 11 \pmod{24}$. We take $r = 11$ and $x = 385$. Now $385 \equiv 1 \pmod{24}$, and $x$ is a square in $\mathbb{Q}_2$ and $\mathbb{Q}_3$. At $11$ the symbol is $\left(\frac3{11}\right)$. It must be $1$, and in fact $5^2 = 25 \equiv 3$.

So $3X^2 + 385Y^2 = Z^2$ has a zero in all fields $\mathbb{Q}_v$ except $\mathbb{Q}_5$ and $\mathbb{Q}_7$.
:::

::: corollary cor:lhmk-even-sets (Each even set occurs) {lean="none: the proof needs the theorem on given symbols, which this library has not stated yet"}
Let $B$ be a finite set of places of $\mathbb{Q}$ with an even number of elements. There is a form of rank $3$ over $\mathbb{Q}$ that has no zero in $\mathbb{Q}_v$ for $v \in B$ and has one for all other $v$.
:::

::: proof
For $v \in B$ choose an element of $\mathbb{Q}_v^\times$ that is not a square. By weak approximation, as in the last proof, there is an $a \in \mathbb{Q}^\times$ that is not a square in $\mathbb{Q}_v$ for each $v \in B$. Let $s_v = -1$ for $v \in B$ and $s_v = 1$ for $v \notin B$. Conditions 1 and 2 of the theorem hold for $m = 1$ and $a_1 = a$, because $B$ is finite and even. For $v \in B$ there is an $x_v$ with $(a, x_v)_v = -1$, by @thm:lqfm-symbol or, for $v = \infty$, because $a < 0$. For $v \notin B$ take $x_v = 1$. So there is an $x$ with $(a, x)_v = s_v$, and the form $\langle a, x, -1 \rangle$ has the bad places $B$.
:::

::: pitfall pit:lhmk-condition-three (Two conditions can hold while the third one fails)
Let $a_1 = 5$. We want $(5, x)_v = -1$ exactly for $v = 11$ and $v = 3$. Conditions 1 and 2 hold. But $5 \equiv 4^2 \pmod{11}$ is a square in $\mathbb{Q}_{11}$, so $(5, x)_{11} = 1$ for all $x$. With several numbers $a_i$ there are also relations: if $a_1a_2a_3$ is a square, then the three signs at each place must have the product $1$.
:::

::: check chk:lhmk-given-symbols
1. Find an $x$ with $(5, x)_v = -1$ exactly for $v = 2$ and $v = 3$.
2. Is there an $x$ with $(-1, x)_v = -1$ exactly for $v = 3$ and $v = \infty$? For $v = 5$ and $v = 7$?
3. Where does the proof use that $T$ is finite, and where does it use that $\ell \in T$ is odd?
:::
