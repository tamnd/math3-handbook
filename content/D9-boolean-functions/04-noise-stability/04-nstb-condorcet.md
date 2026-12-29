---
title: Condorcet's circle
---

Now there are three candidates $a$, $b$ and $c$, and each voter ranks them. A ranking such as $a > b > c$ puts $a$ first and $c$ last. There are six rankings. Condorcet proposed in 1785 that the candidates meet in pairs: for each pair, the candidate that more voters put higher wins. He also saw that the three pair results can go round in a circle.

::: definition def:nstb-election (Election with three candidates) {lean="none: planned for Math3/D9/Ch04Noise.lean, which is not written yet"}
Let $n \ge 1$. A *profile* gives each of $n$ voters one of the six rankings of $a$, $b$ and $c$. It gives three *pair votes* $x, y, z \in \{-1, 1\}^n$:

1. $x_i = -1$ if voter $i$ puts $a$ above $b$, and $x_i = 1$ otherwise;
2. $y_i = -1$ if voter $i$ puts $b$ above $c$, and $y_i = 1$ otherwise;
3. $z_i = -1$ if voter $i$ puts $c$ above $a$, and $z_i = 1$ otherwise.

Three functions $f, g, h \colon \{-1, 1\}^n \to \{-1, 1\}$ decide the pairs: $f(x) = -1$ means that society puts $a$ above $b$, and in the same way $g(y)$ decides $b$ against $c$ and $h(z)$ decides $c$ against $a$. The result is *rational* if it is a ranking. If $f(x) = g(y) = h(z)$, the result is a circle, and we call it a **Condorcet paradox**.
:::

So $-1$ is "true" for the statements "$a$ beats $b$", "$b$ beats $c$" and "$c$ beats $a$". All three true is the circle $a > b > c > a$, and all three false is the circle $b > a$, $c > b$, $a > c$. Each other triple of results orders the three candidates. A voter's own ranking is not a circle. So the six rankings are the six triples $(x_i, y_i, z_i)$ that are *not all equal*, and every such triple comes from one ranking. @fig:nstb-nae shows them as six vertices of the cube $\{-1, 1\}^3$.

::: figure fig:nstb-nae {fig=d9-nstb-nae width=0.6}
The cube $\{-1, 1\}^3$ of the triples $(x_i, y_i, z_i)$. Each of the six labelled vertices is one ranking of $a$, $b$ and $c$. The two hollow vertices $(-1, -1, -1)$ and $(1, 1, 1)$ are the two circles. Each edge from a hollow vertex goes to a ranking. The coordinate $x_i$ grows to the right, $y_i$ grows upward and $z_i$ grows into the page.
:::

::: example ex:nstb-three-voters (Three voters with a circle)
Voter 1 has the ranking $a > b > c$, voter 2 has $b > c > a$ and voter 3 has $c > a > b$. Let $f = g = h = \mathrm{Maj}_3$. Voters 1 and 3 put $a$ above $b$, voters 1 and 2 put $b$ above $c$, and voters 2 and 3 put $c$ above $a$. So $x = (-1, 1, -1)$, $y = (-1, -1, 1)$, $z = (1, -1, -1)$, and each majority is $-1$. Each pair is decided by $2 : 1$, and the result is the circle of @fig:nstb-circle.

A program counts the profiles of three voters: $12$ of the $6^3 = 216$ profiles give a circle under the majority, a fraction $\frac{1}{18}$. Take the circle $a > b$, $b > c$, $c > a$. A voter agrees with at most two of these three results, and each result needs two voters. So each voter agrees with exactly two, and has one of the rankings $a > b > c$, $b > c > a$ and $c > a > b$. Each result has exactly two voters, so the three voters have three different rankings. The other circle uses the three rotations of $a > c > b$ in the same way. There are $3! = 6$ ways to give each set of three rotations to the three voters, so $2 \cdot 6 = 12$.
:::

::: figure fig:nstb-circle {fig=d9-nstb-circle width=0.85}
The three rankings of @ex:nstb-three-voters, and the three pair results. Each arrow points from the winner to the loser, and each pair is decided by $2 : 1$. The arrows go round in a circle, so no ranking agrees with all three results.
:::

We now let each voter choose a ranking at random. Under *impartial culture* the $n$ rankings are independent and uniform on the six rankings. Kalai saw in 2002 that a noise stability gives the probability of a rational result.

