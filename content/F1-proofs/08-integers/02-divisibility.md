---
title: Divisibility
---

A baker puts 12 rolls into bags, the same number in each bag, with no roll left over. She can use bags of 1, 2, 3, 4, 6 or 12 rolls, but not bags of 5, since two bags of 5 leave 2 rolls and three bags need 15. The numbers that work are the numbers $d$ with $12 = d \cdot k$ for a whole number $k$ of bags. This section makes this idea precise for all integers, negative ones included, and proves the rules that we use in the rest of the chapter.

## Divisors and multiples

::: definition def:divides (Divisibility)
Let $a$ and $b$ be integers. We say that $a$ **divides** $b$, and write $a \mid b$, if there is an integer $k$ with $b = ak$. Then $a$ is a **divisor** of $b$, and $b$ is a **multiple** of $a$. If $a$ does not divide $b$, we write $a \nmid b$.
:::

::: lean def:divides
:::

To prove $a \mid b$, you find the integer $k$. To prove $a \nmid b$, you show that no integer $k$ works. Some examples:

- $3 \mid 12$, since $12 = 3 \cdot 4$. Also $-3 \mid 12$, since $12 = (-3)(-4)$, and $3 \mid -12$.
- $5 \nmid 12$. If $12 = 5k$, then $k$ is between 2 and 3, since $5 \cdot 2 < 12 < 5 \cdot 3$, and no integer lies between 2 and 3 (@ex:int-between).
- $a \mid 0$ for each integer $a$, since $0 = a \cdot 0$. So each integer, 0 included, divides 0.
- $0 \mid b$ only for $b = 0$, since $0 \cdot k = 0$ for each $k$.
- $1 \mid b$ and $-1 \mid b$ for each $b$, since $b = 1 \cdot b = (-1)(-b)$.
- $a \mid b$ if and only if $-a \mid b$, if and only if $a \mid -b$. So signs do not matter for divisibility, and we can often assume $a, b \geq 0$.

The even integers of Chapter 3 (@def:even) are the multiples of 2. The divisors of 12 are $\pm 1, \pm 2, \pm 3, \pm 4, \pm 6$ and $\pm 12$, twelve in all, and the positive ones are the bag sizes of the baker.

::: pitfall pit:div-bar-not-slash
The sign $a \mid b$ is a statement, which is true or false. The fraction $a / b$ is a number. So $3 \mid 12$ is true, $12 \mid 3$ is false, and $12 / 3 = 4$. Do not write "$3 \mid 12 = 4$", which mixes the two, and note the order: in $a \mid b$, the divisor comes first, while in $b / a$ it comes second. Also note that "$a \mid b$" makes sense for $a = 0$, while "$b / 0$" does not.
:::

## The rules of divisibility

We prove the rules from the definition. Each proof follows one pattern: write each hypothesis $a \mid b$ as an equation $b = ak$ with a name for $k$, compute, and find the integer that the conclusion needs.

::: proposition prop:divides-rules (Rules of divisibility)
For all integers $a$, $b$, $c$, $x$ and $y$:

1. $a \mid a$;
2. if $a \mid b$ and $b \mid c$, then $a \mid c$;
3. if $a \mid b$ and $a \mid c$, then $a \mid bx + cy$;
4. if $a \mid b$ and $b \neq 0$, then $\lvert a \rvert \leq \lvert b \rvert$;
5. if $a \mid b$ and $b \mid a$, then $a = b$ or $a = -b$.
:::

::: proof
1. $a = a \cdot 1$.
2. Let $b = ak$ and $c = bl$ with integers $k$ and $l$. Then $c = (ak)l = a(kl)$, and $kl$ is an integer.
3. Let $b = ak$ and $c = al$. Then $bx + cy = akx + aly = a(kx + ly)$, and $kx + ly$ is an integer.
4. Let $b = ak$. Since $b \neq 0$, both $a \neq 0$ and $k \neq 0$, so $\lvert a \rvert > 0$ and $\lvert k \rvert \geq 1$. Multiply $1 \leq \lvert k \rvert$ by $\lvert a \rvert$ (@prop:int-order-rules, part 3): $\lvert a \rvert \leq \lvert a \rvert \lvert k \rvert = \lvert b \rvert$.
5. If $b = 0$, then $a = bl = 0$ for some $l$, so $a = b$. If $b \neq 0$, then $a \neq 0$ too, since $0$ divides only $0$. By part 4, $\lvert a \rvert \leq \lvert b \rvert$ and $\lvert b \rvert \leq \lvert a \rvert$. So $\lvert a \rvert = \lvert b \rvert$, and $a = \pm b$.
:::

::: lean prop:divides-rules
:::

Part 3 is the rule that we use most often. An expression $bx + cy$ with integers $x$ and $y$ is an integer combination of $b$ and $c$, and the rule says: a common divisor of $b$ and $c$ divides each integer combination of them. Two special cases are $a \mid b + c$ and $a \mid b - c$. Part 4 says that a nonzero integer has only finitely many divisors, all between $-\lvert b \rvert$ and $\lvert b \rvert$. On the positive integers, parts 1, 2 and 5 say that divisibility is reflexive, transitive and antisymmetric: it is the partial order of @ex:rel-divides-order.

::: example ex:div-consecutive (Consecutive integers)
Let $n$ be an integer, and let $d$ be a positive integer with $d \mid n$ and $d \mid n + 1$. By part 3 with $x = -1$ and $y = 1$, $d$ divides $(n + 1) - n = 1$. By part 4, $d \leq 1$, so $d = 1$. Two consecutive integers have no common positive divisor except 1.
:::

::: example ex:div-combination (An integer combination)
Suppose $7 \mid 2n + 3$. Does 7 divide $5n + 4$? Look for a combination that removes $n$: $5(2n + 3) - 2(5n + 4) = 15 - 8 = 7$. So $2(5n + 4) = 5(2n + 3) - 7$, and 7 divides the right side by part 3. So $7 \mid 2(5n + 4)$. To conclude $7 \mid 5n + 4$, we would need to cancel the factor 2. That step needs a fact about 7 and 2 that we prove in @sec:bezout (@lem:div-coprime-divides). For now, check one case: $n = 2$ gives $2n + 3 = 7$ and $5n + 4 = 14$.
:::

::: example ex:div-not-rule (A rule that fails)
Is it true that if $a \mid bc$, then $a \mid b$ or $a \mid c$? No: $6 \mid 4 \cdot 9 = 36$, but $6 \nmid 4$ and $6 \nmid 9$. Chapter 9 proves that the rule is true when $a$ is a prime. A single counterexample is enough to show that a rule is false.
:::

::: check chk:div-divides
1. Is $-4 \mid 20$? Is $20 \mid -4$? Is $0 \mid 0$? Give a reason for each answer.
2. List the positive divisors of 18 and of 30, and the positive divisors that they have in common.
3. Prove that if $a \mid b$, then $a^2 \mid b^2$.
4. Find integers $a$, $b$ and $c$ with $a \mid b + c$, but $a \nmid b$ and $a \nmid c$.
:::
