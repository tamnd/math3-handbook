---
title: Exercises
---

::: exercise exr:onot-level-three {level=1}
In the game of @fig:onot-opening put two new boxes in the place of three. How many moves does one box of level 3 cause? Write the ordinal of each state, if the player always takes a box of the smallest level, until the first state in which no box has a level above 1.
:::

::: exercise exr:onot-sort {level=1}
Sort these six codes: $\omega^\omega$, $\ \omega^5 \cdot 9 + \omega^4$, $\ \omega^\omega + \omega^5$, $\ \omega^{\omega \cdot 2}$, $\ \omega^{\omega + 3} \cdot 2$, $\ \omega^\omega \cdot 2$.
:::

::: exercise exr:onot-add {level=1}
Let $\alpha = \omega^{\omega + 1} + \omega^2 \cdot 2 + 3$ and $\beta = \omega^{\omega + 1} \cdot 2 + \omega^3 + \omega$. Compute $\alpha \oplus \beta$, $\alpha + \beta$ and $\beta + \alpha$.
:::

::: exercise exr:onot-tower-norm {level=1}
Compute the norm of $\omega^{\omega^\omega} + \omega^2$, and draw its tree. Which code with the same norm is the largest, and which one is the smallest?
:::

::: exercise exr:onot-sum-below {level=2}
Let $\alpha$ and $\beta$ be codes. Show that $\alpha + \beta \le \alpha \oplus \beta$ and $\beta \le \alpha + \beta$.
:::

::: exercise exr:onot-sums-equal {level=2}
Let $\alpha$ and $\beta$ be codes, both not $0$. Show that $\alpha + \beta = \alpha \oplus \beta$ if and only if the last exponent of $\alpha$ is at least the first exponent of $\beta$. When are all three of $\alpha + \beta$, $\beta + \alpha$ and $\alpha \oplus \beta$ equal?
:::

::: exercise exr:onot-natural-product {level=2}
Let $\alpha$ and $\beta$ be codes with the exponents $\alpha_1, \dots, \alpha_k$ and $\beta_1, \dots, \beta_l$. Their *natural product* $\alpha \otimes \beta$ is the code with the $k \cdot l$ exponents $\alpha_i \oplus \beta_j$, sorted.

1. Compute $(\omega + 1) \otimes (\omega + 1)$ and the ordinary product $(\omega + 1) \cdot (\omega + 1)$.
2. Show that $\alpha \otimes \beta = \beta \otimes \alpha$ and $\alpha \otimes (\beta \oplus \gamma) = (\alpha \otimes \beta) \oplus (\alpha \otimes \gamma)$.
3. Show that $\alpha \otimes \beta < \alpha \otimes \gamma$ if $\alpha \ne 0$ and $\beta < \gamma$.
:::

::: exercise exr:onot-number-exponents {level=2}

1. Show that a code is below $\omega^\omega$ if and only if all its exponents are natural numbers. Conclude that the codes of this form have the order type $\omega^\omega$.
2. What is the order type of the set of codes with at most two terms, whose exponents are natural numbers?
:::

::: exercise exr:onot-finite-splits {level=2}
Let $\alpha$ be a code. Show that there are only finitely many pairs $(\beta, \gamma)$ with $\beta \oplus \gamma = \alpha$, and find a formula for their number. How many are there for $\omega^2 + \omega \cdot 3 + 1$? Is the same true for the ordinary sum?
:::

::: exercise exr:onot-other-choice {level=2}
Another book could choose another sequence for the limit $\omega^\omega$, for example
$$ 1, \quad 2, \quad \omega, \quad \omega \cdot 2, \quad \omega^2, \quad \omega^2 \cdot 2, \quad \omega^3, \quad \omega^3 \cdot 2, \quad \dots $$
with the places $0, 1, 2, \dots$ This sequence goes up strictly, and its supremum is $\omega^\omega$.

1. Show that part 2 and part 3 of @lem:onot-norm-step fail with this choice.
2. Let any choice of sequences be given, with $\lambda[0] < \lambda[1] < \dots < \lambda$ and the supremum $\lambda$ for each limit $\lambda$. Show that there are functions $g_\lambda$ from $\mathbb{N}$ to $\mathbb{N}$ such that the sequences $\lambda[g_\lambda(0)], \lambda[g_\lambda(1)], \dots$ satisfy parts 1, 2 and 3.
:::

::: exercise exr:onot-norm-sums {level=2}
Show that $N(\alpha \oplus \beta) = N(\alpha) + N(\beta)$ and $N(\alpha + \beta) \le N(\alpha) + N(\beta)$. When does equality hold in the second claim? Find codes $\alpha < \beta$ such that $N(\alpha)$ is 1000 times as large as $N(\beta)$.
:::

::: exercise exr:onot-walks {level=2}
Write $\alpha \to_n \beta$ if the walk from $\alpha$ with the number $n$ meets $\beta$. (So $\alpha \to_n \alpha$.)

