---
title: "Course-of-values recursion"
---

The schema @eq:prec-schema gives $h(x, y + 1)$ from the one value $h(x, y)$. Many recursions look further back. The Fibonacci numbers use two earlier values, and the Catalan numbers of D1 use all of them. This section shows that such recursions stay inside the class: the codes of Chapter 1 pack many values into one, and a primitive recursion carries the pack.

## Several functions at once

Several functions may be defined together, each step using the last values of all of them. Let $f_1, \dots, f_n \colon \mathbb{N}^k \to \mathbb{N}$ and $g_1, \dots, g_n \colon \mathbb{N}^{k + 1 + n} \to \mathbb{N}$ be primitive recursive, and let
$$ h_j(x, 0) = f_j(x), \qquad h_j(x, y + 1) = g_j\bigl(x, y, h_1(x, y), \dots, h_n(x, y)\bigr) \quad (1 \le j \le n). $$
Then each $h_j$ is primitive recursive. Indeed $H(x, y) = \operatorname{code}(h_1(x, y), \dots, h_n(x, y))$ satisfies
$$ H(x, 0) = \operatorname{code}(f_1(x), \dots, f_n(x)), \qquad H(x, y + 1) = \operatorname{code}\bigl(g_1(x, y, e_1, \dots, e_n), \dots, g_n(x, y, e_1, \dots, e_n)\bigr), $$
with $e_i = \operatorname{entry}(H(x, y), i)$. This is a primitive recursion by @prop:prec-coding, and $h_j(x, y) = \operatorname{entry}(H(x, y), j)$. The proof of @thm:prec-loop used the same device for the registers of a loop.

The Fibonacci numbers $F_0 = 0$, $F_1 = 1$, $F_{y + 2} = F_{y + 1} + F_y$ come this way, as the pair $a(y) = F_y$ and $b(y) = F_{y + 1}$:
$$ a(0) = 0, \quad b(0) = 1, \qquad a(y + 1) = b(y), \quad b(y + 1) = a(y) + b(y). $$
The loop keeps the last two values, as a program does, and it takes $y$ passes where the recursive call of F1 for $F_y$ took a count of calls that grows like $F_y$.

## All earlier values

For $h \colon \mathbb{N}^{k + 1} \to \mathbb{N}$, the *history* of $h$ at $(x, y)$ is the code of all its earlier values, the newest first:
$$ \overline{h}(x, y) = \operatorname{code}\bigl(h(x, y - 1), h(x, y - 2), \dots, h(x, 0)\bigr), $$
with $\overline{h}(x, 0) = \operatorname{code}() = 0$. Then $\operatorname{entry}(\overline{h}(x, y), i) = h(x, y - i)$ for $1 \le i \le y$. A definition in which $h(x, y)$ is given from $x$, $y$ and $\overline{h}(x, y)$ is a definition by **course-of-values recursion**. By strong induction on $y$ it defines at most one function, and the proof below shows that it defines one.

::: proposition prop:prec-course-of-values (Course-of-values recursion) {lean="none: the proof needs the coding of sequences, which this library has not stated yet"}
Let $g \colon \mathbb{N}^{k + 2} \to \mathbb{N}$ be primitive recursive, and let $h \colon \mathbb{N}^{k + 1} \to \mathbb{N}$ satisfy
$$ h(x, y) = g\bigl(x, y, \overline{h}(x, y)\bigr) $$ {#eq:prec-course-of-values}
for all $x$ and $y$. Then $h$ is primitive recursive. The same holds without $x$, for $g \colon \mathbb{N}^2 \to \mathbb{N}$ and $h \colon \mathbb{N} \to \mathbb{N}$.
:::

::: proof
The history grows by one value at a time, put in front:
$$ \overline{h}(x, 0) = 0, \qquad \overline{h}(x, y + 1) = \operatorname{cons}\bigl(h(x, y), \overline{h}(x, y)\bigr) = \operatorname{cons}\bigl(g(x, y, \overline{h}(x, y)), \overline{h}(x, y)\bigr). $$
The second equation holds because $\operatorname{code}(a_1, a_2, \dots, a_m) = \operatorname{cons}(a_1, \operatorname{code}(a_2, \dots, a_m))$. The right side is a primitive recursive function of $x$, $y$ and $\overline{h}(x, y)$, so $\overline{h}$ is defined by primitive recursion and is primitive recursive. Then $h(x, y) = g(x, y, \overline{h}(x, y))$ is a composition. Without $x$, the recursion is $\operatorname{Rec}(0, \cdot)$.
:::

The order with the newest value first makes the step a single $\operatorname{cons}$. With the oldest value first, the step would have to put the new value at the end, which is primitive recursive too but needs a longer proof.

As an example, the Catalan numbers $C_0 = 1$ and $C_{y} = \sum_{i < y} C_i \, C_{y - 1 - i}$ for $y \ge 1$ count the binary trees with $y$ nodes (D1, @def:catalan-number). Here $C_i = \operatorname{entry}(\overline{C}(y), y - i)$ for $i < y$. So the step is
$$ g(y, z) = \begin{cases} 1 & \text{if } y = 0, \\ \sum_{i < y} \operatorname{entry}(z, y - i) \cdot \operatorname{entry}(z, i + 1) & \text{if } y \ge 1, \end{cases} $$
since $C_{y - 1 - i} = \operatorname{entry}(\overline{C}(y), i + 1)$. It is a bounded sum and a definition by cases, so $y \mapsto C_y$ is primitive recursive by @prop:prec-course-of-values. The values are $1, 1, 2, 5, 14, 42, \dots$.

## What is still missing

Each recursion of this chapter so far recurs on one argument and runs down to $0$ in a count of steps known in advance. A recursion on two arguments at once, in which the value at $(m + 1, n + 1)$ calls the function at a point whose second argument is itself a value of the function, is of another kind. The next section shows that such a nested recursion can leave the class.

::: check chk:prec-course-of-values
1. Write $\overline{h}(3)$ for the Fibonacci numbers $h(y) = F_y$, first as a list and then as $\operatorname{cons}$ applied three times to $0$.
2. Define $h(0) = 1$ and $h(y) = h(0) + h(1) + \dots + h(y - 1)$ for $y \ge 1$. Write the step $g$ of @eq:prec-course-of-values and compute $h(4)$.
3. Why is $\operatorname{entry}(\overline{h}(x, y), i) = h(x, y - i)$ only for $1 \le i \le y$? What is it for $i > y$?
:::
