---
title: Aryabhata and the kuttaka
---

The *Aryabhatiya* is a book of stanzas on astronomy. We read it in the translation of Clark, where the second section, in 33 stanzas, "deals with mathematics" [@clark1930, p. xi]. In the third section the author gives his age (p. 54):

> When three yugapādas and sixty times sixty years had elapsed (from the beginning of the yuga) then twenty-three years of my life had passed.

Clark counts the years from the start of the Kaliyuga and arrives at the year 499. In his words, "It is natural to take this as the date of composition of the treatise" (p. 55).

## A value of the circle

Stanza 10 of the mathematical part gives a ratio (p. 28):

> Add 4 to 100, multiply by 8, and add 62,000. The result is approximately the circumference of a circle of which the diameter is 20,000.

The rule gives $62832/20000 = 3.1416$. Its distance from $\pi$ is $7.35 \cdot 10^{-6}$, which puts it between Liu Hui's $157/50$ and Zu's $355/113$ in @fig:cnin-pi-values. The word "approximately" is in the translation, and the text does not say how the value was found.

## The rule of stanzas 32 and 33

Clark calls the rule of stanzas 32 and 33 "the famous Indian method (kuttaka)". He finds the same terms in Brahmagupta, XVIII, 3-5, and leaves open which rule is earlier (p. xiv). The **kuttaka** solves $ax - by = c$ in integers. It divides $b$ by $a$, then each divisor by its remainder (*reciprocal division*), and builds a column, the *chain*, from the quotients. The process "is only sketchily presented" (p. 42), and the stanzas end with its aim (p. 43):

> The result is the number which will satisfy both divisors and both agras.

An *agra* is a remainder, so the problem asks for a number with given remainders on two divisors. Each condition is an equation $ax - by = c$, which the theorem treats. The last remainder is multiplied by an "assumed number" (*mati*) (p. 42), and $c$ is taken "plus or minus" (p. 45).

::: theorem thm:cnin-kuttaka (The kuttaka) {lean="none: a downward induction on the chain with one identity at each step, written out in full here"}
Let $a, b \ge 1$ and $c$ be integers, and let $g = \gcd(a, b)$. Put $r_{-1} = b$ and $r_0 = a$, and divide
$$ r_{i-1} = q_{i+1} r_i + r_{i+1}, \qquad 0 \le r_{i+1} < r_i, \qquad i = 0, 1, \dots, k-1, $$ {#eq:cnin-reciprocal}
where $k \ge 1$ and $r_k \ge 1$.

1. Suppose that integers $t$ and $s$ satisfy $r_k t - r_{k-1} s = (-1)^k c$. Put $u_k = t$, $u_{k+1} = s$, and $u_i = q_{i+1} u_{i+1} + u_{i+2}$ for $i = k-1, \dots, 0$. Then $a u_0 - b u_1 = c$.
2. Such $t$ and $s$ exist if and only if $g$ divides $c$.
3. If $g$ divides $c$, the solutions of $ax - by = c$ are $x = u_0 + nb/g$, $y = u_1 + na/g$ for integers $n$.
:::

::: proof
For 1, we prove $r_i u_i - r_{i-1} u_{i+1} = (-1)^i c$ by induction downward from $i = k$, where it is the hypothesis. If it holds for $i + 1$, then by @eq:cnin-reciprocal
$$ \begin{aligned} r_i u_i - r_{i-1} u_{i+1} &= r_i (q_{i+1} u_{i+1} + u_{i+2}) - (q_{i+1} r_i + r_{i+1}) u_{i+1} \\ &= -(r_{i+1} u_{i+1} - r_i u_{i+2}), \end{aligned} $$
which is $(-1)^i c$. At $i = 0$ this reads $a u_0 - b u_1 = c$.

For 2, each step of @eq:cnin-reciprocal keeps the common divisors of the pair, so $\gcd(r_{k-1}, r_k) = g$. By @prop:div-linear-solvable, $r_k t - r_{k-1} s = \pm c$ has a solution if and only if $g$ divides $c$.

For 3, let $(x, y)$ be a solution. Then $a(x - u_0) = b(y - u_1)$, so $(a/g)(x - u_0) = (b/g)(y - u_1)$. Since $a/g$ and $b/g$ are coprime, $b/g$ divides $x - u_0$ (@lem:div-coprime-divides). Write $x - u_0 = nb/g$, and then $y - u_1 = na/g$. Each such pair is a solution, since $a \cdot nb/g = b \cdot na/g$.
:::

The chain uses the quotients from the last to the first, as the back substitution of the extended algorithm of Euclid does (@alg:extended-euclid, @thm:bezout). The sign $(-1)^k$ is the "plus or minus" of the text.

::: example ex:cnin-paramesvara (Paramesvara's example)
Clark takes this example from the commentator Paramesvara (pp. 44-47): find $x$ with $8x - 29y = 4$ and $17x - 45z = 7$.

*First equation.* Dividing 29 by 8 gives the quotients 3, 1, 1, 1 and stops at the remainder 1, with the divisor 2. The assumed number is 6, because $(6 - 4)/2 = 1$ (p. 45). So $k = 4$, $t = 6$ and $s = 1$. @fig:cnin-kuttaka shows the chain. Its top 73 leaves 15 on division by 29, and $8 \cdot 15 - 29 \cdot 4 = 4$.

*Second equation.* Here 3 is taken because $(3 + 7)/5 = 2$ (p. 45). Since $1 \cdot 3 - 5 \cdot 2 = -7$, the chain solves $17x - 45z = -7$ with top 34, and Paramesvara takes $45 - 34 = 11$ (p. 46).

*Both together.* Now $x = 15 + 29w$ must leave 11 on division by 45, so $29w - 45v = -4$. The chain gives $w = 34$ and $x = 1001$, "the smallest number which will satisfy both equations" (p. 47). The other solutions differ from 1001 by multiples of $29 \cdot 45 = 1305$.
:::

::: figure fig:cnin-kuttaka {fig=f12-cnin-kuttaka width=0.8}
The first equation of Paramesvara's example, $8x - 29y = 4$. Left: the reciprocal division and the assumed number 6. Right: the chain, built from the bottom up by the rule of @thm:cnin-kuttaka. The top number 73 gives the remainder 15.
:::

*What the restatement loses.* The theorem fixes where the division stops and which sign to use, but the verses do not. Clark asks: "Must it be carried to the point where the last remainder is 1? Must the number of quotients taken to make the chain be even in number?" (p. 47). He also notes that the rule strictly covers only the third process, and takes the single equation for granted (p. 47). The word *matigunam* is hard to read, and Clark rejects one translation of it (pp. 43-44). So the theorem is one reading of the stanzas, the one that follows Paramesvara and Brahmagupta.

::: check chk:cnin-kuttaka

1. Run the kuttaka on $8x - 29y = 4$ with the assumed number 2 in place of 6. What is $s$, and what is the top of the chain?
2. Check that 1001 leaves remainder 4 when $8 \cdot 1001$ is divided by 29, and remainder 7 when $17 \cdot 1001$ is divided by 45.
3. Why does the theorem need $(-1)^k$, and how does the second equation of @ex:cnin-paramesvara deal with it?

:::
