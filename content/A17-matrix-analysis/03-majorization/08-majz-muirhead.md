---
title: Muirhead's inequality
---

Muirhead published the theorem in 1902 for integer exponents. The proof below works for all real exponents $\ge 0$.

Let $a \in [0, \infty)^n$ be a list of exponents, and let $x \in (0, \infty)^n$. Put
$$ M_a(x) = \sum_{\sigma} x_{\sigma(1)}^{a_1} x_{\sigma(2)}^{a_2} \cdots x_{\sigma(n)}^{a_n} , $$ {#eq:majz-muirhead-sum}
where the sum runs over all $n!$ permutations $\sigma$ of $\{1, \dots, n\}$. For $n = 3$ and variables $x, y, z$ we get
$$ \begin{aligned} M_{(3,0,0)} &= 2(x^3 + y^3 + z^3) , \qquad M_{(1,1,1)} = 6xyz , \\ M_{(2,1,0)} &= x^2y + x^2z + y^2x + y^2z + z^2x + z^2y . \end{aligned} $$

The sum $M_a(x)$ does not change when we permute the entries of $x$, or the entries of $a$. For the second claim, let $a'_i = a_{\pi(i)}$. Then the term of $\sigma$ in $M_{a'}$ is the term of $\sigma \circ \pi^{-1}$ in $M_a$.

::: theorem thm:majz-muirhead (Muirhead's inequality) {lean="none: Mathlib has no majorization"}
Let $a, b \in [0, \infty)^n$. Then $M_a(x) \le M_b(x)$ for every $x \in (0, \infty)^n$ if and only if $a \prec b$.
:::

::: proof
Let $a \prec b$. By part 2 of @lem:majz-transfers there are T-transforms with $a = T_r \cdots T_1 b$. So it is sufficient to show $M_{Tb} \le M_b$ for one T-transform $T$, and then to apply this $r$ times. Let $T$ act on the places $j$ and $k$. Choose a permutation $\pi$ that moves $j$ and $k$ to $1$ and $2$, and permute the entries of $Tb$ and of $b$ by $\pi$. This changes neither sum, so we may assume $j = 1$ and $k = 2$. Then, for some $t \in [0, 1]$, with $a = Tb$,
$$ a_1 = tb_1 + (1 - t)b_2 , \qquad a_2 = (1 - t)b_1 + tb_2 , \qquad a_i = b_i \quad (i \ge 3) . $$
Put $c = a_1 + a_2 = b_1 + b_2$.

For each $\sigma$ let $\sigma'$ be $\sigma$ with the values $\sigma(1)$ and $\sigma(2)$ exchanged. The permutations fall into pairs $\{\sigma, \sigma'\}$. Fix a pair, and put $u = x_{\sigma(1)}$, $v = x_{\sigma(2)}$, $w = u/v$ and $R = \prod_{i \ge 3} x_{\sigma(i)}^{a_i}$. The pair gives $R(u^{a_1}v^{a_2} + u^{a_2}v^{a_1})$ to $M_a(x)$, and $R(u^{b_1}v^{b_2} + u^{b_2}v^{b_1})$ to $M_b(x)$. Let $h(\beta) = w^\beta + w^{-\beta}$ for real $\beta$. Since $a_2 = c - a_1$,
$$ u^{a_1}v^{a_2} + u^{a_2}v^{a_1} = (uv)^{c/2} \, h(a_1 - c/2) , $$
and in the same way the pair gives $R(uv)^{c/2} h(b_1 - c/2)$ to $M_b(x)$.

