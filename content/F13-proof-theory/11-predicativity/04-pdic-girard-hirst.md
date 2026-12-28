---
title: A power of ω costs a jump
---

Suppose that you believe in an order $X$: no infinite sequence falls in it. Do you then believe in $\omega^X$ too? In Chapter 4, one such step after the other led from $\omega$ to all ordinals below $\varepsilon_0$. Now we ask what one step costs. We look for the sets that a proof of "if $X$ is a well-order, then so is $\omega^X$" must have, and we do so over the weak theory $\mathsf{RCA}_0$ of Chapter 10.

## Two forms of well-order

An order of a set $A$ of numbers is given as a set of pairs, and we write $x <_X y$. It is *linear* if any two different members of $A$ are comparable. In @sec:soar-five it is a well-order if each nonempty subset of $A$ has a first member. In Chapter 3 we looked at falling sequences instead. In $\mathsf{RCA}_0$ both forms say the same, but one direction needs some care.

::: lemma lem:pdic-well-order-forms (Two forms of well-order) {lean="none: Mathlib has the theorem itself, but no theories of numbers and sets in two sorts"}
$\mathsf{RCA}_0$ proves for each linear order $X$ of a set $A$ of numbers: each nonempty set $Z \subseteq A$ has a first member if and only if there is no function $g$ with $g(i + 1) <_X g(i)$ for all $i$.
:::

::: proof
In $\mathsf{RCA}_0$. Let $Z$ be nonempty without a first member. Let $g(0)$ be the least number in $Z$, and let $g(i + 1)$ be the least number $z$ in $Z$ with $z <_X g(i)$. This function exists by @lem:soar-recursion, and it falls.

Now let $g$ be a falling function. We want its range as the set $Z$. But a one-to-one function need not have a range in $\mathsf{RCA}_0$ (@ex:soar-range-of-f). So we pass to a part of the sequence. The members of the sequence are different numbers. Only $b + 1$ numbers are at most $b$, so among any $b + 2$ members one is larger than $b$ *as a number*. Let $h(0) = g(0)$, and let $h(n + 1)$ be the next member of the sequence after $h(n)$ that is a larger number than $h(n)$. The function $h$ still falls in $X$, but its numbers grow, so $h(n) \ge n$. Hence $z$ is in the range of $h$ exactly if $h(n) = z$ for some $n \le z$. This is a bounded condition, so the range is a set. It has no first member.
:::

::: definition def:pdic-omega-power (The order $\omega^X$) {lean="none: Mathlib has no theories of numbers and sets in two sorts"}
Let $X$ be a linear order of a set of numbers. The members of $\omega^X$ are the finite sums $\omega^{x_1} + \dots + \omega^{x_l}$ with members $x_1 \ge x_2 \ge \dots \ge x_l$ of $X$. To compare two sums, take the first place where they differ. The sum with the smaller exponent there is smaller. If there is no such place, the shorter sum is smaller.
:::

This is the comparison of @def:onot-code. A sum is a finite list of numbers, so $\mathsf{RCA}_0$ can form the set $\omega^X$ and its order, and proves that it is linear. We write $\omega^x \cdot n$ for $n$ equal terms.

::: example ex:pdic-omega-three (An order with three members)
Let $X$ have the members $a < b < c$. Each member of $\omega^X$ is $\omega^c \cdot i + \omega^b \cdot j + \omega^a \cdot k$ with natural numbers $i, j, k$, and we compare first $i$, then $j$, then $k$. So $\omega^X$ has the type $\omega^3$. A falling sequence is
$$ \omega^c , \quad \omega^b \cdot 2 + \omega^a , \quad \omega^b \cdot 2 , \quad \omega^b + \omega^a \cdot 1000 , \quad \omega^b + \omega^a \cdot 999 , \quad \dots $$
It has to end, since $X$ has no falling sequence. But look at the first exponents. They are $c, b, b, b, \dots$, and they fall only sometimes. Will the first exponent change once more? At no stage can you see this from the sums so far.
:::

::: theorem thm:pdic-girard-hirst (One power, one jump) {lean="none: Mathlib has no theories of numbers and sets in two sorts"}
Over $\mathsf{RCA}_0$ the following are equivalent.

