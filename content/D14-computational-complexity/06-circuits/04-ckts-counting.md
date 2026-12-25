---
title: Counting circuits
---

There are $2^{2^n}$ Boolean functions of $n$ variables. A circuit with few gates has a short description, so there are far fewer such circuits. C. E. Shannon drew the conclusion in 1949 [@shannon1949a]: most functions need many gates.

## Most functions are hard

::: theorem thm:ckts-shannon (Shannon) {lean="none: Mathlib has no Boolean circuits; @exr:ckts-lean proves the abstract count"}
Let $n \geq 6$. More than half of all Boolean functions of $n$ variables have a size larger than $\dfrac{2^n}{2n}$.
:::

::: proof
Let $S = \lfloor 2^n / (2n) \rfloor$, so $S \geq 5$. A function of size at most $S$ also has a circuit with exactly $S$ gates whose output is the last gate. To see this, delete all gates after the output gate, and then put gates that are not used in front. If the output is a constant or an input, let the last gate copy it.

The $i$-th gate has $16$ possible types, and each of its two nodes is one of $2 + n + (i - 1) = n + 1 + i$ nodes. So the number of functions of size at most $S$ is at most
$$ N(n, S) = \prod_{i=1}^{S} 16 \, (n + 1 + i)^2 . $$ {#eq:ckts-count}
For $n \geq 6$ we have $n + 1 \leq \frac{7}{64} 2^n$ and $S \leq \frac{1}{12} 2^n$, so $n + 1 + S < \frac15 2^n$. Each factor of @eq:ckts-count is less than $16 \cdot 2^{2n} / 25 < 2^{2n - 0.6}$. So
$$ \log N(n, S) \leq \frac{2^n}{2n} (2n - 0.6) = 2^n - 0.3 \cdot \frac{2^n}{n} \leq 2^n - 3.2 , $$
because $2^n / n \geq 64 / 6$. So $N(n, S)$ is less than half of $2^{2^n}$.
:::

::: example ex:ckts-count (Six variables and a hundred)
For $n = 6$ the bound of the theorem is $64 / 12$, so $S = 5$. Then $N(6, 5) = 9\,471\,369\,255\,321\,600 \approx 9.5 \cdot 10^{15}$. This is the product of the squares of $8, 9, 10, 11, 12$ and of $16^5$. There are $2^{64} \approx 1.8 \cdot 10^{19}$ functions. So fewer than one function in $1900$ has a circuit with five gates. With six gates the count gives nothing, because $N(6, 6) \approx 2.6 \cdot 10^{19}$ is larger than $2^{64}$.

For $n = 100$ most functions need more than $2^{100} / 200 > 6 \cdot 10^{27}$ gates. A table of all values has only $200$ times as many entries. @fig:ckts-count shows the two numbers for $n = 10$.
:::

::: figure fig:ckts-count {fig=d14-ckts-count width=0.8}
The number $\log N(10, s)$ for $s$ gates against $\log 2^{2^{10}} = 1024$. For $s = \lfloor 2^{10} / 20 \rfloor = 51$ the count is far below the line.
:::

## Every function has a circuit of nearly this size

A function is the disjunction of at most $2^n$ terms, one for each $x$ with $f(x) = 1$. This circuit has up to about $n 2^n$ gates. One can save the factor $n^2$.

::: proposition prop:ckts-upper (An upper bound for all functions) {lean="none: Mathlib has no Boolean circuits"}
Each Boolean function of $n \geq 1$ variables has a size of at most $13 \cdot 2^n / n$.
:::

::: proof
The idea is to compute all functions of a few variables once, and to use them many times.

For $n = 1$ one gate is enough, and for $n = 3$ four gates are enough (@sec:ckts-opening). Let $n = 2$ or $n \geq 4$, and let $k \geq 0$ be the integer with $\frac n4 < 2^k \leq \frac n2$.

*All functions of $x_1, \dots, x_k$.* Start with the constants and the variables, and add a gate as long as it gives a new function of $x_1, \dots, x_k$. Each function has some circuit, so the process stops only when all $2^{2^k}$ functions are there. This takes fewer than $2^{2^k} \leq 2^{n/2}$ gates.

*Selection.* For each of the $2^{n-k}$ values of $(x_{k+1}, \dots, x_n)$, the function $f$ becomes a function of $x_1, \dots, x_k$, which is there already. The variable $x_n$ selects between two values $a$ and $b$ by $(x_n \wedge a) \vee (\neg x_n \wedge b)$, which has three gates. A complete binary tree with $2^{n-k} - 1$ such selections gives $f(x)$. This takes fewer than $3 \cdot 2^{n-k} < 12 \cdot 2^n / n$ gates.

For $n = 2$ and for $n \geq 4$ we have $n \leq 2^{n/2}$, so $2^{n/2} \leq 2^n / n$. The sum is less than $13 \cdot 2^n / n$.
:::

O. B. Lupanov found the best constant [@lupanov1958].

::: theorem thm:ckts-lupanov (Lupanov) {lean="none: stated only; Mathlib has no Boolean circuits"}
There are numbers $\varepsilon_n$ with $\varepsilon_n \to 0$ such that each Boolean function of $n \geq 1$ variables has a size of at most $(1 + \varepsilon_n) \, 2^n / n$.
:::

We describe only the idea. Write the values of $f$ as a table with $2^k$ rows for $(x_1, \dots, x_k)$ and $2^{n-k}$ columns for the other variables, where $k = \lceil 3 \log n \rceil$. Cut the rows into strips of $s = \lceil n - 5 \log n \rceil$ rows. In one strip a column has one of only $2^s$ patterns. So for each strip and each pattern, one circuit in $x_1, \dots, x_k$ is enough for all columns with this pattern. The gates that remain say which columns have which pattern. This is one gate $\vee$ for each strip and each column, together about $\frac{2^k}{s} \cdot 2^{n-k} \approx \frac{2^n}{n}$. All other parts need only $O(2^n / n^2)$ gates.

::: example ex:ckts-lupanov (Strips for four variables)
Let $f(x) = 1$ if $(2x_1 + x_2) + (2x_3 + x_4)$ is a prime number. The rows of the table are $0011$, $0110$, $1101$ and $1010$ (@fig:ckts-lupanov). Take strips of two rows. In the lower strip the columns $01$ and $11$ have the same pattern: $1$ above $0$. This pattern stands for the row $x_1 = 1$, $x_2 = 0$, and the two columns together are the condition $x_4 = 1$. So this part of $f$ is $(x_1 \wedge \neg x_2) \wedge x_4$, and we pay once for two columns.
:::

::: figure fig:ckts-lupanov {fig=d14-ckts-lupanov width=0.7}
The table of the function in @ex:ckts-lupanov, cut into two strips. In the lower strip two columns have the same pattern.
:::

## All sizes occur

::: theorem thm:ckts-size-hierarchy (Size hierarchy) {lean="none: Mathlib has no Boolean circuits"}
Let $n \geq 1$, and let $S_n$ be the largest size of a Boolean function of $n$ variables. For each integer $s$ with $0 \leq s < S_n$ there is a function $f$ of $n$ variables whose size lies above $s$ and is at most $s + n$.
:::

::: proof
Let $h$ be a function of size $S_n$. Start with the constant $0$, which has size $0$, and change one value after the other from $0$ to $1$ until we have $h$. If $f$ changes at the point $a$, the new function is $f \vee m$, where $m$ is $1$ only at $a$. The function $m$ is a conjunction of $n$ variables or negations. The negations are part of the next gates. So $m$ and the last $\vee$ need together at most $n$ gates more than $f$.

So the size grows by at most $n$ in each step. Take the first function in this sequence with a size above $s$. The one before has size at most $s$, so this function has size at most $s + n$.
:::

## A function that we can name

By @thm:ckts-shannon hard functions are everywhere, but the count does not show one. For a function that depends on all its $n$ variables, $n - 1$ gates are necessary (@exr:ckts-all-variables). A proof of $\mathrm{P} \neq \mathrm{NP}$ by @cor:ckts-lower-bound needs a set in $\mathrm{NP}$ whose size grows faster than each polynomial. We are far from this.

J. Li and T. Yang showed in 2022 that a certain function which is computable in polynomial time needs $3.1 \, n - o(n)$ gates [@liyang2022]. On 25 December 2026 we know of no larger lower bound for a set in $\mathrm{NP}$, so no set in $\mathrm{NP}$ is known to need more than a constant times $n$ gates. In a manuscript of 25 October 2026, OpenAI claims that the exponential time hypothesis is false. As a consequence it claims that some set in $\mathrm{E}$ with an oracle in $\mathrm{NP}$ needs more than $c \, n$ gates for each constant $c$ and infinitely many $n$ [@openai2026an]. On 25 December 2026 this had not been refereed. That set need not be in $\mathrm{NP}$.

::: check chk:ckts-counting
1. Where does the proof of @thm:ckts-shannon use that the output is the last gate?
2. Which integer $k$ does the proof of @prop:ckts-upper take for $n = 20$? Compare $2^{2^k}$ with $2^{n-k}$.
3. By @sec:ckts-opening, $S_3 = 4$. What does @thm:ckts-size-hierarchy say for $n = 3$ and $s = 3$?
:::
