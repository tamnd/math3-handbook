---
title: "Step rules and formulas"
---

In Chapter 1 we gave a sequence by a formula for its $n$-th term, such as $a_n = n^2$. With such a formula we can compute the 100th term at once. There is a second way to give a sequence: say where it starts, and say how to get each term from the term before. A spreadsheet works in this way when a column is filled with one formula that refers to the cell above.

## Two ways to give a sequence

::: definition def:rcs-recursive (Recursive rule)
A **recursive rule** for a sequence $(a_n)$ gives one or more first terms, and a rule that computes each later term from the terms before it. An **explicit formula** gives the term $a_n$ directly from the index $n$.
:::

The rule $a_1 = 5$, $a_{n+1} = a_n + 3$ is recursive. It gives the terms 5, 8, 11, 14, and so on, one after the other. To find $a_{100}$ with it, we must first compute the 99 terms before. The formula $a_n = 3n + 2$ is explicit. It gives the same sequence, and it gives $a_{100} = 302$ at once.

::: example ex:rcs-known (Old sequences in a new form)
1. An [[arithmetic-sequence]] with the first term $a$ and the common difference $d$ has the recursive rule $a_1 = a$, $a_{n+1} = a_n + d$. Its explicit formula is $a_n = a + (n - 1)d$, by @prop:ari-nth.
2. A [[geometric-sequence]] with the first term $a$ and the [[common-ratio|common ratio]] $r$ has the rule $a_1 = a$, $a_{n+1} = r a_n$, and the explicit formula $a_n = a r^{n-1}$.
3. The factorials have the rule $1! = 1$, $(n + 1)! = (n + 1) \cdot n!$. The rule uses the index $n$ as well as the term before. The explicit formula is the product $n! = 1 \cdot 2 \cdot 3 \cdots n$.
:::

When the rule is $a_{n+1} = f(a_n)$ for a function $f$, each step runs the machine $f$ once. So $a_2 = f(a_1)$, $a_3 = f(f(a_1))$, and in general $a_n$ is the iterate $f^{n-1}(a_1)$ of S17 (@def:fcomp-iterate).

## The towers of Hanoi

In @exr:dbl-hanoi of S18 we met a puzzle with three pegs and $n$ discs. A move takes the top disc of a peg to another peg, and a disc may never lie on a smaller disc. Let $M_n$ be the least number of moves that take all $n$ discs from the first peg to the third peg.

@fig:rcs-hanoi shows the plan. The largest disc can move only when all other discs are on one other peg. So we move the top $n$ discs to the middle peg, move the largest disc, and move the $n$ discs on top of it. This gives the rule
$$ M_1 = 1, \qquad M_{n+1} = 2M_n + 1. $$
The first terms are 1, 3, 7, 15, 31, 63. Each term is one less than a power of 2, and we guess the explicit formula $M_n = 2^n - 1$.

::: figure fig:rcs-hanoi {fig=s20-rcs-hanoi width=0.85}
The plan for $n + 1$ discs. (a) The start. (b) After $M_n$ moves the top $n$ discs are on the middle peg. (c) One move takes the largest disc to the third peg. (d) After $M_n$ more moves the $n$ discs lie on the largest disc.
:::

A guess from six terms is not a proof. But here we can prove the guess with a general fact about recursive rules.

::: proposition prop:rcs-same-start (The same start and the same rule)
Let a rule compute the term with the index $n + 1$ from $n$ and the term with the index $n$. If two sequences $(a_n)$ and $(b_n)$ both follow this rule, and $a_1 = b_1$, then $a_n = b_n$ for every $n \ge 1$.
:::

::: proof
Suppose that $a_n = b_n$ for some index $n$. The rule computes $a_{n+1}$ from $n$ and $a_n$, and it computes $b_{n+1}$ from $n$ and $b_n$. The inputs are the same, so $a_{n+1} = b_{n+1}$. So the equality passes from each index to the next. It holds for $n = 1$, so it holds for $n = 2$, then for $n = 3$, and in this way for every index. Chapter 8 calls this kind of argument a proof by induction.
:::

So to prove an explicit formula, we check two things: the formula gives the right first term, and the formula follows the rule.

