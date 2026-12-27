---
title: Polynomial time without machines
---

A theory speaks of numbers and functions, and not of tapes and states. This section describes the fast functions without a machine: by a few basic functions, composition, and one form of recursion.

## Functions with polynomial time

Machines work on words, and our functions work on numbers. We write a number in binary without zeros in front, and 0 as the empty word. So $x$ is a word with $|x|$ symbols. Between several numbers we put commas.

::: definition def:barm-fp (Functions in polynomial time) {lean="none: planned as a tie to the machines of Mathlib with polynomial time, not yet done"}
A function $f \colon \mathbb{N}^k \to \mathbb{N}$ is *computable in polynomial time* if a machine $M$ with one or more tapes computes $f$ and has a polynomial $p$ as a time bound. That is, $M$ halts on $x_1, \dots, x_k$ after at most $p(|x_1| + \dots + |x_k|)$ steps. $\mathsf{FP}$ is the set of these functions.
:::

Several tapes are only a convenience. By @thm:turm-multitape a machine with one tape computes the same function in $O((n + t)^2)$ steps, where $n$ is the length of the input and $t$ the number of steps of the first machine.

Addition is in $\mathsf{FP}$: write the numbers on two tapes and add digit by digit from the right. So is multiplication. The function $2^x$ is not in $\mathsf{FP}$, since the machine would have to write $x + 1$ digits.

## Recursion on the digits

Primitive recursion computes $f(z)$ from $f(z - 1)$. For a number with 100 digits this is a chain of about $2^{100}$ steps. But we can also go from $z$ to $\lfloor z / 2 \rfloor$. In this section we write $z'$ for this number. It is $z$ without its last digit, so after $|z|$ steps we are at 0. @fig:barm-cobham shows such a chain.

::: figure fig:barm-cobham {fig=f13-barm-cobham width=0.95}
Recursion on the digits of $z = 99$. On the way down each step removes the last digit, and seven steps lead to 0. On the way up the value of $f$ is computed from the value for the half.
:::

Is every such recursion fast? It has few steps, but a step can make the value much longer.