::: theorem thm:nstb-kalai (Kalai's formula) {lean="none: planned for Math3/D9/Ch04Noise.lean, which is not written yet"}
Let $f \colon \{-1, 1\}^n \to \{-1, 1\}$ decide each of the three pairs, so $g = h = f$. Under impartial culture, the result is rational with the probability
$$ \Pr[\text{rational}] = \frac{3}{4} - \frac{3}{4} \operatorname{Stab}_{-1/3}[f] . $$ {#eq:nstb-kalai}
:::

::: proof
For $a, b, c \in \{-1, 1\}$, the function $\mathrm{NAE}(a, b, c) = \frac{3}{4} - \frac{1}{4}(a b + b c + c a)$ is $0$ if $a = b = c$, since then the sum is $3$. Otherwise two of the three numbers are equal and the third differs, so the sum is $1 - 1 - 1 = -1$ and $\mathrm{NAE} = 1$. So
$$ \begin{aligned} \Pr[\text{rational}] &= \mathbb{E}[\mathrm{NAE}(f(x), f(y), f(z))] \\ &= \frac{3}{4} - \frac{1}{4} \big( \mathbb{E}[f(x) f(y)] + \mathbb{E}[f(y) f(z)] + \mathbb{E}[f(z) f(x)] \big) . \end{aligned} $$
Now we find the law of the pair $(x, y)$. The triples $(x_i, y_i, z_i)$ of different voters are independent, and each is uniform on the six triples that are not all equal. If $x_i = y_i = a$, then $z_i = -a$, so one of the six triples has these values and $\Pr[x_i = y_i = a] = \frac{1}{6}$. If $x_i = a$ and $y_i = -a$, both values of $z_i$ give a triple that is not all equal, so $\Pr[x_i = a, y_i = -a] = \frac{2}{6}$. These are the numbers $\frac{1 + \rho a b}{4}$ of @eq:nstb-correlated with $\rho = -\frac{1}{3}$. So $(x, y)$ is a $(-\frac{1}{3})$-correlated pair, and $\mathbb{E}[f(x) f(y)] = \operatorname{Stab}_{-1/3}[f]$. The six triples do not change under the rotation $(x_i, y_i, z_i) \mapsto (y_i, z_i, x_i)$, so the pairs $(y, z)$ and $(z, x)$ have the same law. The three means are equal, and @eq:nstb-kalai follows.
:::

For a dictator $f = x_1$, @eq:nstb-kalai gives $\frac{3}{4} + \frac{3}{4} \cdot \frac{1}{3} = 1$: society copies voter 1, whose ranking is never a circle. For $\mathrm{Maj}_3$, @ex:nstb-majority-three gives $\operatorname{Stab}_{-1/3} = \frac{3}{4} (-\frac{1}{3}) + \frac{1}{4} (-\frac{1}{27}) = -\frac{7}{27}$, so the probability is $\frac{3}{4} + \frac{7}{36} = \frac{17}{18}$. This agrees with the count of @ex:nstb-three-voters.

::: corollary cor:nstb-guilbaud (Guilbaud's number) {lean="none: planned for Math3/D9/Ch04Noise.lean, which is not written yet"}
Let $f = g = h = \mathrm{Maj}_n$ with odd $n$. Under impartial culture, as $n \to \infty$,
$$ \Pr[\text{rational}] \to \frac{3}{4} + \frac{3}{2\pi} \arcsin \frac{1}{3} = 0.91226 \ldots $$ {#eq:nstb-guilbaud}
:::

::: proof
By @eq:nstb-kalai and part 1 of @thm:nstb-majority at $\rho = -\frac{1}{3}$, the probability tends to $\frac{3}{4} - \frac{3}{4} \cdot \frac{2}{\pi} \arcsin(-\frac{1}{3})$. The function $\arcsin$ is odd, so this is @eq:nstb-guilbaud.
:::

A program computes @eq:nstb-kalai from the weights of the majority. For $n = 1$, $3$ and $5$ it also counts all $6^n$ profiles, and the two methods agree.

| $n$ | $\Pr[\text{rational}]$ | Decimal |
| --- | --- | --- |
| $3$ | $\frac{17}{18}$ | $0.94444$ |
| $5$ | $\frac{67}{72}$ | $0.93056$ |
| $7$ | $\frac{10789}{11664}$ | $0.92498$ |
| $9$ | $\frac{774323}{839808}$ | $0.92202$ |
| limit | $\frac{3}{4} + \frac{3}{2\pi} \arcsin \frac{1}{3}$ | $0.91226$ |

So with many voters and the majority, a circle comes in almost 9 percent of the elections. This is a model, and real voters are not uniform. In @exr:nstb-culture you find a law of the rankings under which every odd rule gives no circle.

::: check chk:nstb-condorcet

1. Which ranking gives the triple $(1, -1, 1)$?
2. Find $\Pr[\text{rational}]$ when $f = g = h$ is the parity $\chi_{[3]}$.
3. Why is $\mathbb{E}[x_i y_i] = -\frac{1}{3}$ negative? Give a reason in words.
:::
