---
title: The integers
---

In the natural numbers you can add and multiply, but you cannot always subtract: $3 - 5$ is not a natural number. A thermometer that shows $-4$ degrees and a bank account that is 30 euros in debt need numbers below 0. So we add the negatives $-1, -2, -3, \dots$ to $\mathbb{N}$, and we get the integers. You have computed with them since school. In this section we write down the rules that you used, and we take them as the starting point of the proofs in this chapter and the next.

## The rules of arithmetic

::: definition def:integers (The integers)
The **integers** are the numbers $\dots, -3, -2, -1, 0, 1, 2, 3, \dots$, and $\mathbb{Z}$ is the set of them. For all $a, b, c \in \mathbb{Z}$, the sum $a + b$ and the product $ab$ are integers, and these rules hold.

1. Order does not matter: $a + b = b + a$ and $ab = ba$.
2. Brackets do not matter: $(a + b) + c = a + (b + c)$ and $(ab)c = a(bc)$.
3. Multiplication distributes over addition: $a(b + c) = ab + ac$.
4. Zero and one: $a + 0 = a$ and $a \cdot 1 = a$, and $0 \neq 1$.
5. Negatives: there is an integer $-a$ with $a + (-a) = 0$.
:::

::: lean def:integers
:::

The letter $\mathbb{Z}$ comes from the German word "Zahlen", numbers. We write $a - b$ for $a + (-b)$. The natural numbers $0, 1, 2, \dots$ are the integers that are not negative, so $\mathbb{N} \subseteq \mathbb{Z}$.

These five rules are not special to the integers. The rational numbers and the real numbers obey them too. So the rules cannot prove a fact that is true for the integers but false for the rationals, such as "there is no number between 0 and 1". For that we need the rules of order, below. First we see that the five rules already prove facts that you used without proof.

::: proposition prop:int-arith-rules (First consequences)
For all integers $a$ and $b$:

1. $a \cdot 0 = 0$;
2. the negative is unique: if $a + x = 0$, then $x = -a$;
3. $(-1) a = -a$ and $-(-a) = a$;
4. $(-a)(-b) = ab$.
:::

::: proof
1. By rule 4 and rule 3, $a \cdot 0 = a (0 + 0) = a \cdot 0 + a \cdot 0$. Add $-(a \cdot 0)$ to both sides. The left side becomes 0, and the right side becomes $a \cdot 0$, by rules 2, 5 and 4. So $0 = a \cdot 0$.
2. Suppose $a + x = 0$. Add $-a$ to both sides: $(-a) + (a + x) = (-a) + 0$. By rules 2, 1 and 5 the left side is $((-a) + a) + x = 0 + x = x$, and the right side is $-a$. So $x = -a$.
3. We have $a + (-1)a = 1 \cdot a + (-1) a = (1 + (-1)) a = 0 \cdot a = 0$, by rule 3 and part 1. By part 2, $(-1)a = -a$. Also $(-a) + a = 0$, so by part 2 with $-a$ in place of $a$, the integer $a$ is the negative of $-a$, that is, $-(-a) = a$.
4. By part 3 and rules 1 and 2, $(-a)(-b) = (-1)a(-1)b = (-1)(-1)ab$. By part 3, $(-1)(-1) = -(-1) = 1$. So $(-a)(-b) = ab$.
:::

::: lean prop:int-arith-rules
:::

Part 4 is the rule "minus times minus is plus" that puzzles many pupils. Here it is not a convention. It follows from the distributive law: if $(-1)(-1)$ were not 1, then $a(b + c) = ab + ac$ would fail for some integers.

## The rules of order

Now we add what makes the integers different from the rationals. We say that an integer $a$ is positive when $a \geq 1$ in the order you know, and the set of the positive integers is $\{1, 2, 3, \dots\}$.

::: definition def:int-order (The order of the integers)
The positive integers are the natural numbers $1, 2, 3, \dots$. They obey these rules.

6. The sum and the product of two positive integers are positive.
7. For each integer $a$, exactly one of these holds: $a$ is positive, $a = 0$, or $-a$ is positive.
8. Each nonempty set of natural numbers has a least element (@thm:well-ordering).

We write $a < b$ when $b - a$ is positive, and $a \leq b$ when $a < b$ or $a = b$.
:::

::: lean def:int-order
:::

Rule 8 is the well-ordering principle of Chapter 7. The rationals obey rules 6 and 7, with the positive rationals in place of the positive integers, but not rule 8: the set of the positive rationals has no least element (@fig:least-element). Rules 1 to 8 together describe the integers, and we use no other facts about them. Chapter 11 builds the integers from the natural numbers and proves the rules. All the rules of inequalities that you know follow from 6 and 7. Here are the ones we need, with two of the proofs.

