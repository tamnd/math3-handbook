---
title: Coding with brackets
---

We write the symbols of both sources in a new way. A symbol of the first source is a pair $(t, b)$ of a *type* $t \in \{1, -1\}$ and a bit $b \in \{0, 1\}$. All four pairs have the probability $\frac14$, so the type and the bit are independent and fair. Read the type $1$ as an open bracket and the type $-1$ as a close bracket. Let $A = \{1, -1\} \times \{0, 1\}$.

The frequent symbol of the second source is $o$, an open bracket without a bit. The other four symbols are close brackets with two bits: $B = \{ o \} \cup \{0, 1\}^2$. So $q(o) = \frac12$ and $q(b, b') = \frac18$. If we look only at the types, both sources give a sequence of fair signs, since a close bracket has the probability $4 \cdot \frac18 = \frac12$. In the first text each bracket has one bit. In the second an open bracket has none and a close bracket has two. The code moves the bit of each open bracket to a close bracket.

## Partners

Let $t = (t_i)_{i \in \mathbb{Z}}$ be a sequence of signs. Let $S_0 = 0$ and $S_{i+1} - S_i = t_i$ for all $i \in \mathbb{Z}$. An open bracket at $i$ has the *partner* $j$ if $j > i$ is the least place with $S_{j+1} = S_i$. This is the usual rule for brackets. At the partner $t_j = -1$. Conversely, let $t_j = -1$, and let $i$ be the largest place $i < j$ with $S_i = S_{j+1}$, if there is one. Then $t_i = 1$, and $j$ is the partner of $i$. So partners come in pairs, one open and one close bracket. How long must we wait for a partner?

::: lemma lem:orn-open (Open brackets)
Let the signs be independent and fair. For $n \ge 1$ the probability that an open bracket has no partner among the next $n$ places is
$$ u_n = 2^{-n} \binom{n}{\lfloor n/2 \rfloor} . $$ {#eq:orn-open}
The same holds for a close bracket and the $n$ places before it. So almost surely each bracket has a partner.
:::

::: proof
Let the open bracket be at the place $0$. It has no partner among the places $1, \dots, n$ exactly if $t_1 + \dots + t_l \ge 0$ for $1 \le l \le n$. Change the signs: the new walk has a maximum $M_n = 0$ in the sense of @thm:brown-walk-reflection. Here $S_n$ is the place of the new walk after $n$ steps. That theorem gives $\mathbb{P}(M_n = 0) = \mathbb{P}(S_n = 0) + \mathbb{P}(S_n = 1)$. Only one of the two terms is positive, depending on the parity of $n$. It is $u_n$, since a walk of $n$ steps that ends at $0$ or $1$ has $\lfloor n/2 \rfloor$ steps down. The signs at the places $1, \dots, n$ are independent of the sign at $0$, so the probability is the same given that the bracket at $0$ is open. For a close bracket read the sequence backwards and change all signs. This does not change the law.

For even $n$ we have $u_n = \frac{(n-1)(n-3) \cdots 1}{n(n-2) \cdots 2}$. Since $u_n^2 \le \prod_{i \le n/2} \frac{2i-1}{2i} \cdot \frac{2i}{2i+1} = \frac{1}{n+1}$, this tends to $0$, and $u_n$ never increases with $n$. So a fixed bracket has a partner almost surely, and there are countably many places.
:::

By Stirling's formula $u_n$ is about $\sqrt{2 / (\pi n)}$. The first values are $u_{10} = 0.246$, $u_{100} = 0.0796$ and $u_{1000} = 0.0252$. The mean waiting time is $1 + \sum_{n \ge 1} u_n = \infty$.

## The code

Let $D$ be the set of the sequences of signs in which each bracket has a partner. By @lem:orn-open it has the measure $1$ for fair signs, and $\sigma D = D$.

::: theorem thm:orn-meshalkin (Meshalkin's code)
The shifts of $p = (\frac14, \frac14, \frac14, \frac14)$ and $q = (\frac12, \frac18, \frac18, \frac18, \frac18)$ are isomorphic. For a text $x = (t_i, b_i)_{i \in \mathbb{Z}}$ with $t \in D$ let $\varphi(x) = y$ with
$$ y_i = o \ \text{ if } t_i = 1, \qquad y_j = (b_i, b_j) \ \text{ if } t_j = -1 \text{ and } j \text{ is the partner of } i . $$ {#eq:orn-code}
Then $\varphi$ is an isomorphism.
:::

::: proof
*A bijection.* The types of $y$ are the types of $x$. Let $X'$ and $Y'$ be the sets of the texts of the first and the second kind whose types lie in $D$. From $y \in Y'$ we get $x$ back: a close bracket at $j$ with the bits $(b, b')$ says that $b_j = b'$, and that the partner of $j$ has the bit $b$. Each open bracket has exactly one partner, so this gives each bit of $x$ once. Hence $\varphi : X' \to Y'$ is a bijection.

*Measurable in both directions.* The event that $j$ is the partner of $i$ depends on finitely many signs. So each symbol $y_j$ is a measurable function of $x$, and each symbol $x_i$ is one of $y$. The rules use only the order of the places and not their names, so $\varphi(\sigma x) = \sigma \varphi(x)$.

*The measure.* Under $p^{\mathbb{Z}}$ the sequence $t$ of the types and the sequence $b$ of the bits are independent, and all bits are independent and fair. Fix a $t \in D$. Then $y_j$ for a close bracket $j$ is the pair of the bits at two places, and different close brackets use different places. So for this $t$ the pairs $y_j$ are independent, and each is uniform on $\{0, 1\}^2$. Now let $F$ be a finite set of places, and prescribe a symbol $w_i \in B$ for each $i \in F$. Let $c$ be the number of the $w_i$ that are close brackets. The types at the places of $F$ are right with probability $2^{-\lvert F \rvert}$. By @thm:fub-tonelli for the product of the laws of $t$ and $b$, the event $y_i = w_i$ for all $i \in F$ has the probability $2^{-\lvert F \rvert} \cdot 4^{-c} = \prod_{i \in F} q(w_i)$. So $\varphi_* p^{\mathbb{Z}}$ and $q^{\mathbb{Z}}$ agree on cylinders, and they are equal.
:::

::: example ex:orn-twenty (Twenty symbols)
For a text that nobody chose, take the first $20$ digits of $\pi - 3$ in base $4$. They are $0210\,0333\,1222\,2020\,2011$. A digit $a$ gives the type "open" if $a \in \{0, 1\}$, and the bit is $a \bmod 2$. In the rows below a bracket stands with its bit.

| place | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $x$ | $(0$ | $)0$ | $(1$ | $(0$ | $(0$ | $)1$ | $)1$ | $)1$ | $(1$ | $)0$ |
| $y$ | $o$ | $00$ | $o$ | $o$ | $o$ | $01$ | $01$ | $11$ | $o$ | $10$ |

| place | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $x$ | $)0$ | $)0$ | $)0$ | $(0$ | $)0$ | $(0$ | $)0$ | $(0$ | $(1$ | $(1$ |
| $y$ | $?0$ | $?0$ | $?0$ | $o$ | $00$ | $o$ | $00$ | $o$ | $o$ | $o$ |

The brackets at $3, 4, 5$ have the partners $8, 7, 6$. The partners of the close brackets at $11, 12, 13$ come before the place $1$, so their first bits are unknown here. The partners of $18, 19, 20$ come later, and the way back needs them (@fig:orn-brackets).
:::

::: figure fig:orn-brackets {fig=n16-orn-brackets width=0.95}
The text of @ex:orn-twenty. An arc joins each open bracket to its partner. The bit moves along the arc. Six brackets have their partners outside the picture.
:::

Meshalkin proved in 1959 that these two shifts are isomorphic [@meshalkin1959].

::: check chk:orn-meshalkin
1. In @ex:orn-twenty, which symbols of $y$ change if the bit at the place $4$ changes?
2. What is the probability that an open bracket at $i$ has its partner at $i + 1$? And at $i + 3$?
3. The second half of the proof fixes $t$ and lets $b$ vary. What would go wrong if two close brackets used the same bit?
:::