::: example ex:rcs-hanoi-proof (The formula for the towers)
Let $b_n = 2^n - 1$. Then $b_1 = 1 = M_1$. And for every $n$,
$$ 2b_n + 1 = 2(2^n - 1) + 1 = 2^{n+1} - 1 = b_{n+1}, $$
so $(b_n)$ follows the rule $b_{n+1} = 2b_n + 1$. By @prop:rcs-same-start, $M_n = 2^n - 1$ for every $n$. The puzzle with 10 discs needs $2^{10} - 1 = 1023$ moves. The number $2^n - 1$ is also the [[geometric-sum]] $1 + 2 + 4 + \dots + 2^{n-1}$ of Chapter 5.
:::

::: pitfall pit:rcs-no-start (A rule needs its start)
The rule $a_{n+1} = 2a_n + 1$ without a first term does not fix a sequence. From $a_1 = 1$ it gives 1, 3, 7, 15, 31, but from $a_1 = 2$ it gives 2, 5, 11, 23, 47. A recursive rule always comes with its first term, and an explicit formula must agree with that term.
:::

## Rules of the form $a_{n+1} = r a_n + c$

The rule of the towers is a case of the rule $a_{n+1} = r a_n + c$, with fixed numbers $r$ and $c$. Each step runs the linear function $f(x) = rx + c$. For $r \ne 1$, @thm:fcomp-linear-iterate of S17 gives the iterates of $f$ around its [[fixed-point-of-function|fixed point]] $p = \frac{c}{1 - r}$. In the language of sequences it says this.

::: proposition prop:rcs-linear (The rule $a_{n+1} = r a_n + c$)
Let $r \ne 1$, let $p = \frac{c}{1 - r}$, and let $a_{n+1} = r a_n + c$ for every $n \ge 1$. Then
$$ a_n = p + r^{n-1}(a_1 - p) \quad \text{for every } n \ge 1. $$
:::

::: proof
Let $b_n = p + r^{n-1}(a_1 - p)$. Then $b_1 = p + (a_1 - p) = a_1$. Since $p = \frac{c}{1 - r}$, we have $p - rp = c$, so $rp + c = p$. Hence
$$ r b_n + c = rp + c + r^n(a_1 - p) = p + r^n (a_1 - p) = b_{n+1}. $$
So $(b_n)$ has the same start and the same rule as $(a_n)$, and $a_n = b_n$ by @prop:rcs-same-start.
:::

For the towers, $r = 2$ and $c = 1$, so $p = -1$ and $M_n = -1 + 2^{n-1}(1 + 1) = 2^n - 1$ again. The balance of a loan in @prop:cmpd-loan of S18 follows a rule of the same form.

::: example ex:rcs-pond (Fish in a pond)
A pond holds 500 kg of fish. Each year the fishers take 20 % of the fish, and then the young fish add 300 kg. Let $a_n$ be the mass in kg at the start of the year $n$. Then $a_1 = 500$ and $a_{n+1} = 0.8 a_n + 300$. Here $p = \frac{300}{0.2} = 1500$, so
$$ a_n = 1500 - 1000 \cdot 0.8^{n-1}. $$
The masses are 500, 700, 860, 988, and so on. Since $0.8^{n-1}$ gets smaller and smaller, the mass comes closer and closer to 1500 kg, but it stays below it (@fig:rcs-pond). A pond with 1500 kg stays at 1500 kg: the fishers take 300 kg, and the young fish add 300 kg.
:::

::: figure fig:rcs-pond {fig=s20-rcs-pond width=0.7}
The masses $a_n = 1500 - 1000 \cdot 0.8^{n-1}$ of @ex:rcs-pond for $n = 1$ to 15 as dots. They rise towards the fixed point 1500 (dashed line), and each gap to the line is 0.8 times the gap before.
:::

::: check chk:rcs-rules
1. Write the first five terms of the sequence with $a_1 = 2$ and $a_{n+1} = 3a_n - 2$.
2. Give a recursive rule and an explicit formula for the sequence 7, 11, 15, 19, and so on.
3. Use @prop:rcs-same-start to prove that the sequence of question 1 is $a_n = 3^{n-1} + 1$.
4. A rule is $a_{n+1} = 0.5 a_n + 6$. Find the fixed point $p$, and the explicit formula for $a_1 = 20$.
:::
