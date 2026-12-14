---
title: Examples
---

A vector space needs a set, an addition, a scalar multiplication, a zero and negatives, and the eight rules must hold. In each example below the operations act on numbers that the objects carry: entries, coefficients or values. The rules then hold because the same rules hold for real numbers. This section goes through the examples that the rest of the volume uses.

## Lists and tables

The space $\mathbb{R}^n$ is the first example, by @prop:vector-arithmetic. The set $\mathbb{R}^{m \times n}$ of $m \times n$ matrices is the second. Matrices of the same size add entry by entry, and a number multiplies each entry (@sec:matrices-as-maps). The zero is the zero matrix, and the negative of $A = [a_{ij}]$ is $-A = [-a_{ij}]$. Each of the eight rules is a rule of real numbers in each of the $mn$ places. In fact an $m \times n$ matrix is a list of $mn$ numbers written in a rectangle, and the operations do not look at the shape. As a vector space, $\mathbb{R}^{2 \times 3}$ is $\mathbb{R}^6$ with the entries placed in two rows.

The matrix product plays no part here. A vector space has no product of two vectors, and when we treat matrices as vectors we use only their sums and multiples.

## Polynomials

For a whole number $n \ge 0$, let $\mathcal{P}_n$ be the set of the polynomials
$$ p(x) = a_0 + a_1 x + a_2 x^2 + \dots + a_n x^n $$
with real coefficients $a_0, \dots, a_n$. The degree of $p$ is the largest $k$ with $a_k \neq 0$, so $\mathcal{P}_n$ holds the polynomials of degree at most $n$ and the zero polynomial, whose coefficients are all 0. Two polynomials add coefficient by coefficient, and a number multiplies each coefficient:
$$ (p + q)(x) = (a_0 + b_0) + (a_1 + b_1)x + \dots + (a_n + b_n)x^n, \qquad (cp)(x) = ca_0 + ca_1 x + \dots + ca_n x^n . $$
The sum and the multiple are again in $\mathcal{P}_n$. A polynomial of $\mathcal{P}_n$ is fixed by its list of coefficients $(a_0, a_1, \dots, a_n)$ in $\mathbb{R}^{n+1}$, and the two operations act on the lists as the operations of $\mathbb{R}^{n+1}$ do. So the eight rules hold in $\mathcal{P}_n$ because they hold in $\mathbb{R}^{n+1}$, and $\mathcal{P}_n$ is a vector space.

::: example ex:polynomial-sum (A sum of polynomials)
Take $p(x) = 1 + x - x^2$ and $q(x) = -2 + x^2$ in $\mathcal{P}_2$. Their sum is $(p + q)(x) = -1 + x$, a polynomial of degree 1, which is still in $\mathcal{P}_2$. In coefficient lists the sum reads $(1, 1, -1) + (-2, 0, 1) = (-1, 1, 0)$. Panel (a) of @fig:polynomial-space draws the three graphs. At each $x$ the height of $p + q$ is the sum of the heights of $p$ and $q$.
:::

::: figure fig:polynomial-space {fig=a1-polynomial-space width=0.95}
Polynomials as vectors. (a) The parabolas $p(x) = 1 + x - x^2$ and $q(x) = -2 + x^2$ add to the line $p + q$, which is also in $\mathcal{P}_2$. (b) The multiples $2p$, $p/2$ and $-p$ stretch the graph of $p$ up and down from the $x$-axis.
:::

The set $\mathcal{P}$ of all polynomials, of any degree, is also a vector space. Two polynomials of $\mathcal{P}$ have degrees at most $n$ for some $n$, so they both lie in $\mathcal{P}_n$, and there we can add them and check the rules. Each $\mathcal{P}_n$ lies inside $\mathcal{P}$, and $\mathcal{P}_0 \subseteq \mathcal{P}_1 \subseteq \mathcal{P}_2 \subseteq \cdots$. The space $\mathcal{P}$ is not $\mathbb{R}^k$ for any $k$ in disguise: Chapter 5 shows that it is too large for that.

## Functions

