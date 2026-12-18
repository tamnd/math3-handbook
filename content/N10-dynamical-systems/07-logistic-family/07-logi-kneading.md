---
title: Kneading sequences
---

The superstable cycles of @sec:logi-feigenbaum, and the periods that appear as $\mu$ grows, depend on the order of points along the interval and on little else. This section records that order in words over three letters. The idea goes back to Metropolis, Stein and Stein [@metropolis1973], who found that the superstable cycles of many families appear in the same order. Milnor and Thurston built a theory on it [@milnor1988].

## Unimodal maps and itineraries

::: definition def:logi-unimodal (Unimodal map)
A continuous map $f : [0, 1] \to [0, 1]$ is a **unimodal map** if $f(0) = f(1) = 0$ and there is a point $c \in (0, 1)$ such that $f$ is strictly increasing on $[0, c]$ and strictly decreasing on $[c, 1]$. The point $c$ is its *turning point*.
:::

For $0 < \mu \le 4$ the logistic map $f_\mu$ is unimodal with $c = \frac12$. So is the tent map of @prop:orb-tent-logistic, and so is $\mu \sin(\pi x)$ for $0 < \mu \le 1$. A unimodal map folds the interval once: it stretches $[0, c]$ and $[c, 1]$ over the same interval $[0, f(c)]$, the second one reversed.

