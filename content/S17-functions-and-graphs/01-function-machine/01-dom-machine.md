---
title: "A function is a machine"
---

A machine takes a number, doubles it and adds 3. Put in 5, and 13 comes out. Put in $-2$, and $-1$ comes out. The machine never hesitates: for each number that goes in, exactly one number comes out. In this section we make this idea exact.

## Inputs and outputs

A rule of this kind appears in many places. A shop sells pens at 2 each, so each count of pens has one price. A thermometer at a window gives one temperature at each hour. A list of a class gives one birth month for each student. In each case there is a set of inputs, and each input gets exactly one output. Rules of this kind are **functions**.

::: definition def:dom-function (Function)
Let $A$ and $B$ be sets. A function $f$ from $A$ to $B$ is a rule that gives to each element $x$ of $A$ exactly one element of $B$. This element is the output of $f$ at $x$, and we write it $f(x)$. We write $f \colon A \to B$ for "$f$ is a function from $A$ to $B$".
:::

The set $A$ is the **domain** of $f$: the set of the allowed inputs. The set $B$ is the **codomain** of $f$: the set where the outputs must lie. The outputs need not fill $B$. The set of the outputs that do occur has its own name.

::: definition def:dom-range (Range)
Let $f \colon A \to B$ be a function. The **range** of $f$ is the set of all outputs $f(x)$ for $x$ in $A$. So a number $y$ is in the range when $y = f(x)$ for at least one $x$ in the domain.
:::

Every output lies in the codomain, so the range is a part of the codomain. It can be the whole codomain, or a smaller set.

::: example ex:dom-temperature
A student reads a thermometer at five hours of one day.

| hour | 6 | 9 | 12 | 15 | 18 |
|---|---|---|---|---|---|
| temperature (°C) | 14 | 19 | 25 | 24 | 18 |

The table is a function $T$. Its domain is the set $\{6, 9, 12, 15, 18\}$, and $T(12) = 25$. For the codomain we can take all real numbers, because a temperature is a real number. The range is the set $\{14, 18, 19, 24, 25\}$ of the five temperatures in the table. @fig:dom-temperature shows the function as five points.
:::

::: figure fig:dom-temperature {fig=s17-dom-temperature width=0.8}
The function $T$ of @ex:dom-temperature as five points (hour, temperature). The marks on the vertical axis show the range: the five temperatures that occur.
:::

The rule of a function can be a formula, a table, a graph or a sentence. What matters is the condition of the definition: one output for each input. The machine at the start of the section is the function $f$ with the domain and the codomain of all real numbers and the rule $f(x) = 2x + 3$. So $f(5) = 13$ and $f(-2) = -1$.

## Many inputs to one output

A function may give the same output to two different inputs. The definition does not forbid this. It forbids two outputs for one input, and an input without an output.

::: example ex:dom-arrows
Let $A = \{1, 2, 3, 4\}$ and $B = \{0, 1, 2, 3\}$. For $x$ in $A$, let $f(x)$ be the remainder when $x^2$ is divided by 4. The squares are 1, 4, 9 and 16, so
$$ f(1) = 1, \quad f(2) = 0, \quad f(3) = 1, \quad f(4) = 0. $$
Each input has exactly one output, so $f$ is a function. Two inputs give 1, and two give 0. The range is $\{0, 1\}$, a smaller set than the codomain $B$. Panel (a) of @fig:dom-arrows draws $f$ with arrows.
:::

::: figure fig:dom-arrows {fig=s17-dom-arrows width=1}
Arrow diagrams from $A = \{1, 2, 3, 4\}$ to $B = \{0, 1, 2, 3\}$. (a) The function of @ex:dom-arrows: one arrow leaves each element of $A$, and the arrows meet at 0 and at 1. (b) Two arrows leave the element 3: this is not a function. (c) No arrow leaves the element 4: this is not a function from $A$ to $B$.
:::

In an arrow diagram the test is easy to see. The rule is a function from $A$ to $B$ exactly when one arrow, and only one, leaves each element of $A$. Any number of arrows may arrive at an element of $B$, also none.

::: example ex:dom-not-function
(a) To each number $x \ge 0$, give "a number whose square is $x$". This is not a function. The input 4 has two such numbers, $2$ and $-2$, and the rule does not say which one to take. If we always take the one that is not negative, we get the function $x \mapsto \sqrt{x}$, with $\sqrt{4} = 2$.

(b) To each month of the year, give "a student of the class who was born in that month". This is not a function either. A month can have no such student, and a month can have three.

