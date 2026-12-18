---
title: Remainders and weights
---

Parity is the remainder modulo 2. When a move changes a quantity by a multiple of 3, or of 5, or of some other $n$, the remainder modulo $n$ is an invariant. We then work with [[congruence|congruences]] as in F1 Chapter 9. Often the right quantity is not a plain sum but a weighted sum, with weights chosen so that every move adds a multiple of $n$.

## The chameleons

The next puzzle is old and has appeared in many collections. An island has 13 grey, 15 brown and 17 crimson chameleons. When two chameleons of different colours meet, both change to the third colour. No other change of colour happens. Can all 45 chameleons end up with one colour?

Write the state as $(g, b, c)$, the numbers of grey, brown and crimson chameleons. A meeting of a grey and a brown chameleon gives $(g - 1, b - 1, c + 2)$, and the other meetings are alike. Each meeting adds $-1$ to two counts and $+2$ to the third, so it changes every difference of two counts by 0 or by $\pm 3$. The differences $g - b$, $b - c$ and $c - g$ modulo 3 are invariants.

At the start, $g - b = -2$, $b - c = -2$ and $c - g = 4$, and none of these is divisible by 3. If all chameleons had one colour, two counts would be 0, and their difference would be divisible by 3. So the answer is no.

The invariant says more. All chameleons can become crimson only if $g \equiv b \pmod 3$ at the start, since $g = b = 0$ at the end. An exercise shows that this condition is also enough, apart from a trivial exception.

## The pentagon game

The next problem was Problem 2 of the USA Mathematical Olympiad of 2011 [@usamo2011].

::: example ex:ivt-pentagon (USAMO 2011, Problem 2)
An integer is written at each vertex of a regular pentagon, and the five integers add up to 2011. A turn picks an integer $m$, which may be negative, and two neighbouring vertices. It subtracts $m$ from the integers at these two vertices and adds $2m$ at the vertex opposite them, the one adjacent to neither. The game is won at a vertex if, after some turns, that vertex has 2011 and the other four have 0. Prove that for any choice of the starting integers, the game can be won at exactly one vertex.
:::

Number the vertices $0, 1, 2, 3, 4$ round the pentagon, and read the numbers modulo 5, so that vertex 4 is next to vertex 0. Let $x_i$ be the integer at vertex $i$. The vertex opposite the side $\{i + 2, i + 3\}$ is $i$, so a turn adds $2m$ to $x_i$ and $-m$ to $x_{i+2}$ and $x_{i+3}$, for some $i$ and $m$. @fig:ivt-pentagon shows a turn.

::: figure fig:ivt-pentagon {fig=d11-ivt-pentagon}
A turn of the pentagon game. Left: the vertices carry the weights 0 to 4, the turn acts at vertex 0 and at the marked side opposite it. Right: after the turn with $m = 100$. The sum stays 2011 and the weighted sum stays 3 modulo 5.
:::

The sum of the five integers does not change, but the sum is fixed at 2011 by the problem and does not tell vertices apart. Give vertex $i$ the weight $i$ and look at
$$ W = 0 \cdot x_0 + 1 \cdot x_1 + 2 \cdot x_2 + 3 \cdot x_3 + 4 \cdot x_4 . $$
A turn at vertex $i$ changes $W$ by $2m$ times the weight of vertex $i$, minus $m$ times the weights of the vertices $i + 2$ and $i + 3$. The weight of each vertex is congruent modulo 5 to its number, so the change is congruent modulo 5 to
$$ 2m \cdot i - m (i + 2) - m (i + 3) = -5m \equiv 0 . $$
So $W \bmod 5$ is an invariant.

::: proposition prop:ivt-pentagon-unique (At most one winning vertex)
In the pentagon game, the game can be won only at the vertex $k$ with $k \equiv W \pmod 5$, where $W$ is the weighted sum of the starting integers.
:::

::: proof
If the game is won at vertex $k$, the final state has $x_k = 2011$ and the other entries 0, so its weighted sum is $2011k \equiv k \pmod 5$. Since $W \bmod 5$ is an invariant, $k \equiv W \pmod 5$, and only one vertex $k$ in $\{0, 1, 2, 3, 4\}$ satisfies this.
:::

This proves half of the problem: at most one vertex. The other half asks for moves that win the game at that vertex. @exr:ivt-pentagon-win builds them. The number 2011 played a part: it is not divisible by 5, so the final weighted sum $2011k$ tells the vertex $k$.

## The MIU puzzle

D. Hofstadter opens his book Gödel, Escher, Bach [@hofstadter1979] with a puzzle about strings of the letters M, I and U. We start with the string MI and may use four rules. Here $x$ and $y$ stand for any strings, possibly empty.

1. If a string ends with I, we may add U at the end: $x\mathrm{I} \to x\mathrm{IU}$.
2. We may double everything after the M: $\mathrm{M}x \to \mathrm{M}xx$.
3. We may replace III by U: $x\mathrm{III}y \to x\mathrm{U}y$.
4. We may delete UU: $x\mathrm{UU}y \to xy$.

Can we reach the string MU? @fig:ivt-miu shows the first strings that the rules make.

::: figure fig:ivt-miu {fig=d11-ivt-miu}
The strings made from MI by one, two and three rules. Under each string is its number of letters I modulo 3. It is 1 or 2 for every string, never 0.
:::

::: proposition prop:ivt-miu (MU cannot be reached)
For every string made from MI by the four rules, the number of letters I is not divisible by 3. In particular, MU cannot be made.
:::

::: proof
Let $n$ be the number of letters I. Rules 1 and 4 do not change $n$. Rule 3 lowers $n$ by 3. Rule 2 doubles $n$. So $n \bmod 3$ is not an invariant, but the property "$n$ is not divisible by 3" is kept by every rule: if $3 \nmid n$, then $3 \nmid n - 3$, and $3 \nmid 2n$ since 3 is prime and $3 \nmid 2$. MI has $n = 1$, so every string made from it has $3 \nmid n$. MU has $n = 0$.
:::

::: lean prop:ivt-miu
:::

The invariant here is the truth value of a statement, "$3 \nmid n$", rather than a number. Any function of the state will do, as long as no move changes it, at least on the states that can occur.

::: check chk:ivt-remainders
1. Change the chameleons to 14 grey, 15 brown and 17 crimson. For which single colour does the invariant allow all chameleons to end with that colour?
2. In the pentagon game, the integers at the vertices $0, 1, 2, 3, 4$ are $1000, 1011, 0, 0, 0$. At which vertex can the game be won?
3. Which of the strings MUII, MIIIIII and MUUU does @prop:ivt-miu rule out?
:::