::: proposition prop:int-order-rules (Rules of inequalities)
For all integers $a$, $b$ and $c$:

1. if $a < b$ and $b < c$, then $a < c$;
2. if $a < b$, then $a + c < b + c$;
3. if $a < b$ and $c > 0$, then $ac < bc$;
4. if $a < b$ and $c < 0$, then $ac > bc$;
5. if $a \neq 0$, then $a^2 > 0$; in particular $1 = 1^2 > 0$.
:::

::: proof
We prove parts 3 and 5. The others have proofs of the same kind, and @exr:int-order-proofs asks for them.

*Part 3.* The numbers $b - a$ and $c$ are positive, so by rule 6 their product $(b - a) c = bc - ac$ is positive. That is, $ac < bc$.

*Part 5.* By rule 7, either $a$ is positive or $-a$ is positive. In the first case $a^2 = a \cdot a$ is positive by rule 6. In the second case $a^2 = (-a)(-a)$ by @prop:int-arith-rules, and this is positive by rule 6.
:::

::: lean prop:int-order-rules
:::

Part 4 is the rule that you must turn the inequality round when you multiply by a negative number: $2 < 3$, but $(-1) \cdot 2 > (-1) \cdot 3$, that is, $-2 > -3$.

## Absolute value

The absolute value of an integer $a$ is $\lvert a \rvert = a$ if $a \geq 0$ and $\lvert a \rvert = -a$ if $a < 0$. So $\lvert 7 \rvert = 7$, $\lvert -7 \rvert = 7$ and $\lvert 0 \rvert = 0$. The absolute value is never negative, and $\lvert ab \rvert = \lvert a \rvert \lvert b \rvert$: check the four cases of the signs of $a$ and $b$. For $a \neq 0$, we have $\lvert a \rvert \geq 1$, because $\lvert a \rvert$ is a positive integer.

The absolute value is the distance from $a$ to 0 on the number line, and $\lvert a - b \rvert$ is the distance from $a$ to $b$.

::: proposition prop:int-no-zero-divisors (No zero divisors)
Let $a$ and $b$ be integers.

1. If $ab = 0$, then $a = 0$ or $b = 0$.
2. If $ab = ac$ and $a \neq 0$, then $b = c$.
:::

::: proof
1. We prove the contrapositive. Suppose $a \neq 0$ and $b \neq 0$. Then $\lvert a \rvert$ and $\lvert b \rvert$ are positive, so $\lvert ab \rvert = \lvert a \rvert \lvert b \rvert$ is positive by rule 6. Since $\lvert 0 \rvert = 0$ is not positive, $ab \neq 0$.
2. From $ab = ac$ we get $a(b - c) = ab - ac = 0$. Since $a \neq 0$, part 1 gives $b - c = 0$, that is, $b = c$.
:::

::: lean prop:int-no-zero-divisors
:::

Part 2 is the rule of cancellation. It is what lets you solve $3x = 12$ by "dividing by 3", although the integers have no division in general. Without the hypothesis $a \neq 0$ it fails: $0 \cdot 2 = 0 \cdot 5$, but $2 \neq 5$.

::: example ex:int-between (No integer between 0 and 1)
We prove that there is no integer $n$ with $0 < n < 1$. Such an $n$ would be positive, hence a natural number with $n \geq 1$, which contradicts $n < 1$. The proof uses the meaning of "positive" in @def:int-order: the positive integers are the natural numbers from 1 on. It follows that for each integer $a$ there is no integer strictly between $a$ and $a + 1$: if $a < n < a + 1$, then $0 < n - a < 1$.

The same statement is false for the rationals. The number $\frac12$ lies between 0 and 1. So no proof that uses only rules 1 to 7 can prove it, because rules 1 to 7 also hold for the rationals.
:::

::: pitfall pit:int-negative-factor
A common slip is to multiply an inequality by a number whose sign you do not know. From $a < b$ you cannot conclude $ac < bc$ unless you know that $c > 0$. For example, $1 < 2$ but $1 \cdot (-3) > 2 \cdot (-3)$. In a proof, before you multiply both sides of an inequality by $c$, write down why $c$ is positive, or split into the cases $c > 0$, $c = 0$ and $c < 0$.
:::

::: check chk:div-integers
1. Which of rules 1 to 8 fails for the natural numbers? Which fails for the rational numbers?
2. Use the rules to prove that $(a + b)^2 = a^2 + 2ab + b^2$ for all integers $a$ and $b$. Name each rule that you use.
3. Prove that if $a \leq b$ and $c \leq d$, then $a + c \leq b + d$.
:::