(c) To each student of the class, give the month of birth. This is a function from the set of the students to the set of the twelve months. Many students can share one month.
:::

The arrow $x \mapsto \sqrt{x}$ in (a) is a short way to name a function by its rule: "$x$ goes to $\sqrt{x}$". So $f \colon \mathbb{R} \to \mathbb{R}$, $x \mapsto 2x + 3$ is the machine of the start. Here $\mathbb{R}$ is the set of all real numbers.

::: pitfall pit:dom-one-output (One output, not one input)
Some students think that a function must give different outputs to different inputs. It need not. The rule $x \mapsto x^2$ gives the output 9 to both 3 and $-3$, and it is a function. The condition is on the inputs: each input has exactly one output. Chapter 6 studies the functions that also give different outputs to different inputs.
:::

## The range can be smaller than the codomain

The codomain is a choice that we make when we name the function. The range is a fact about the function. We must find it.

::: example ex:dom-range-squares
Let $g$ be the function from the integers to the integers with $g(n) = n^2$. The codomain is the set of all integers. The range is the set $\{0, 1, 4, 9, 16, \dots\}$ of the perfect squares. The number 2 is in the codomain but not in the range, because no integer has the square 2.
:::

For the machine $f(x) = 2x + 3$, the range is the whole codomain.

::: proposition prop:dom-linear-range (The range of a linear rule)
Let $m \ne 0$ and $c$ be numbers, and let $f \colon \mathbb{R} \to \mathbb{R}$ be the function $f(x) = mx + c$. Then the range of $f$ is the set $\mathbb{R}$ of all real numbers.
:::

::: proof
The range is a part of the codomain $\mathbb{R}$. So we must show that each real number $y$ is in the range. Let $y$ be a real number. We look for an input $x$ with $mx + c = y$. Since $m \ne 0$, the number $x = \frac{y - c}{m}$ exists, and
$$ f(x) = m \cdot \frac{y - c}{m} + c = (y - c) + c = y. $$
So $y$ is an output of $f$, and $y$ is in the range.
:::

The proof shows a method that we use all through this chapter. To decide whether $y$ is in the range, solve the equation $f(x) = y$ for $x$. If a solution lies in the domain, then $y$ is in the range. Section 5 uses the method for harder rules.

::: pitfall pit:dom-range-codomain (Range and codomain)
Do not take the codomain for the range. For $g(n) = n^2$ on the integers, both $2$ and $-1$ are in the codomain, and neither is an output. The range is the set of the outputs that occur.
:::

## When are two functions equal?

Two machines can be built in different ways and still do the same work.

::: definition def:dom-equal (Equal functions)
Two functions $f$ and $g$ are equal when they have the same domain and the same codomain, and $f(x) = g(x)$ for every $x$ in the domain.
:::

::: example ex:dom-equal
(a) Let $f(x) = (x + 1)^2 - x^2$ and $g(x) = 2x + 1$, both from $\mathbb{R}$ to $\mathbb{R}$. The rules look different. But $(x + 1)^2 - x^2 = x^2 + 2x + 1 - x^2 = 2x + 1$ for every $x$. So $f = g$.

(b) Let $f(x) = x$ for all real $x$, and let $h(x) = x$ for the real numbers $x \ge 0$. The rules are the same, but the domains are not. So $f$ and $h$ are different functions. For example, $f(-1) = -1$, and $h(-1)$ does not exist.
:::

So a function is more than its formula. It is the formula together with its domain. This matters in Section 4, where some formulas allow only some inputs, and in Chapter 6, where we shrink a domain on purpose.

::: check chk:dom-machine
1. A machine takes a number, subtracts 4 and multiplies the result by 3. Write its rule as a formula. Find the outputs for 0 and for $-1$, and the input that gives 0.
2. Which arrow diagrams from $A = \{1, 2, 3\}$ to $B = \{1, 2\}$ show functions? (a) $1 \to 1$, $2 \to 1$, $3 \to 1$ (b) $1 \to 1$, $1 \to 2$, $2 \to 2$, $3 \to 1$ (c) $1 \to 2$, $3 \to 1$.
3. For $f \colon \mathbb{R} \to \mathbb{R}$, $f(x) = 5 - 2x$, find the input with the output 11. Why is every real number in the range?
4. Are $f(x) = (x - 1)(x + 1) + 1$ and $g(x) = x^2$, both from $\mathbb{R}$ to $\mathbb{R}$, equal functions?
:::
