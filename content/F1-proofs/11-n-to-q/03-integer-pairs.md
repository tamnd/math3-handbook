---
title: The integers as a quotient
---

In $\mathbb{N}$ the equation $x + 5 = 2$ has no solution. Chapter 6 built the integers to repair this (@def:int-pair): a pair $(a, b)$ of natural numbers stands for the difference $a - b$, and $(a, b) \sim (c, d)$ means $a + d = b + c$. The integers are the classes, and $\mathbb{Z}$ is the quotient set $(\mathbb{N} \times \mathbb{N})/{\sim}$. Chapter 6 proved that the addition
$$ [(a, b)] + [(c, d)] = [(a + c, b + d)] $$
is well defined, and that the classes $[(m, 0)]$ form a copy of $\mathbb{N}$ (@prop:int-from-pairs). The proofs there used the rules of addition and cancellation in $\mathbb{N}$, and @sec:nat-arithmetic has now proved these rules from the axioms. This section adds the negatives, the multiplication and the order, and states the rules of $\mathbb{Z}$.

## Negatives

Define $-[(a, b)] = [(b, a)]$. The rule is well defined: if $a + b' = b + a'$, then $b + a' = a + b'$, which says $(b, a) \sim (b', a')$. And
$$ [(a, b)] + [(b, a)] = [(a + b, a + b)] = [(0, 0)] , $$
the class of 0. So each integer $x$ has a negative $-x$ with $x + (-x) = 0$. Now each equation $x + y = w$ in $\mathbb{Z}$ has the solution $x = w + (-y)$, and we write $w - y$ for $w + (-y)$. Subtraction always works in $\mathbb{Z}$. The equation $x + 5 = 2$ has the solution $x = [(2, 5)] = [(0, 3)]$, which is $-3$.

## Multiplication

Which product should $[(a, b)] \cdot [(c, d)]$ be? If the pairs stand for $a - b$ and $c - d$, then school algebra gives
$$ (a - b)(c - d) = (ac + bd) - (ad + bc) , $$
and the right side has no minus signs inside the brackets. This suggests the definition
$$ [(a, b)] \cdot [(c, d)] = [(ac + bd, ad + bc)] . $$ {#eq:nq-int-mul}
The algebra above is only a guide: we cannot use it as a proof, since the integers do not exist yet when we make the definition. What we must prove is that the rule is well defined.

::: proposition prop:nq-int-mul (Multiplication of integers is well defined)
If $(a, b) \sim (a', b')$ and $(c, d) \sim (c', d')$, then
$$ (ac + bd, ad + bc) \sim (a'c' + b'd', a'd' + b'c') . $$
:::

::: proof
We change one pair at a time. First let $(a, b) \sim (a', b')$, so $a + b' = a' + b$. Call this number $t$. We must show
$$ (ac + bd) + (a'd + b'c) = (ad + bc) + (a'c + b'd) . $$
Collect the terms with $c$ and the terms with $d$. The left side is $(a + b')c + (a' + b)d = tc + td$. The right side is $(a + b')d + (a' + b)c = td + tc$. So the two sides are equal. The formula @eq:nq-int-mul does not change when we swap the two pairs, since multiplication in $\mathbb{N}$ is commutative. So the same argument changes the second pair. Doing the two changes one after the other gives the claim, by transitivity.
:::

::: lean prop:nq-int-mul
:::

Now we can compute with signs. With $2 = [(2, 0)]$, $-2 = [(0, 2)]$ and $-3 = [(0, 3)]$:
$$ 2 \cdot (-3) = [(2 \cdot 0 + 0 \cdot 3, \; 2 \cdot 3 + 0 \cdot 0)] = [(0, 6)] = -6, \qquad (-2) \cdot (-3) = [(0 \cdot 0 + 2 \cdot 3, \; 0 \cdot 3 + 2 \cdot 0)] = [(6, 0)] = 6 . $$
Minus times minus is plus because the product of the two second entries, $2 \cdot 3$, lands in the first entry of the result. It is not an extra rule. It follows from the definition, and the definition is the only one that keeps the distributive law (@exr:nq-minus-times-minus).

## Order

For integers, $[(a, b)] \leq [(c, d)]$ means $a + d \leq b + c$ in $\mathbb{N}$. The idea is $a - b \leq c - d$, with the minus signs moved across. @exr:nq-int-order asks you to prove that this is well defined. On the copy of $\mathbb{N}$ it is the old order: $[(m, 0)] \leq [(n, 0)]$ means $m + 0 \leq 0 + n$, that is, $m \leq n$.

::: proposition prop:nq-int-rules (The rules of ℤ)
Let $0 = [(0, 0)]$ and $1 = [(1, 0)]$. For all integers $x, y, w$:

1. $x + y = y + x$, $(x + y) + w = x + (y + w)$, $x + 0 = x$, and $x + (-x) = 0$;
2. $xy = yx$, $(xy)w = x(yw)$, $x \cdot 1 = x$, and $x(y + w) = xy + xw$;
3. $0 \neq 1$, and if $xy = 0$, then $x = 0$ or $y = 0$;
4. $\leq$ is a total order; if $x \leq y$, then $x + w \leq y + w$; and if $0 \leq x$ and $0 \leq y$, then $0 \leq xy$;
5. the map $\mathbb{N} \to \mathbb{Z}$, $m \mapsto [(m, 0)]$, is injective, and it keeps sums, products and the order.
:::

::: proof
Each rule turns into a rule of $\mathbb{N}$ when we write the integers as classes of pairs. We prove three rules, and the others go the same way.

Commutativity of the product: $[(c, d)] \cdot [(a, b)] = [(ca + db, cb + da)]$, and this is $[(ac + bd, ad + bc)]$ by the commutativity of $+$ and $\cdot$ in $\mathbb{N}$.

No zero divisors: by part 1 of @prop:int-from-pairs, each integer is $[(m, 0)]$ or $[(0, m)]$ with $m \in \mathbb{N}$. By @eq:nq-int-mul, the product of two such classes is $[(mn, 0)]$ or $[(0, mn)]$. It is 0 only if $mn = 0$, and then $m = 0$ or $n = 0$ by @prop:nq-mul-rules.

The image of a product: $[(m, 0)] \cdot [(n, 0)] = [(mn + 0, m \cdot 0 + 0 \cdot n)] = [(mn, 0)]$.
:::

::: lean prop:nq-int-rules
:::

A set with an addition and a multiplication that obey parts 1 and 2 is a commutative ring. Part 3 makes $\mathbb{Z}$ an integral domain, and A1 studies such structures. From now on we identify the natural number $m$ with the integer $[(m, 0)]$, as part 5 allows. We write the integers as $\dots, -2, -1, 0, 1, 2, \dots$ and forget the pairs.

::: check chk:nq-int
1. Compute $[(1, 4)] \cdot [(5, 2)]$ with @eq:nq-int-mul. Which integer is it?
2. Prove that $-(-x) = x$ for each integer $x$.
3. Why does the definition of $[(a, b)] \leq [(c, d)]$ use $a + d \leq b + c$, and not $a \leq c$? Find two pairs that show the problem with $a \leq c$.
:::
