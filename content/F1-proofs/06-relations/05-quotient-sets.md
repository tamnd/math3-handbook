---
title: Quotient sets and well-defined functions
---

An equivalence relation cuts a set into classes. The next step is to treat each class as a single object. The twelve hours of a clock are the classes of the integers modulo 12, and you can add hours: 10 o'clock plus 4 hours is 2 o'clock. This section makes such sets of classes precise and explains the one danger in working with them.

## The quotient set

::: definition def:quotient-set (Quotient set)
Let $\sim$ be an equivalence relation on a set $A$. The **quotient set** of $A$ by $\sim$ is the set of the equivalence classes,
$$ A/{\sim} = \{[a] : a \in A\} . $$
The quotient map is the function $q \colon A \to A/{\sim}$ with $q(a) = [a]$.
:::

::: lean def:quotient-set
:::

The elements of $A/{\sim}$ are sets, the classes, but we think of each class as one object. The quotient map is surjective, since each class $[a]$ is the value $q(a)$. Two elements have the same value exactly when they are equivalent, by @prop:class-equal-or-disjoint.

::: example ex:rel-integers-mod-n (The integers modulo n)
For congruence modulo $n$ on $\mathbb{Z}$, the quotient set is written $\mathbb{Z}_n$, or $\mathbb{Z}/n\mathbb{Z}$. It has exactly $n$ elements,
$$ \mathbb{Z}_n = \{[0], [1], \dots, [n - 1]\} . $$
Each integer is congruent to its remainder on division by $n$, so each class is one of $[0], \dots, [n - 1]$. These $n$ classes are different, since two remainders $r \neq s$ in $\{0, \dots, n - 1\}$ differ by less than $n$, so $n$ does not divide $r - s$. The twelve hours of the clock are $\mathbb{Z}_{12}$.
:::

## Well-defined functions

We want to define functions on a quotient set. The natural idea is to take a class, pick a representative and compute with it. For this to make sense, the answer must not depend on the representative that we pick.

::: example ex:rel-not-well-defined (A rule that is not a function)
Try to define $f \colon \mathbb{Z}_4 \to \mathbb{Z}$ by $f([a]) = a$. Then $[0] = [4]$, but the rule gives $f([0]) = 0$ and $f([4]) = 4$. The rule gives two different values to one element of $\mathbb{Z}_4$, so it does not define a function. Try instead $g([a]) = a^2$ as a rule from $\mathbb{Z}_4$ to $\mathbb{Z}_4$, with the value $[a^2]$. Now $[0] = [4]$ and $[0^2] = [0] = [16] = [4^2]$, and the next proposition shows that this rule gives a function.
:::

A rule on a quotient set is well defined if equivalent representatives always give the same value. The proposition below says that this condition is all that you need.

::: proposition prop:well-defined-quotient-map (Functions on a quotient set)
Let $\sim$ be an equivalence relation on $A$, and let $g \colon A \to B$ be a function such that
$$ a \sim a' \implies g(a) = g(a') \qquad \text{for all } a, a' \in A . $$
Then there is exactly one function $\bar g \colon A/{\sim} \to B$ with $\bar g([a]) = g(a)$ for each $a \in A$. In other words, $\bar g \circ q = g$.
:::