1. Let $\gamma + \xi$ be a sum in which the last exponent of $\gamma$ is at least the first exponent of $\xi$. Show that $\xi \to_n \eta$ implies $\gamma + \xi \to_n \gamma + \eta$.
2. Show that $\xi \to_n \eta$ implies $\omega^\xi \to_n \omega^\eta$.
3. Show that $\lambda[n + 1] \to_{n + 1} \lambda[n]$ for each limit $\lambda$.
4. Conclude that $\alpha \to_n \beta$ implies $\alpha \to_{n + 1} \beta$.
:::

::: exercise exr:onot-count-codes {level=2 compute=true}
Compute the number of codes of norm 9, 10, 11 and 12 in two ways: with the function `Codes` of `examples/F13/ordinals`, which lists them, and with a program that uses @eq:onot-trees and lists nothing. How many digits has the number of codes of norm 100?
:::

::: exercise exr:onot-lean-compare {level=2 lean=true}
Write the expressions of @def:onot-code in Lean as an inductive type with a constant for $0$ and a constructor for $\omega^a + u$. Define the comparison of @alg:onot-compare and a test for codes. Let Lean check with `decide` that $\omega^{\omega^2 + 1} + \omega^2 \cdot 5 < \omega^{\omega^2 + 1} + \omega^3$ and that $1 + \omega$ is no code. Prove that the comparison gives "equal" only for equal expressions, and that it turns round if the two arguments change places.
:::

::: exercise exr:onot-two-power {level=3}
Each code can be written as $\alpha = \omega^{\alpha_1} + \dots + \omega^{\alpha_k} + n$ with $\alpha_1 \ge \dots \ge \alpha_k \ge 1$ and a number $n$. For an exponent $\xi \ge 1$ let $\xi^- = \xi - 1$ if $\xi$ is a number, and $\xi^- = \xi$ if not. Put
$$ 2^\alpha = \omega^{\alpha'} \cdot 2^n \quad \text{with} \quad \alpha' = \omega^{\alpha_1^-} + \dots + \omega^{\alpha_k^-} . $$ {#eq:onot-two-power}

1. Compute $2^{\omega + 5}$, $2^{\omega \cdot 32}$, $2^{\omega^2 + \omega \cdot 3 + 1}$ and $2^{\omega^\omega + \omega \cdot 2}$.
2. Show that $2^\alpha \oplus 2^\alpha = 2^{\alpha + 1}$.
3. Show that $\alpha < \beta$ implies $2^\alpha < 2^\beta$.
4. Show that the value of this code is the ordinal power $2^{o(\alpha)}$ of F3.
5. Which of these facts does $\mathsf{PRA}$ prove?
:::

::: exercise exr:onot-no-next {level=3}
Find a computable linear order $\sqsubset$ of $\mathbb{N}$ of the type $\omega$ with this property: no program finds for each $x$ the next larger member in the order $\sqsubset$.
:::

::: exercise exr:onot-computable-types {level=3}
A *computable well-order* is a decidable set $D \subseteq \mathbb{N}$ with a decidable relation $\sqsubset$ that well-orders $D$.

1. Show that the types of the computable well-orders form an initial segment of the ordinals: if $\alpha$ is such a type and $\beta < \alpha$, then $\beta$ is one.
2. Show that $\varepsilon_0$ and $\varepsilon_0 + 1$ are such types.
3. Show that some countable ordinal is no such type, and that the smallest one is a limit.
:::

::: exercise exr:onot-descent-back {level=4 source=hirst1994}
Let $L$ be a linear order on a set of natural numbers. We write a finite multiset on $L$ as a list $x_1 \ge x_2 \ge \dots \ge x_l$, and we compare lists as in part 2 of @def:onot-code. By the proof of @prop:onot-multiset-type this is the multiset order over $L$. Let $M_0, M_1, M_2, \dots$ be an infinite sequence of lists that goes down strictly. The goal is an infinite sequence in $L$ that goes down strictly. The proof should name each set that it uses. *Arithmetical comprehension* is the axiom schema that says: each formula of arithmetic, which may also speak about given sets, defines a set of numbers.

1. Let $p \ge 1$ be a place and $s$ a stage. Suppose that the first $p - 1$ entries do not change from the stage $s$ on, and that the entries at the place $p$ change again and again. Show that each $M_i$ with $i \ge s$ has at least $p$ entries, and find the sequence in $L$.
2. Suppose now that there is no such place. Show that for each $p$ all lists from some stage on have at least $p$ entries, and that the entry at the place $p$ is the same number $c_p$ from some stage on. Which formula defines the sequence $c_1, c_2, \dots$?
3. Let $q_i$ be the first place at which $M_i$ and the sequence $c$ differ. Show that it exists, that $M_i$ has a larger entry there than $c$, and that $q_i$ tends to infinity.
4. Show that $c$ goes down strictly at infinitely many places.
5. Where do you need the sequence $c$ as a set, and how far is it from the sequence $(M_i)$ in the sense of @def:ahier-jump? What does the proof say about the statement "if $X$ is a well-order, then $\omega^X$ is a well-order"?
:::