1. $\mathsf{ACA}_0$.
2. For each linear order $X$ of a set of numbers: if $X$ is a well-order, then $\omega^X$ is a well-order.
:::

*From 1 to 2.* This is @exr:onot-descent-back. Let $M_0 > M_1 > M_2 > \dots$ be a falling sequence in $\omega^X$. If the exponent at some place changes again and again while all exponents before it stand still, then these exponents give a falling sequence in $X$. If not, then at each place $p$ there is a final exponent $c_p$, and the sequence $c_1, c_2, \dots$ goes down strictly infinitely often. The step that costs something is the sequence $(c_p)$. The question of the example, "does the exponent at place $p$ change again?", is asked for each $p$. Arithmetical comprehension answers all these questions at once, and $\mathsf{ACA}_0$ has the induction that the proof uses.

The other direction is the hard one. The principle is only about orders, and we have to get sets from it.

## The plan

We work in $\mathsf{RCA}_0$ and assume 2. By @lem:soar-range it is enough to show that each one-to-one function $f$ has a range. We go this way.

1. From $f$ we make a linear order $X$ of the numbers.
2. Each falling sequence in $X$ would tell us the range of $f$.
3. We do not see a falling sequence in $X$. But we can write one down in $\omega^{X'}$, where $X'$ is a small change of $X$.
4. By the principle $X'$ has a falling sequence, and it gives one in $X$.

The word that carries the proof is this. Let $n \le s$. We say that $n$ is *true at $s$* if $f(k) > f(n)$ for all $k$ with $n < k \le s$, and that $n$ is *true* if it is true at all $s \ge n$. So $n$ is true if no later value is smaller than $f(n)$. Each number $s$ is true at $s$. If $n$ is true, then the question whether a number $v \le f(n)$ is a value of $f$ is decided by $f(0), \dots, f(n)$. So true numbers are what we want. But that $n$ is true is a statement about *all* later stages.

::: example ex:pdic-true-numbers (The function of Chapter 10)
Take the function of @ex:soar-range-of-f: $f(0) = 2$, $f(1) = 0$, $f(2) = 5$, $f(3) = 3$, and $f(j) = 2j$ for $j \ge 4$. The number 0 is not true, since $f(1) < f(0)$. The number 2 is true at 2, but not at 3, since $f(3) < f(2)$. The true numbers are $1, 3, 4, 5, \dots$
:::

*The order $X$.* For $n < m$ we put $m <_X n$ if $n$ is true at $m$, and $n <_X m$ if not. Think of the numbers coming one by one. The new number $m$ goes below all numbers that are true at $m$, and above all others. In the example this gives

$$ 0 <_X 2 <_X \dots <_X 6 <_X 5 <_X 4 <_X 3 <_X 1 . $$ {#eq:pdic-order-example}

The true numbers form a sequence that falls from the top. @fig:pdic-girard-hirst shows the function and the order.

::: figure fig:pdic-girard-hirst {fig=f13-pdic-girard-hirst width=0.95}
Above, the values of $f$ in @ex:pdic-true-numbers. A full dot is a true number: no dot to the right of it is lower. Below, the same numbers in the order $X$, from small to large. The true numbers fall from the right end, and the numbers 0 and 2 stand at the left.
:::

## The proof from orders to sets

::: proof {of=thm:pdic-girard-hirst}
We prove that 2 implies 1, in $\mathsf{RCA}_0$. Let $f$ be one-to-one.

*Step 1: $X$ is a linear order.* The definition is a bounded formula with the parameter $f$, so $X$ is a set. Of two different numbers exactly one is smaller. Let $a <_X b$ and $b <_X c$. Then $a$, $b$ and $c$ are different numbers, and we show $a <_X c$. We look at the largest of the three numbers.

- *It is $a$.* Then $b$ is true at $a$. If $b < c$, then $b <_X c$ says that $b$ is not true at $c$. But $c < a$, a contradiction. So $c < b$, and $c$ is true at $b$. In particular $f(c) < f(b)$. All values between $b$ and $a$ are larger than $f(b)$, so $c$ is true at $a$, and $a <_X c$.
- *It is $b$.* Then $a$ is not true at $b$, and $c$ is true at $b$. If $c < a$, then $c$ is true at $a$, so $a <_X c$. If $a < c$, take $k$ with $a < k \le b$ and $f(k) < f(a)$. If $k \le c$, then $a$ is not true at $c$. If $k > c$, then $f(c) < f(k) < f(a)$, and again $a$ is not true at $c$. So $a <_X c$.
- *It is $c$.* Then $b$ is not true at $c$, and we show that $a$ is not true at $c$. If $a < b$, then $a$ is not true at $b$, so not at $c$. If $b < a$, then $b$ is true at $a$, but some $k$ with $a < k \le c$ has $f(k) < f(b)$. Since $f(b) < f(a)$, the number $a$ is not true at $c$.

*Step 2: a falling sequence in $X$ gives the range of $f$.* Let $x_0 >_X x_1 >_X x_2 >_X \dots$ be a function that falls in $X$.

- Each $x_i$ is true. Suppose that $n = x_i$ is not true, and take $k > n$ with $f(k) < f(n)$. Then $n$ is not true at any $m \ge k$, so $n <_X m$ for all these $m$. Hence only numbers below $k$ come before $n$ in $X$. But the $k + 1$ numbers $x_{i + 1}, \dots, x_{i + k + 1}$ are different, and all come before $n$, a contradiction.
- We have $x_i < x_{i + 1}$. If $x_{i + 1} < x_i$, then $x_{i + 1} <_X x_i$ says that $x_{i + 1}$ is not true at $x_i$, but it is true.
- So $f(x_i) < f(x_{i + 1})$, since $x_i$ is true, and therefore $f(x_i) \ge i$.

Now let $v$ be a number. For $k > x_v$ we have $f(k) > f(x_v) \ge v$. So $v$ is a value of $f$ if and only if $f(k) = v$ for some $k \le x_v$. This is a bounded condition with the parameters $f$ and $(x_i)$, and so the range of $f$ exists.

*Step 3: a falling sequence in $\omega^{X'}$.* Let $n_1 < n_2 < \dots < n_k = s$ be the numbers that are true at $s$. Then
$$ n_k <_X \dots <_X n_2 <_X n_1 , \qquad f(n_1) < f(n_2) < \dots < f(n_k) . $$
So at each stage we have a finite falling sequence in $X$. How does it change when $s + 1$ comes? A number that is not true at $s$ stays out. Of the others those with $f(n_j) < f(s + 1)$ remain. This is a first part $n_1, \dots, n_i$, where $0 \le i \le k$. Then $s + 1$ joins as the last one. So the list becomes longer, or it loses some numbers at the end and gets a new last number. We turn the list into a sum that gets smaller in both cases.

The order $X'$ has two copies $(n, 0) < (n, 1)$ of each number $n$. Copies of different numbers are ordered as the numbers in $X$. And $X'$ has a new member $T$ above all others. Let
$$ a_s = \omega^T \cdot (f(n_1) + 1) + \sum_{j < k} \omega^{(n_j, 0)} \cdot \bigl( f(n_{j + 1}) - f(n_j) \bigr) + \omega^{(s, 1)} . $$ {#eq:pdic-falling-sum}
The exponents fall, and each coefficient is a positive number, so this is a member of $\omega^{X'}$. We compare $a_{s + 1}$ with $a_s$. Write $v = f(s + 1)$. The two sums have the same terms before the place that we name.

- *All numbers remain, $i = k$.* The sum $a_s$ ends with $\omega^{(s, 1)}$. In $a_{s + 1}$ there stands $\omega^{(s, 0)} \cdot (v - f(s)) + \omega^{(s + 1, 1)}$ at this place. The exponent $(s, 0)$ is smaller than $(s, 1)$, so $a_{s + 1} < a_s$.
- *Some remain and some go, $0 < i < k$.* Both sums have the exponent $(n_i, 0)$, in $a_s$ with the coefficient $f(n_{i + 1}) - f(n_i)$ and in $a_{s + 1}$ with $v - f(n_i)$. Since $n_i$ remains and $n_{i + 1}$ goes, $f(n_i) < v < f(n_{i + 1})$. So the coefficient falls, and $a_{s + 1} < a_s$.
- *All go, $i = 0$.* Then $v < f(n_1)$, and the coefficient of $\omega^T$ falls from $f(n_1) + 1$ to $v + 1$.

*Step 4: the end.* The sequence $(a_s)$ is computed from $f$, so it exists, and $\omega^{X'}$ is not a well-order. By 2, $X'$ is not a well-order. By @lem:pdic-well-order-forms there is a falling sequence in $X'$. Leave out $T$, which can only be the first member. Each number has two copies. So if we take every second member of the rest and forget the copy, we get a falling sequence in $X$. By step 2 the function $f$ has a range.
:::

::: example ex:pdic-falling-sums (The sums for the function of Chapter 10)
For the function of @ex:pdic-true-numbers the first sums are

| $s$ | true at $s$ | $a_s$ |
| --- | --- | --- |
| 0 | 0 | $\omega^T \cdot 3 + \omega^{(0, 1)}$ |
| 1 | 1 | $\omega^T + \omega^{(1, 1)}$ |
| 2 | 1, 2 | $\omega^T + \omega^{(1, 0)} \cdot 5 + \omega^{(2, 1)}$ |
| 3 | 1, 3 | $\omega^T + \omega^{(1, 0)} \cdot 3 + \omega^{(3, 1)}$ |
| 4 | 1, 3, 4 | $\omega^T + \omega^{(1, 0)} \cdot 3 + \omega^{(3, 0)} \cdot 5 + \omega^{(4, 1)}$ |

All three cases occur. From 0 to 1 all numbers go. From 2 to 3 the number 2 goes, and the coefficient falls from 5 to 3. From 3 to 4 the list becomes longer. The sequence $x_i$ of step 2 may be $1, 3, 4, 5, \dots$ Is 1 a value of $f$? Look at $f(k)$ for $k \le x_1 = 3$: no. Is 2 a value? Look at $k \le x_2 = 4$: yes, $f(0) = 2$.
:::

## Larger functions cost more

The principle in this section has a general form. For a function $F$ that makes a larger order from an order, the statement "if $X$ is a well-order, then $F(X)$ is a well-order" is the **well-ordering principle for the ordinal function** $F$. We know that $\omega^X$ costs exactly the jump of a set. What do the next functions of Veblen cost?

Let $\varepsilon_X$ be the order of the expressions that sums and powers of $\omega$ make from new signs $\varepsilon_x$, one for each $x$ in $X$. Let $\varphi_X(0)$ be the order of the expressions of @sec:pdic-codes with indices from $X$ in place of codes. (The comparison is the natural one. Marcone and Montalbán give the details.)

::: theorem thm:pdic-well-ordering-principles (The principles for ε and φ) {lean="none: stated without proof"}
Over $\mathsf{RCA}_0$:

1. "if $X$ is a well-order, then $\varepsilon_X$ is a well-order" is equivalent to "for each set $Y$ there is the set of all pairs $(n, i)$ such that $n$ is in the $i$-th jump of $Y$";
2. "if $X$ is a well-order, then $\varphi_X(0)$ is a well-order" is equivalent to $\mathsf{ATR}_0$.
:::

We do not prove this here. The proofs are in the paper of A. Marcone and A. Montalbán [@marcone2011], Theorem 1.7 and Theorem 1.2. The second result is due to H. Friedman. So a power of $\omega$ costs one jump, the function $\varepsilon$ costs $\omega$ jumps, as in @ex:soar-all-jumps, and the functions with an index from $X$ cost jumps that are repeated along well-orders. In @exr:pdic-epsilon-descent you see where the $\omega$ jumps come from.

::: check chk:pdic-girard-hirst

1. Let $f$ have the values $4, 1, 6, 3, 9$ at $0, \dots, 4$, and let $f(j) = 2j$ for $j \ge 5$. Put the numbers $0, \dots, 4$ in the order $X$.
2. For the same $f$ write down $a_3$ and $a_4$.
3. Step 2 of the proof shows that a member of a falling sequence is true. Why is this not enough to say that $\mathsf{RCA}_0$ proves that a falling sequence exists?
:::
