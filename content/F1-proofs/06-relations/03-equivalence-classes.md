---
title: Equivalence relations and equivalence classes
---

A shop sorts its socks by colour. Two socks are "the same" for the buyer when they have the same colour, even if they are different objects. The relation "has the same colour as" has three properties: each sock has its own colour, the relation goes both ways, and if sock $a$ matches $b$ and $b$ matches $c$, then $a$ matches $c$. These three properties define an equivalence relation.

## Equivalence relations

::: definition def:equivalence-relation (Equivalence relation)
An **equivalence relation** on a set $A$ is a relation on $A$ that is reflexive, symmetric and transitive.
:::

::: lean def:equivalence-relation
:::

We often write $a \sim b$ for an equivalence relation, and we read it as "$a$ is equivalent to $b$". The relation says which elements are "the same for our purpose", and it forgets the other differences.

::: example ex:rel-equivalence-examples (Equivalence relations)
1. Equality on any set. It is the finest equivalence relation: no two different elements are equivalent.
2. On a set of people, "was born in the same month as". Each person has one month of birth, and two people are equivalent when the months agree.
3. On $\mathbb{R}$, "$\lvert x \rvert = \lvert y \rvert$". Here $x \sim y$ means $y = x$ or $y = -x$.
4. On the set of the lines in the plane, "is parallel to or equal to".
5. On the set of the fractions $\frac{a}{b}$ with integers $a$ and $b \neq 0$, "$\frac{a}{b} \sim \frac{c}{d}$ when $ad = bc$". The fractions $\frac12$ and $\frac24$ are equivalent. @exr:rel-rationals-quotient proves that this is an equivalence relation.
:::

Examples 2 and 3 have the same form: each element gets a "label", the month or the absolute value, and two elements are equivalent when their labels agree. Each such relation is an equivalence relation, because equality of labels is reflexive, symmetric and transitive. @exr:rel-kernel-equivalence turns this into a statement about functions.

## Congruence modulo n

The clock of @fig:clock-mod-12 gives the most important example.

::: example ex:rel-congruence (Congruence modulo n)
Fix a positive integer $n$. For integers $a$ and $b$ we write
$$ a \equiv b \pmod{n} $$
and say that $a$ is congruent to $b$ modulo $n$ when $n$ divides $a - b$. For example $14 \equiv 2 \pmod{12}$, since $14 - 2 = 12$, and $-10 \equiv 2 \pmod{12}$, since $-10 - 2 = -12$. Congruence modulo $n$ is an equivalence relation on $\mathbb{Z}$.

- Reflexive: $a - a = 0 = n \cdot 0$.
- Symmetric: if $a - b = nk$, then $b - a = n(-k)$.
- Transitive: if $a - b = nk$ and $b - c = nl$, then $a - c = (a - b) + (b - c) = n(k + l)$.
:::

Chapter 9 studies congruences in detail. Here we need only the definition and one fact from school: each integer $a$ has a remainder $r \in \{0, 1, \dots, n - 1\}$ on division by $n$, with $a = qn + r$ for an integer $q$. Then $a \equiv r \pmod{n}$, since $a - r = qn$.

## Equivalence classes

::: definition def:equivalence-class (Equivalence class)
Let $\sim$ be an equivalence relation on a set $A$, and let $a \in A$. The **equivalence class** of $a$ is the set
$$ [a] = \{x \in A : x \sim a\} $$
of all the elements equivalent to $a$. Each element of $[a]$ is a representative of the class.
:::

::: lean def:equivalence-class
:::

::: example ex:rel-classes-mod-3 (The classes modulo 3)
For congruence modulo 3 on $\mathbb{Z}$ there are three classes:
$$ \begin{aligned} [0] &= \{\dots, -6, -3, 0, 3, 6, \dots\}, \\ [1] &= \{\dots, -5, -2, 1, 4, 7, \dots\}, \\ [2] &= \{\dots, -4, -1, 2, 5, 8, \dots\}. \end{aligned} $$
Each integer lies in exactly one of them, according to its remainder on division by 3. A class has many names: $[1] = [4] = [-2]$, since 1, 4 and $-2$ are representatives of the same class.
:::

For the people of example 2 there are at most twelve classes, one for each month, and a class is empty only if nobody was born in that month. But an equivalence class is never empty, because $a \in [a]$. @fig:equivalence-classes shows the classes of a relation on a finite set.

::: figure fig:equivalence-classes {fig=f1-equivalence-classes width=0.55}
The set $\{1, \dots, 12\}$ with the relation "$a - b$ is a multiple of 4". The four classes are the four slices. The class of 5 is shaded: it is $\{1, 5, 9\}$, and 1 and 9 are other representatives of it.
:::

The picture suggests that two classes are either equal or disjoint. This is the main fact about classes.

::: proposition prop:class-equal-or-disjoint (Classes are equal or disjoint)
Let $\sim$ be an equivalence relation on $A$ and let $a, b \in A$.

1. $a \in [a]$.
2. $[a] = [b]$ if and only if $a \sim b$.
3. If $[a] \cap [b] \neq \varnothing$, then $[a] = [b]$.
:::

::: proof
1. The relation is reflexive, so $a \sim a$, and $a \in [a]$.

2. Suppose $[a] = [b]$. By part 1, $a \in [a] = [b]$, so $a \sim b$.

Conversely, suppose $a \sim b$. We prove $[a] \subseteq [b]$. Let $x \in [a]$. Then $x \sim a$ and $a \sim b$, so $x \sim b$ by transitivity, and $x \in [b]$. By symmetry $b \sim a$, so the same argument with $a$ and $b$ exchanged gives $[b] \subseteq [a]$. Hence $[a] = [b]$.

3. Let $x \in [a] \cap [b]$. Then $x \sim a$ and $x \sim b$. By symmetry $a \sim x$, and by transitivity $a \sim b$. Part 2 gives $[a] = [b]$.
:::

::: lean prop:class-equal-or-disjoint
:::

The proof uses each of the three properties once: reflexivity in part 1, transitivity and symmetry in part 2. Part 2 is the rule that you use most: to show that two classes are equal, show that two representatives are equivalent.

::: check chk:rel-equivalence
1. List the classes of the relation "$\lvert x \rvert = \lvert y \rvert$" on $\{-2, -1, 0, 1, 2\}$.
2. Which of the integers $17$, $-3$, $29$ and $100$ lie in the class $[5]$ modulo 12?
3. On $\mathbb{Z}$, let $a \sim b$ mean that $a - b$ is even. How many classes are there, and what are they?
:::