The *itinerary* of a point $x$ is the sequence $A(x) = A_0 A_1 A_2 \ldots$ with
$$ A_k = \begin{cases} L & \text{if } f^k(x) < c , \\ C & \text{if } f^k(x) = c , \\ R & \text{if } f^k(x) > c . \end{cases} $$ {#eq:logi-itinerary}
If $f^k(x) = c$, the itinerary stops at the letter $C$, since the orbit of $c$ has its own name.

::: definition def:logi-kneading (Kneading sequence)
The **kneading sequence** $K(f)$ of a unimodal map $f$ is the itinerary $A(f(c))$ of the critical value $f(c)$.
:::

For example, at $\mu = s_1 = 1 + \sqrt5$ the orbit of $\frac12$ is a $2$-cycle, $f(\frac12) > \frac12$ and $f^2(\frac12) = \frac12$, so $K(f_{s_1}) = RC$. At $\mu = 4$ the orbit of $\frac12$ is $\frac12, 1, 0, 0, \ldots$, so $K(f_4) = RLLL\ldots$. A superstable parameter of period $m$ has a kneading sequence of $m$ letters that ends in $C$.

## The order of itineraries

The branch $R$ reverses the order of points, and itineraries are ordered so as to respect this. We order the letters by $L < C < R$.

::: definition def:logi-parity-order (Parity-lexicographic order)
Let $A \ne B$ be two itineraries, and let $k$ be the first index with $A_k \ne B_k$. Then $A \prec B$ if either the common part $A_0 \ldots A_{k-1}$ contains an even number of letters $R$ and $A_k < B_k$, or it contains an odd number and $A_k > B_k$.
:::

For example, $RLR\ldots \prec RLL\ldots$: the common part $RL$ has one letter $R$, so the larger third letter gives the smaller word.

::: proposition prop:logi-itinerary-order (Itineraries are monotone)
Let $f$ be unimodal and $x < y$. Then $A(x) \preceq A(y)$.
:::

::: proof
If $A(x) = A(y)$ there is nothing to prove. Otherwise let $k$ be the first index with $A_k(x) \ne A_k(y)$. We show by induction on $i \le k$ that $f^i$ is strictly monotone on $[x, y]$, increasing if and only if $A_0 \ldots A_{i-1}$ has an even number of letters $R$. For $i = 0$ this holds. Let $i < k$. Since $f^i$ is strictly monotone, $f^i(x) \ne f^i(y)$, so the common letter $A_i$ is not $C$. Thus $f^i(x)$ and $f^i(y)$ lie on the same side of $c$, and so does the interval between them, which is $f^i([x, y])$. On that side $f$ is strictly increasing for the letter $L$ and strictly decreasing for $R$, which gives the claim for $i + 1$.

Now let the common part have an even number of letters $R$. Then $f^k(x) < f^k(y)$, so $A_k(x) \le A_k(y)$, and since the letters differ, $A_k(x) < A_k(y)$. This means $A(x) \prec A(y)$. For an odd number, $f^k(x) > f^k(y)$ and $A_k(x) > A_k(y)$, which again means $A(x) \prec A(y)$.
:::

Every point $y$ of the interval satisfies $f(y) \le f(c)$, so $A(f(y)) \preceq K(f)$ by the proposition. The itinerary $A(f^k(y))$ is $A(y)$ with its first $k$ letters removed. So every itinerary, with at least one letter removed, is at most $K(f)$. The kneading sequence is the largest itinerary that the map allows after one step, and it constrains all the others. Milnor and Thurston built on this a theory in which the kneading sequence determines much of the combinatorics of the map [@milnor1988].

## Kneading in the logistic family

@fig:logi-kneading shows the first twelve letters of $K(f_\mu)$ for $2.9 \le \mu \le 4$. A letter can change only where $f_\mu^k(\frac12) = \frac12$, that is, at a superstable parameter, since $f_\mu^k(\frac12)$ depends continuously on $\mu$.

::: figure fig:logi-kneading {fig=n10-logi-kneading panels=1 width=1.0}
The kneading sequence of $f_\mu$ for $2.9 \le \mu \le 4$. Row $k$, counted from the top, shows the side of $\frac12$ on which $f_\mu^k(\frac12)$ lies: $R$ in the accent colour, $L$ light. The superstable parameters $s_1$, $s_2$, $s_3$ of the cascade and the superstable parameter of period three are marked. The first row is $R$ throughout, since $f_\mu(\frac12) = \frac{\mu}{4} > \frac12$ for $\mu > 2$.
:::

::: theorem thm:logi-monotone-kneading (Monotonicity of kneading)
As $\mu$ increases from $2$ to $4$, the kneading sequence $K(f_\mu)$ does not decrease in the order of @def:logi-parity-order. The set of periods of $f_\mu$ only grows with $\mu$.
:::

The theorem is due to Milnor and Thurston [@milnor1988]. Their proof uses complex analysis, and we do not give it. The statement fails for some other unimodal families, where cycles can appear and then vanish again.

Together with @thm:logi-sharkovskii, the theorem orders the first appearance of each period. The set of periods of $f_\mu$ is a tail of the Sharkovskii order, and the tail grows with $\mu$. So the periods $1, 2, 4, 8, \ldots$ appear first, in the cascade. Then come the periods $2^a m$ with $a \ge 1$ and $m \ge 3$ odd, larger powers $2^a$ first, and last of all the odd periods, from large to small. Period $3$ appears last, at $\mu = 1 + \sqrt8$.

The superstable words of the cascade follow a rule. Write the kneading sequence at $s_n$ as $W_n C$, so $W_1 = R$, $W_2 = RLR$ and $W_3 = RLRRRLR$. Then
$$ W_{n+1} = W_n \, x \, W_n , $$ {#eq:logi-doubling-word}
where the letter $x \in \{ L, R \}$ is chosen so that $W_n x$ contains an odd number of letters $R$. For $W_1 = R$ the letter is $x = L$, and for $W_2 = RLR$ it is $x = R$. The word at $s_4$ is $RLRRRLRLRLRRRLRC$, and the program of @alg:logi-superstable confirms it. The superstable cycle of period $3$, at $\mu = 3.8319$, has the word $RLC$. The same rule, started from $W = RL$, gives $RLLRLC$, the word of the superstable cycle of period $6$ in the period-three window, at $\mu = 3.8446$.

The kneading sequence also leads past $\mu = 4$. For $\mu > 4$ the map sends a middle interval out of $[0, 1]$, the points that stay form a Cantor set, and every sequence of $L$ and $R$ is the itinerary of exactly one of them. Chapter 8 studies maps of this kind through the shift on sequences.

::: check chk:logi-kneading
1. Which is larger in the order of @def:logi-parity-order, $RRL\ldots$ or $RRR\ldots$? And $RLLR\ldots$ or $RLLL\ldots$?
2. Show that $K(f_\mu) = RRR\ldots$ for $2 < \mu \le 3$.
3. Use @eq:logi-doubling-word to find $W_4$ from $W_3$.
:::