The function $h$ is even. By @thm:bder-chain-rule, $h'(\beta) = (\log w)(w^\beta - w^{-\beta})$. For $\beta \ge 0$ both factors are $\ge 0$ if $w \ge 1$, and both are $\le 0$ if $w < 1$. So $h' \ge 0$ on $[0, \infty)$, and $h$ is increasing there by @prop:derivative-sign-monotone. Now
$$ a_1 - \frac{c}{2} = (2t - 1) \frac{b_1 - b_2}{2} , \qquad b_1 - \frac{c}{2} = \frac{b_1 - b_2}{2} , $$
so $|a_1 - c/2| \le |b_1 - c/2|$. Hence $h(a_1 - c/2) \le h(b_1 - c/2)$. We multiply by $R(uv)^{c/2} > 0$ and add over all pairs. This gives $M_a(x) \le M_b(x)$.

Conversely, let $M_a \le M_b$ on $(0, \infty)^n$. Fix $1 \le k \le n - 1$ and $s > 1$, and let $x$ have $k$ entries equal to $s$ and $n - k$ entries equal to $1$. Each term of $M_a(x)$ is $s^e$, where $e$ is a sum of $k$ entries of $a$. One $\sigma$ sends the places of the $k$ largest entries of $a$ to the places of the entries $s$, so one term is $s^{S_k(a)}$. All terms are positive, so $M_a(x) \ge s^{S_k(a)}$. Each term of $M_b(x)$ is at most $s^{S_k(b)}$ by @eq:majz-max-form, since $s > 1$. So $M_b(x) \le n! \, s^{S_k(b)}$, and
$$ s^{S_k(a) - S_k(b)} \le n! \qquad \text{for all } s > 1 . $$
If $S_k(a) > S_k(b)$, the left side is unbounded as $s \to \infty$. So $S_k(a) \le S_k(b)$. For $k = n$ let $x = (s, \dots, s)$ with $s > 0$. Then $M_a(x) = n! \, s^{S_n(a)}$ and $M_b(x) = n! \, s^{S_n(b)}$. So $s^{S_n(a) - S_n(b)} \le 1$ for all $s > 0$. With $s > 1$ we get $S_n(a) \le S_n(b)$, and with $s < 1$ we get the reverse. So $a \prec b$.
:::

The first half of the proof uses no form of the AM-GM inequality, so it gives a proof of that inequality. By part 5 of @prop:majz-order, $(1, \dots, 1) \prec (n, 0, \dots, 0)$. Here $M_{(1, \dots, 1)}(x) = n! \, x_1 \cdots x_n$ and $M_{(n, 0, \dots, 0)}(x) = (n - 1)! \sum_i x_i^n$. So the theorem gives $x_1 \cdots x_n \le \frac1n \sum_i x_i^n$, and with $x_i = y_i^{1/n}$ this is the AM-GM inequality $(y_1 \cdots y_n)^{1/n} \le (y_1 + \dots + y_n)/n$ for positive $y_i$.

::: example ex:majz-muirhead-three (Three variables)
We have $(1, 1, 1) \prec (2, 1, 0) \prec (3, 0, 0)$. For the second relation, the T-transform on the places 1 and 2 with $t = 2/3$ sends $(3, 0, 0)$ to $(2, 1, 0)$. So, for positive $x, y, z$,
$$ 6xyz \le x^2y + x^2z + y^2x + y^2z + z^2x + z^2y \le 2(x^3 + y^3 + z^3) . $$
:::

The variables must be positive. For $x = (-1, 0, 0)$, each term of $M_{(2,1,0)}(x)$ contains two different variables, so $M_{(2,1,0)}(x) = 0$. But $M_{(3,0,0)}(x) = -2$. So the inequality fails at this point, although $(2, 1, 0) \prec (3, 0, 0)$.

::: check chk:majz-muirhead
1. Compute $M_{(1,1,0)}$ and $M_{(2,0,0)}$ in three variables, and write the inequality that @thm:majz-muirhead gives.
2. Show that neither $M_{(4,1,1)} \le M_{(3,3,0)}$ nor $M_{(3,3,0)} \le M_{(4,1,1)}$ holds on all of $(0, \infty)^3$.
3. Use the theorem to compare $M_{(2,2,0)}$ and $M_{(3,1,0)}$.
:::