::: proof
We define $\bar g$ by its graph, as in @def:function: let $\Gamma$ be the set of the pairs $([a], g(a))$ for $a \in A$. We check that each class $C \in A/{\sim}$ is the first entry of exactly one pair of $\Gamma$. There is at least one pair, since $C = [a]$ for some $a$. Suppose that $([a], g(a))$ and $([a'], g(a'))$ are two pairs of $\Gamma$ with $[a] = [a']$. Then $a \sim a'$ by @prop:class-equal-or-disjoint, so $g(a) = g(a')$ by the hypothesis, and the two pairs are equal. So $\Gamma$ is the graph of a function $\bar g$, and $\bar g([a]) = g(a)$.

If $h$ is another function with $h([a]) = g(a)$ for each $a$, then $h$ and $\bar g$ agree at each class, since each class has the form $[a]$. So $h = \bar g$ by @prop:fun-equal-functions.
:::

::: lean prop:well-defined-quotient-map
:::

When we define a function on a quotient set by a formula in a representative, the proof that the formula is well defined is the check of the hypothesis of @prop:well-defined-quotient-map.

::: example ex:rel-addition-mod-n (Addition and multiplication modulo n)
We define the sum and the product of two classes in $\mathbb{Z}_n$ by
$$ [a] + [b] = [a + b], \qquad [a] \cdot [b] = [ab] . $$
We check that both rules are well defined. Let $a \equiv a'$ and $b \equiv b' \pmod{n}$, so $a - a' = nk$ and $b - b' = nl$. Then
$$ (a + b) - (a' + b') = n(k + l), \qquad ab - a'b' = a(b - b') + (a - a')b' = n(al + kb') . $$
So $a + b \equiv a' + b'$ and $ab \equiv a'b' \pmod{n}$, and the classes on the right do not depend on the representatives. On the clock, $[10] + [4] = [14] = [2]$ in $\mathbb{Z}_{12}$.
:::

These rules take two classes as input, so they are functions on $\mathbb{Z}_n \times \mathbb{Z}_n$. The check is the same as in @prop:well-defined-quotient-map, with a pair of representatives in place of one.

## The integers from pairs of natural numbers

Suppose that you know the natural numbers $\mathbb{N} = \{0, 1, 2, \dots\}$ with their addition, but not yet the negative numbers. A quotient set builds the integers. The idea is that a pair $(a, b)$ of natural numbers stands for the difference $a - b$, which may be negative. Many pairs stand for the same difference: $(3, 1)$, $(4, 2)$ and $(7, 5)$ all stand for 2. The condition $a - b = c - d$ uses subtraction, which we do not have yet, so we write it as $a + d = b + c$.

::: definition def:int-pair (Integers as classes of pairs)
On $\mathbb{N} \times \mathbb{N}$ let $(a, b) \sim (c, d)$ mean $a + d = b + c$. The integers are the elements of the quotient set $(\mathbb{N} \times \mathbb{N})/{\sim}$.
:::

::: lean def:int-pair
:::

We must check that $\sim$ is an equivalence relation. It is reflexive, since $a + b = b + a$, and symmetric, since $a + d = b + c$ gives $c + b = d + a$. For transitivity, let $a + d = b + c$ and $c + f = d + e$. Adding the two equations gives
$$ a + d + c + f = b + c + d + e . $$
Now cancel $c + d$ on both sides, which is allowed in $\mathbb{N}$, and get $a + f = b + e$, that is, $(a, b) \sim (e, f)$. @fig:int-from-pairs shows the classes: each class is a diagonal line of the grid $\mathbb{N} \times \mathbb{N}$.

::: figure fig:int-from-pairs {fig=f1-int-from-pairs width=0.45}
The pairs $(a, b)$ with $0 \leq a, b \leq 5$. Each dashed line joins the pairs of one class, and its label is the integer $a - b$ that the class stands for. The class of $(3, 1)$ is the integer 2.
:::

::: proposition prop:int-from-pairs (The integers from pairs)
Let $\sim$ be the relation of @def:int-pair.

1. Each class contains exactly one pair of the form $(m, 0)$ or $(0, m)$ with $m \in \mathbb{N}$, where $(0, 0)$ counts once.
2. The rule $[(a, b)] + [(c, d)] = [(a + c, b + d)]$ is well defined.
3. The map $\mathbb{N} \to (\mathbb{N} \times \mathbb{N})/{\sim}$, $m \mapsto [(m, 0)]$, is injective and keeps addition: $[(m, 0)] + [(k, 0)] = [(m + k, 0)]$.
:::

::: proof
1. Let $(a, b)$ be a pair. If $a \geq b$, let $m = a - b \in \mathbb{N}$. Then $a + 0 = b + m$, so $(a, b) \sim (m, 0)$. If $a < b$, let $m = b - a$. Then $a + m = b + 0$, so $(a, b) \sim (0, m)$. Two different pairs of this form are not equivalent: $(m, 0) \sim (k, 0)$ means $m = k$, $(0, m) \sim (0, k)$ means $k = m$, and $(m, 0) \sim (0, k)$ means $m + k = 0$, so $m = k = 0$.

2. Let $(a, b) \sim (a', b')$ and $(c, d) \sim (c', d')$, so $a + b' = b + a'$ and $c + d' = d + c'$. Adding gives $(a + c) + (b' + d') = (b + d) + (a' + c')$, which says $(a + c, b + d) \sim (a' + c', b' + d')$.

3. If $[(m, 0)] = [(k, 0)]$, then $m + 0 = 0 + k$, so $m = k$. The sum is $[(m + k, 0 + 0)] = [(m + k, 0)]$ by the rule of part 2.
:::

::: lean prop:int-from-pairs
:::

So the class $[(m, 0)]$ can serve as the natural number $m$, and we write $-m$ for the class $[(0, m)]$. Part 1 says that each integer is $m$ or $-m$ for a natural number $m$, as you expect. Chapter 11 completes this construction: it defines multiplication and the order, proves the rules of arithmetic, and builds the rational numbers from the integers in the same way.

::: check chk:rel-quotients
1. Compute $[5] + [9]$ and $[5] \cdot [9]$ in $\mathbb{Z}_{12}$, as classes $[r]$ with $0 \leq r < 12$.
2. Is the rule $f([a]) = [2a]$ from $\mathbb{Z}_6$ to $\mathbb{Z}_6$ well defined? Is the rule $h([a]) = [a]$ from $\mathbb{Z}_6$ to $\mathbb{Z}_4$?
3. Which pair of the form $(m, 0)$ or $(0, m)$ lies in the class of $(2, 7)$? Which integer is this class?
:::