The coefficients of a polynomial give one way to add polynomials. The values give another. The value of $p + q$ at $x$ is $p(x) + q(x)$, and this way of adding works for any functions with real values, not only for polynomials. Let $S$ be a set. We write $\mathcal{F}(S)$ for the set of all functions $f$ from $S$ to $\mathbb{R}$. For $f$ and $g$ in $\mathcal{F}(S)$ and a real number $c$, the sum $f + g$ and the multiple $cf$ are the functions with the values
$$ (f + g)(s) = f(s) + g(s), \qquad (cf)(s) = c\,f(s) \qquad \text{for each } s \text{ in } S. $$ {#eq:pointwise}
We say that the operations act point by point. The zero of $\mathcal{F}(S)$ is the zero function, with the value 0 at each point, and the negative of $f$ is the function $-f$ with the values $(-f)(s) = -f(s)$.

::: proposition prop:function-space (Functions form a vector space)
For each set $S$, the set $\mathcal{F}(S)$ of the functions from $S$ to $\mathbb{R}$, with the operations @eq:pointwise, the zero function and the negatives $-f$, is a vector space.
:::

::: proof
The sum and the multiple of @eq:pointwise are functions from $S$ to $\mathbb{R}$, so they are in $\mathcal{F}(S)$. Two functions are equal when they have the same value at each point. So each rule is a statement about the values at each point $s$, and there it is a rule of real numbers. For example, rule 7 asks that $c(f + g) = cf + cg$. At the point $s$ the left side has the value $c\,(f(s) + g(s))$ and the right side $c\,f(s) + c\,g(s)$, and these are equal by the distributive law for real numbers. Rule 3 at $s$ reads $f(s) + 0 = f(s)$, and rule 4 reads $f(s) + (-f(s)) = 0$. The other rules go in the same way.
:::

The proposition holds for any set $S$, small or large. When $S = \{1, 2, \dots, n\}$, a function on $S$ is a list of $n$ values, and @sec:r-n already read the vectors of $\mathbb{R}^n$ this way. The operations @eq:pointwise are then the operations of $\mathbb{R}^n$, so $\mathbb{R}^n$ is $\mathcal{F}(\{1, \dots, n\})$. When $S$ is the interval $[0, 1]$, a vector is a function on the whole interval, and its graph is a curve. @fig:function-space puts the two cases side by side.

::: figure fig:function-space {fig=a1-function-space width=0.95}
Two vectors of function spaces. (a) A function on the set $\{1, 2, 3\}$ has three values, here 2, $-1$ and 1.5, so it is the vector $(2, -1, 1.5)$ of $\mathbb{R}^3$. (b) A function $f$ on the interval $[0, 1]$ has a value at each of infinitely many points. The multiple $2f$ doubles each value.
:::

Similarly, $\mathbb{R}^{m \times n}$ is $\mathcal{F}(S)$ for the set $S$ of the pairs $(i, j)$ with $1 \le i \le m$ and $1 \le j \le n$, and $\mathcal{P}_n$ sits inside $\mathcal{F}(\mathbb{R})$, since a polynomial is a function on the real line. Two different polynomials have different values at some point, so the two ways of adding polynomials, by coefficients and by values, give the same polynomial.

## Sequences

A sequence $(a_0, a_1, a_2, \dots)$ of real numbers is a function on the set $\{0, 1, 2, \dots\}$: it sends $k$ to $a_k$. By @prop:function-space the sequences form a vector space. Sequences add term by term and a number multiplies each term, as in the third panel of @fig:spaces-opening. A sequence is a vector with infinitely many entries.

::: example ex:fibonacci-sum (Sequences with the Fibonacci rule)
The Fibonacci sequence $(0, 1, 1, 2, 3, 5, 8, 13, \dots)$ and the Lucas sequence $(2, 1, 3, 4, 7, 11, 18, 29, \dots)$ both obey the rule
$$ a_{k+2} = a_{k+1} + a_k \qquad \text{for } k = 0, 1, 2, \dots $$ {#eq:fibonacci-rule}
Their sum is $(2, 2, 4, 6, 10, 16, 26, 42, \dots)$, and it obeys the rule too: $4 = 2 + 2$, $6 = 4 + 2$, $10 = 6 + 4$. This is no accident. If $\mathbf{a}$ and $\mathbf{b}$ obey @eq:fibonacci-rule, then
$$ a_{k+2} + b_{k+2} = (a_{k+1} + a_k) + (b_{k+1} + b_k) = (a_{k+1} + b_{k+1}) + (a_k + b_k), $$
so $\mathbf{a} + \mathbf{b}$ obeys it. In the same way $c\mathbf{a}$ obeys it, and so does the zero sequence.
:::

So the sequences that obey @eq:fibonacci-rule are closed under the two operations. The next section shows that such a set is a vector space in its own right, with no need to check the eight rules again. The same holds for the solutions of a homogeneous system $A\mathbf{x} = \mathbf{0}$ (@prop:homogeneous-closed). In each case the set lies inside a larger vector space and is closed under its operations. Such sets are the subject of @sec:subspaces.

The Lean library of this book writes $\mathcal{F}(S)$ as the type `S → ℝ` of Lean functions. Mathlib already makes it a module over $\mathbb{R}$, with the operations @eq:pointwise, and the tied theorem builds the eight rules from that module.

::: lean prop:function-space
:::

::: check chk:examples
1. In $\mathcal{P}_3$ compute $2(1 - x + x^3) - 3(x - x^2)$. What is its list of coefficients in $\mathbb{R}^4$?
2. Let $S = \{a, b\}$, a set with two points. Which space of Chapter 1 is $\mathcal{F}(S)$ in disguise?
3. The sequence $(1, 3, 4, 7, 11, \dots)$ obeys @eq:fibonacci-rule. Write it as a sum of a multiple of the Fibonacci sequence and a multiple of the Lucas sequence.
:::