::: example ex:barm-unbounded (A short recursion with a long value)
Let $f(0) = 1$ and $f(z) = 2 \cdot f(z')^2$ for $z > 0$. The values along the chain are $1, 2, 8, 128, 32768, \dots$, the powers of two with the exponents $0, 1, 3, 7, 15, \dots$. If $|z| = n$, then $f(z) = 2^{2^n - 1}$, a number with $2^n$ digits. For $z = 99999$ only 17 steps lead to a number with 131072 digits. Each square doubles the length.
:::

So we need a second condition: the value must stay below a known bound.

::: definition def:barm-bounded-recursion (Bounded recursion on notation) {lean="none: Mathlib has recursion on binary digits, but not this form with a bound"}
Let $g(\vec{x})$, $h(\vec{x}, z, v)$ and $k(\vec{x}, z)$ be functions. The function $f$ comes from them by **bounded recursion on notation** if
$$ f(\vec{x}, 0) = g(\vec{x}) , \qquad f(\vec{x}, z) = \min \bigl( h(\vec{x}, z, f(\vec{x}, z')), \; k(\vec{x}, z) \bigr) \quad \text{for } z > 0 , \quad z' = \lfloor z / 2 \rfloor . $$
The set $\mathcal{C}$ is the smallest set of functions that contains the basic functions and is closed under composition and bounded recursion on notation. The basic functions are the projections, $0$, $S(x)$, $2x$, $\lfloor x / 2 \rfloor$, $x \bmod 2$, $x \mathbin{\#} y$, and the choice $c(x, y, z)$, which is $y$ if $x = 0$, and $z$ otherwise.
:::

"Notation" is an old word for the digits of a number. In the form of A. Cobham the bound is a condition: the recursion is allowed only if its values are at most $k(\vec{x}, z)$. Then one has to know a fact before one may write down the function. With our cut-off all $g$, $h$, $k$ give a function. The form of Cobham is the case in which the cut-off never acts.

::: example ex:barm-base-three (With and without the cut-off)
Read the binary digits of $z$ as digits in base 3. This is the recursion $f(0) = 0$ and $f(z) = 3 \cdot f(z') + (z \bmod 2)$. For $z = 6$, in binary 110, we get $9 + 3 + 0 = 12$. With the bound $z \mathbin{\#} z$ the cut-off never acts, since $3^n \le 2^{n \cdot n}$ for $n \ge 2$, and for $z = 1$ the value is 1.

Now take the bound $2z$ instead. @fig:barm-bounded shows what happens. For $z = 4$ the step gives 9, and the bound changes it to 8. Then $f(8)$ and $f(9)$ are computed from 8 and not from 9. The result is still a function, but not the one that we wanted. So one has to prove that a bound is large enough.
:::

::: figure fig:barm-bounded {fig=f13-barm-bounded width=0.95}
The values of the recursion of @ex:barm-base-three with the bound $2z$, for $z$ from 1 to 15. Each number $z$ stands below its half. Where the bound acts, the value of the step is crossed out.
:::

## Two programs

::: example ex:barm-addition (Shift and addition)
*Shift.* Let $\mathrm{sh}(x, 0) = x$ and $\mathrm{sh}(x, z) = \lfloor \mathrm{sh}(x, z') / 2 \rfloor$, with the bound $x$. This is $x$ without its last $|z|$ digits, that is $\lfloor x / 2^{|z|} \rfloor$.

*Addition.* At school we add from the right and keep a carry. Here we go from the left. Let $X$ and $Y$ be what we have read of $x$ and $y$ so far. When we read one more digit of both, $X + Y$ becomes $2 (X + Y)$ plus the two new digits. For $5 + 3$, in binary $101 + 011$, the sums are 0, then $0 + 1 + 0 = 1$, then $2 + 0 + 1 = 3$, and $6 + 1 + 1 = 8$.

To write this as a recursion, let $w = (2x + 1) \mathbin{\#} (2y + 1)$. It has more digits than $x$ and than $y$, so we write $x$ and $y$ with $|w|$ digits, with zeros in front. Let $z$ be the number that the first $j$ digits of $w$ form. Then $u = \mathrm{sh}(w, z)$ has $|w| - j$ digits, and $X = \mathrm{sh}(x, u)$ is what we have read of $x$ after $j$ steps. Its last digit is the new one. So the recursion is
$$ a(0) = 0, \qquad a(z) = 2 \cdot a(z') + \bigl( \mathrm{sh}(x, u) \bmod 2 \bigr) + \bigl( \mathrm{sh}(y, u) \bmod 2 \bigr) , \qquad u = \mathrm{sh}(w, z) . $$
The numbers $x$, $y$ and $w$ are further arguments of $a$. To add a digit $i$ to $v$ take $c(i, v, S(v))$. The bound is $w$, since $x + y < 2^{(|x| + 1) \cdot (|y| + 1)} = w$. Then $x + y = a(w)$.
:::

Multiplication is @exr:barm-multiplication. @sec:barm-computing runs such definitions with a counter.

## The theorem of Cobham

::: theorem thm:barm-cobham (Cobham) {lean="none: the proof goes through the machines of F5"}
The functions in $\mathcal{C}$ are the functions that are computable in polynomial time: $\mathcal{C} = \mathsf{FP}$.
:::

The proof has two halves. A machine can carry out each definition, if we watch the lengths. And $\mathcal{C}$ can imitate each machine: a configuration becomes a number, and a recursion repeats the step.

::: proof
*From definitions to machines.* We use induction on the definition of $f$ in $\mathcal{C}$. Each basic function is in $\mathsf{FP}$. For $x \mathbin{\#} y$ the machine writes a 1 and then, for each digit of $x$, as many zeros as $y$ has digits.

Let $f(\vec{x}) = h(g_1(\vec{x}), \dots, g_m(\vec{x}))$. The machine computes the values $g_i(\vec{x})$ on separate tapes and then runs the machine of $h$ on them. A machine writes at most one symbol in each step, so the lengths of these values are at most a polynomial in the length of $\vec{x}$. A polynomial of a polynomial is a polynomial, so $f$ is in $\mathsf{FP}$.

Let $f$ come from $g$, $h$, $k$ by bounded recursion on notation. The machine computes $v = g(\vec{x})$. For $j = 1, \dots, |z|$ let $z_j$ be the number that the first $j$ digits of $z$ form. In round $j$ the machine computes $h(\vec{x}, z_j, v)$ and $k(\vec{x}, z_j)$, and the smaller one is the new $v$. After $|z|$ rounds $v$ is $f(\vec{x}, z)$. How long is one round? The number $v$ is always at most a value of $g$ or of $k$ on arguments that are not longer than $\vec{x}, z$. So there is one polynomial in the length of $\vec{x}, z$ that bounds $|v|$ in all rounds. So the time of each round is bounded by a polynomial too, and $f$ is in $\mathsf{FP}$.

*From machines to definitions.* Let a machine with one tape compute $f$ in polynomial time. Choose $d = 2^e$ such that it has at most $d$ states and at most $d$ tape symbols. The symbols are numbers below $d$, with the blank as 0. As in Section 2.5 of F5 the tape is a pair of numbers. The digits of $R$ in base $d$ are the symbols from the head to the right, with the symbol under the head as the last digit. $L$ has the symbols to the left of the head, with the nearest one as the last digit.

*(1) The step.* Suppose that the machine reads $a$ and writes $b$. By @eq:turm-move-numbers the new pair is
$$ \bigl( d L + b, \; \lfloor R / d \rfloor \bigr) \;\; \text{(right)}, \qquad \bigl( \lfloor L / d \rfloor, \; d \cdot (d \lfloor R / d \rfloor + b) + (L \bmod d) \bigr) \;\; \text{(left)}. $$
To multiply or divide by $d$ we apply $2x$ or $\lfloor x / 2 \rfloor$ exactly $e$ times. With $\lfloor x / 2 \rfloor$ and $x \bmod 2$ we find the last $e$ binary digits of a number, and so $a$, the state and $L \bmod d$. For each of the finitely many cases the table of the machine gives one composition, and $c$ chooses the right case. If the machine halts, the step changes nothing.

*(2) One number for a configuration.* A recursion has one value, and we have three numbers: $L$, $R$ and the state $q$. Let $w$ be a number with $L, R < 2^{|w|}$. We use $C = (L \cdot 2^{|w|} + R) \cdot d + q$. To write and to read this we need two more functions in $\mathcal{C}$. The first is $\mathrm{up}(x, w) = x \cdot 2^{|w|}$: start with $x$ and take the double in each step, with the bound $(2x + 1) \mathbin{\#} (2w + 1)$. The second is $\mathrm{low}(x, w) = x \bmod 2^{|w|}$, with $\mathrm{low}(x, 0) = 0$. In the step from $w'$ to $w$ one more digit of $x$ comes in front, the last digit of $\mathrm{sh}(x, w')$. If it is 1, we add $2^{|w'|} = w' \mathbin{\#} 1$. The bound is $x$. From $\lfloor C / d \rfloor$ we get $R$ with $\mathrm{low}$ and $L$ with $\mathrm{sh}$. So a function in $\mathcal{C}$ leads from $C$ to the number of the next configuration.

*(3) The run.* Let the input have the length $n$ and let $T$ bound the number of steps. The head visits at most $T$ new cells, so $L$ and $R$ have at most $n + T$ digits in base $d$, and at most $e (n + T)$ binary digits. This is a polynomial in the lengths of $\vec{x}$. By the proof of @prop:barm-growth there is a term $w(\vec{x})$ with $|w(\vec{x})| \ge e (n + T)$, and it is made from the $x_i$ with $0$, $S$, the double and $\#$ only. We take this $w$ for the code, and also for the clock: $\mathrm{run}(0)$ is the start $C_0$, and $\mathrm{run}(z)$ is the configuration after $\mathrm{run}(z')$. For $z = w$ these are $|w| \ge T$ steps, and after the machine halts nothing changes. So $\mathrm{run}(w)$ is the last configuration. All $C$ are below $d \cdot 2^{2 |w|} = d \cdot (w \mathbin{\#} \bar{3})$, and this is the bound.

*(4) The input.* At the start $L = 0$ and $R$ holds the input. The first digit of $x_1$ is under the head, so it must be the last digit of $R$. Let $\sigma_0$ and $\sigma_1$ be the numbers of the symbols 0 and 1. The function
$$ \mathrm{in}(x, r, 0) = r , \qquad \mathrm{in}(x, r, z) = d \cdot \mathrm{in}(x, r, z') + \sigma_i , \quad i = \mathrm{sh}(x, z') \bmod 2 $$
puts the digits of $x$ before the word $r$, one after the other, beginning with the last digit of $x$. For $z = x$ all digits are done. We begin with $r = 0$, use this function for $x_k$, put a comma before the result, go on with $x_{k - 1}$, and so on. A term as in (3) is a bound.

*(5) The output.* At the end the digits of $R$ in base $d$ are the symbols of the result $y$, the first digit of $y$ last. Let $\mathrm{rest}(z)$ be $R$ without its last $|z|$ digits in base $d$, by a recursion like $\mathrm{sh}$. Then we read $y$ from its first digit on:
$$ \mathrm{out}(0) = 0 , \qquad \mathrm{out}(z) = \begin{cases} 2v & \text{if the last symbol of } \mathrm{rest}(z') \text{ is } \sigma_0 , \\ 2v + 1 & \text{if it is } \sigma_1 , \\ v & \text{in all other cases,} \end{cases} \qquad v = \mathrm{out}(z') . $$
If $y$ has $m \ge 1$ digits, then all values are below $2^m$, and $R \ge d^{m - 1} \ge 2^{m - 1}$. So $2R$ is a bound. Since $|w| \ge m$, the value $\mathrm{out}(w)$ is $y = f(\vec{x})$. So $f$ is in $\mathcal{C}$.
:::

A definition in $\mathcal{C}$ mentions no polynomial and no number of steps. The polynomial is hidden in the sign $\#$, the only basic function that makes a number longer by more than one digit.

## Three tools

We shall often use the following facts about $\mathsf{FP}$.

::: corollary cor:barm-tools (Bounds, tests and short searches) {lean="none: it follows from the theorem of Cobham, which has no Lean proof here"}
Let $f$, $g$ and $s$ be in $\mathsf{FP}$.

1. There is a term $b(\vec{x})$ with the signs $0, S, +, \cdot, \#$ and with $f(\vec{x}) \le b(\vec{x})$ for all $\vec{x}$.
2. Let $B(\vec{x})$ be a combination of equations and inequalities $f(\vec{x}) = g(\vec{x})$ and $f(\vec{x}) \le g(\vec{x})$ by $\neg$, $\wedge$ and $\vee$. Then the function that is 1 if $B(\vec{x})$ is true and 0 if not is in $\mathsf{FP}$.
3. If $B(\vec{x}, u)$ is as in part 2, then the function that gives the least $u \le |s(\vec{x})|$ with $B(\vec{x}, u)$, and 0 if there is none, is in $\mathsf{FP}$.
:::

::: proof
The length of $f(\vec{x})$ is at most a polynomial in the lengths of $\vec{x}$, and part 1 follows with @prop:barm-growth. For part 2 a machine computes the values and compares them. For part 3 it tries $u = 0, 1, 2, \dots$ in turn. These are at most $|s(\vec{x})| + 1$ tests, and each takes polynomial time.
:::

In part 3 it matters that the search ends at a *length*. A search up to $s(\vec{x})$ itself can take $2^n$ tests.

::: check chk:barm-cobham

1. Compute $6 + 7$ by the recursion of @ex:barm-addition, without the zeros in front.
2. Let $f(0) = 1$ and $f(z) = f(z') + f(z')$. How long is $f(z)$? Give a bound with $\#$.
3. In the proof, where would the first half fail without the bound $k$?
:::
