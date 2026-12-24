---
title: A form in 18 variables
---

Emil Artin expected that $\mathbb{Q}_p$ is a $C_2$ field. The evidence was good. For $d = 2$ it was known since Hasse, and Lewis proved the case $d = 3$ in 1952 [@lewis1952]. In 1966 Terjanian wrote down a form of degree $4$ in $18 > 4^2$ variables over $\mathbb{Q}_2$ without a nontrivial zero [@terjanian1966]. To check it we need only residues modulo $16$.

## The form of Terjanian

We begin with a form of degree $4$ in three variables:
$$ h(x, y, z) = x^2yz + xy^2z + xyz^2 + x^2y^2 + y^2z^2 + z^2x^2 - x^4 - y^4 - z^4 . $$ {#eq:lpos-terjanian-block}

::: lemma lem:lpos-terjanian (Residues of the block) {lean="none: the proof is long and is left to a later pass"}
Let $x, y, z \in \mathbb{Z}_2$. If at least one of them is odd, then $h(x, y, z) \equiv 3 \pmod 4$. If all three are even, then $h(x, y, z) \equiv 0 \pmod{16}$.
:::

::: proof
The second statement is clear from the degree $4$. For the first we write $h = xyz(x + y + z) + (x^2y^2 + y^2z^2 + z^2x^2) - (x^4 + y^4 + z^4)$. The square of an odd number is $1$ modulo $4$, and that of an even number is $0$. The form is symmetric in $x$, $y$ and $z$, so only the number of odd entries is important.

- *One is odd.* Then $xyz$ is divisible by $4$, and $h \equiv 0 + 0 - 1 = -1$.
- *Two are odd, say $x$ and $y$.* Then $z$ and $x + y + z$ are even, and the first term is divisible by $4$. So $h \equiv 0 + 1 - 2 = -1$.
- *All three are odd.* Each is $1$ or $-1$ modulo $4$. If an even number of them is $-1$, then $xyz \equiv 1$ and $x + y + z \equiv 3$. If an odd number of them is $-1$, then $xyz \equiv -1$ and $x + y + z \equiv 1$. In both cases the product is $-1$. So $h \equiv -1 + 3 - 3 = -1$.
:::

Three blocks give a form in nine variables, and two copies of it with the factors $1$ and $4$ give $18$ variables (@fig:lpos-terjanian):
$$ \begin{aligned} f(x_1, \dots, x_9) &= h(x_1, x_2, x_3) + h(x_4, x_5, x_6) + h(x_7, x_8, x_9) , \\ F(x_1, \dots, x_{18}) &= f(x_1, \dots, x_9) + 4f(x_{10}, \dots, x_{18}) . \end{aligned} $$ {#eq:lpos-terjanian}

::: theorem thm:lpos-terjanian (Terjanian's form) {lean="none: the proof needs the lemma on the residues of the block, which this library has not stated yet"}
The form $F$ of degree $4$ in $18$ variables has only the trivial zero in $\mathbb{Q}_2$. So $\mathbb{Q}_2$ is not a $C_2$ field.
:::

::: proof
First we consider $f$ at a point of $\mathbb{Z}_2^9$ with at least one odd entry. Let $k$ be the number of blocks with an odd entry, so $1 \leq k \leq 3$. By the lemma $f \equiv 3k \pmod 4$, and this is $3$, $2$ or $1$. So $f \not\equiv 0 \pmod 4$.

Suppose that $F$ has a nontrivial zero. We multiply it by a power of $2$ and get a zero $(u, v)$ with $u, v \in \mathbb{Z}_2^9$ and with at least one odd entry. Modulo $4$ we have $0 = F(u, v) \equiv f(u)$, so all entries of $u$ are even. Then $f(u)$ is divisible by $16$. Hence $4f(v) = -f(u)$ is divisible by $16$, and $f(v)$ by $4$. So all entries of $v$ are even too, a contradiction.
:::

::: figure fig:lpos-terjanian {fig=t5-lpos-terjanian width=0.95}
The $18$ variables of Terjanian's form in six blocks. The three upper blocks have the factor $1$ and the three lower ones the factor $4$. A block with an odd entry gives $3$ modulo $4$, and one with even entries gives $0$ modulo $16$. Three blocks are not enough to come back to $0$ modulo $4$, and four blocks would be.
:::

Two facts work together here. The square of an odd number is $1$ modulo $4$, so $h$ has only one value modulo $4$ at the points with an odd entry. And if all entries are even, then the value of $f$ jumps to a multiple of $16$. This leaves room for a second copy with the factor $4$. The next example shows how far this goes.

::: example ex:lpos-more-copies (Why not more copies?)
With four blocks $f$ would have the value $4 \cdot 3 \equiv 0 \pmod 4$ at a point with odd entries, and the proof breaks down. With a third copy $16f$ it breaks down too. For even $u$ we have $f(u) = 16f(\frac u2)$. This is on the same level as the third copy, and together they have six blocks. So this method stops at $3 \cdot 3 \cdot 2 = 18$ variables. For $\mathbb{F}_2((t))$ a form of degree $4$ in $17$ variables has a nontrivial zero by @thm:lpos-lang.
:::

## Almost all primes

The conjecture of Artin is false, but it is not far from the truth.

::: theorem thm:lpos-ax-kochen (Theorem of Ax and Kochen, stated without proof) {lean="none: the book states this result without a proof"}
For each $d \geq 1$ there is a finite set $S_d$ of prime numbers with the following property. If $p \notin S_d$, then each form of degree $d$ over $\mathbb{Q}_p$ in more than $d^2$ variables has a nontrivial zero in $\mathbb{Q}_p$.
:::

Ax and Kochen proved this in 1965 [@axkochen1965], one year before the example of Terjanian. The proof comes from logic. It compares the field $\mathbb{Q}_p$ with $\mathbb{F}_p((t))$ for all $p$ at once. A statement on fields with a valuation that can be written in a language of first order holds in $\mathbb{Q}_p$ for almost all $p$ exactly if it holds in $\mathbb{F}_p((t))$ for almost all $p$. For a fixed $d$ the statement "each form of degree $d$ in $d^2 + 1$ variables has a nontrivial zero" is of this kind. In $\mathbb{F}_p((t))$ it holds for all $p$ by @thm:lpos-lang. The set $S_2$ is empty, and so is $S_3$. We have seen that $2 \in S_4$.

So the two families of fields with the residue field $\mathbb{F}_p$ look more and more alike if $p$ grows. There is a second way in which they become alike, for one fixed $p$.

## Roots of all orders

In $\mathbb{Q}_p$ we adjoin a $p$-th root of $p$, a $p$-th root of this root, and so on. In $\mathbb{F}_p((t))$ we do the same with $t$. Let
$$ K_\infty = \bigcup_n \mathbb{Q}_p(p^{1/p^n}) , \qquad E_\infty = \bigcup_n \mathbb{F}_p((t))(t^{1/p^n}) . $$ {#eq:lpos-towers}
Here $p^{1/p^{n + 1}}$ is a root of $x^p = p^{1/p^n}$, and similarly for $t$.

::: example ex:lpos-same-residue-rings (The same rings modulo $p$ and modulo $t$)
The polynomial $x^{p^n} - p$ is an Eisenstein polynomial. So the ring of integers of $\mathbb{Q}_p(p^{1/p^n})$ is $\mathbb{Z}_p[x]/(x^{p^n} - p)$ by @thm:lunr-eisenstein. In the same way the ring of integers of $\mathbb{F}_p((t))(t^{1/p^n})$ is $\mathbb{F}_p[[t]][x]/(x^{p^n} - t)$. We divide the first ring by $p$ and the second one by $t$:
$$ \mathbb{Z}_p[x]/(x^{p^n} - p,\ p) \cong \mathbb{F}_p[x]/(x^{p^n}) \cong \mathbb{F}_p[[t]][x]/(x^{p^n} - t,\ t) . $$
So the two rings are isomorphic. For $n = 0$ this says only that the residue fields are equal. For larger $n$ the common part $\mathbb{F}_p[x]/(x^{p^n})$ is a long piece of a ring of power series.
:::

In the limit the common part determines all finite extensions.

::: theorem thm:lpos-fontaine-wintenberger (Theorem of Fontaine and Wintenberger, stated without proof) {lean="none: the book states this result without a proof"}
The absolute Galois groups of $K_\infty$ and of $E_\infty$ are isomorphic as topological groups.
:::

The theorem is from 1979 [@fontainewintenberger1979]. $E_\infty$ is a purely inseparable extension of $\mathbb{F}_p((t))$, and both fields have the same absolute Galois group. So the group of $\mathbb{F}_p((t))$ is a closed subgroup of the group of $\mathbb{Q}_p$. In 2012 Scholze extended the comparison from fields to spaces, under the name of tilting [@scholze2012]. T14 has this theory. The ring $R$ of @prop:lwit-tilt is its first step.

::: check chk:lpos-terjanian
1. Compute $h(1, 0, 0)$, $h(1, 1, 0)$, $h(1, 1, 1)$ and $h(1, 1, -1)$.
2. Does the form $f$ in nine variables have a nontrivial zero in $\mathbb{Q}_2$? Does it have one in $\mathbb{R}$?
3. Is $\mathbb{R}$ a $C_r$ field for some $r$?
:::
