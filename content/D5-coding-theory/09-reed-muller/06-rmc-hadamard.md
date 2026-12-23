---
title: Hadamard codes and the fast transform
---

The codes of order 1 have a second description by matrices with entries 1 and $-1$, and it gives a fast decoder.

## Matrices with orthogonal rows

A Hadamard matrix of order $N$ is an $N \times N$ matrix $H$ with entries 1 and $-1$ and $H H^{\mathsf T} = N I$. So any two different rows are orthogonal: they agree in half of the positions.

Sylvester's construction doubles the order. Put $H_0 = (1)$ and
$$ H_{m+1} = \begin{pmatrix} H_m & H_m \\ H_m & -H_m \end{pmatrix} . $$ {#eq:rmc-sylvester}
Number the rows and the columns of $H_m$ by the points of $\mathbb{F}_2^m$ in our order. Then the entry in row $a$ and column $x$ is
$$ (-1)^{a \cdot x} , \qquad a \cdot x = a_1 x_1 + \dots + a_m x_m \in \mathbb{F}_2 . $$ {#eq:rmc-character}
Indeed the sign changes only in the last block, where $a_{m+1} = x_{m+1} = 1$. Two rows $a \ne a'$ agree at the points with $(a - a') \cdot x = 0$. These are half of all points, so $H_m$ is a Hadamard matrix of order $2^m$ (@fig:rmc-hadamard).

::: figure fig:rmc-hadamard {fig=d5-rmc-hadamard width=0.6}
The Sylvester matrix $H_4$ of order 16. A dark cell is $-1$. The four blocks of @eq:rmc-sylvester are separated by the two long lines, and the last block is the negative of the others.
:::

Other orders occur too. If $N \ge 3$, then $N$ is a multiple of 4. To see this, take three rows $h, h', h''$. By orthogonality the sum of $(h_j + h'_j)(h_j + h''_j)$ over $j$ is $\sum_j h_j^2 = N$, and each term is 0 or 4. For a prime $p$ with $p \equiv 3 \pmod 4$, Paley built a Hadamard matrix of order $p + 1$ from the squares modulo $p$ [@paley1933]. The first order that is not a power of 2 is 12, from $p = 11$.

Write 0 for 1 and 1 for $-1$. Then the rows of $H$ and of $-H$ become $2N$ binary words of length $N$. Two different ones have distance $N/2$ or $N$. With $N = 2d$ this gives $4d$ words of length $2d$ and distance $d$, and @prop:cbd-plotkin-2d says that there cannot be more. So $A_2(2d, d) = 4d$ whenever a Hadamard matrix of order $2d$ exists. For $N \ge 4$ the number $d$ is even. This is the equality that @ex:cbd-plotkin-equality announced.

## The Hadamard code

::: definition def:rmc-hadamard-code (Hadamard code)
Let $m \ge 1$. The **Hadamard code** of dimension $m$ is the binary code of the words $(a \cdot x)_{x \in \mathbb{F}_2^m}$ for all $a \in \mathbb{F}_2^m$.
:::

::: lean def:rmc-hadamard-code
:::

Its words are the rows of $H_m$, written with 0 and 1. It is a $[2^m, m, 2^{m-1}]$ code, and all nonzero words have weight $2^{m-1}$. The letter at $x = 0$ is always 0. Without this letter it is the simplex code of Chapter 3 for $m \ge 2$, which has equality in @thm:cbd-plotkin. Some books give the name Hadamard code to $\operatorname{RM}(1, m)$, which contains the complements too.

::: proposition prop:rmc-first-order-weights (Weights of order 1)
Let $m \ge 1$. The code $\operatorname{RM}(1, m)$ consists of the words of $a \cdot x + b$ with $a \in \mathbb{F}_2^m$ and $b \in \mathbb{F}_2$. It has one word of weight 0, one word of weight $2^m$, and $2^{m+1} - 2$ words of weight $2^{m-1}$.
:::

::: proof
A reduced polynomial of degree at most 1 is $a_1 x_1 + \dots + a_m x_m + b$. For $a = 0$ the word is constant, with weight 0 or $2^m$. Let $a_i = 1$. The points form pairs $x, x + e_i$, and the two values in each pair are different. So the weight is $2^{m-1}$.
:::

::: lean prop:rmc-first-order-weights
:::

For $m = 5$ the numbers are 1, 62 and 1. The words are the rows of $H_m$ and $-H_m$, so their number is the largest possible for this length and distance.

## The transform

Let $y$ be a received word. To find the nearest word of $\operatorname{RM}(1, m)$, we count the agreements with all words $a \cdot x$ at once.

::: definition def:rmc-wht (Walsh-Hadamard transform)
Let $F \colon \mathbb{F}_2^m \to \mathbb{R}$. The [Walsh-Hadamard transform]{.idx} of $F$ is the function $\widehat{F} \colon \mathbb{F}_2^m \to \mathbb{R}$ with
$$ \widehat{F}(a) = \sum_{x \in \mathbb{F}_2^m} F(x) (-1)^{a \cdot x} . $$ {#eq:rmc-wht}
:::

::: lean def:rmc-wht
:::

If we write $F$ as a column of $2^m$ numbers, then $\widehat{F} = H_m F$. The matrix $H_m$ is symmetric, so $H_m^2 = 2^m I$. So the transform of $\widehat{F}$ is $2^m F$, and the sum of squares grows by the factor $2^m$:
$$ \sum_{a} \widehat{F}(a)^2 = F^{\mathsf T} H_m^{\mathsf T} H_m F = 2^m \sum_x F(x)^2 . $$ {#eq:rmc-parseval}

::: proposition prop:rmc-nearest-affine (The nearest word)
Let $y$ be a binary word of length $2^m$, and let $F(x) = (-1)^{y(x)}$. The distance from $y$ to the word of $a \cdot x + b$ is
$$ \tfrac{1}{2} \bigl( 2^m - (-1)^b \, \widehat{F}(a) \bigr) . $$ {#eq:rmc-nearest}
So the nearest words of $\operatorname{RM}(1, m)$ are those for which $|\widehat{F}(a)|$ is largest, with $b = 0$ if $\widehat{F}(a) > 0$ and $b = 1$ if $\widehat{F}(a) < 0$.
:::

::: proof
The number $(-1)^b \widehat{F}(a)$ is the sum of $(-1)^{y(x) + a \cdot x + b}$ over all $x$. A position where the two words agree adds 1, and a position where they differ adds $-1$. If they differ in $D$ positions, the sum is $2^m - 2D$. Solve for $D$. The distance is smallest when $(-1)^b \widehat{F}(a)$ is largest. By @eq:rmc-parseval not all $\widehat{F}(a)$ are 0, so this largest value is $\max |\widehat{F}(a)| > 0$.
:::

::: lean prop:rmc-nearest-affine
:::

If the largest value of $|\widehat{F}(a)|$ occurs for several $a$, there are several nearest words, and the decoder must choose one.

## The fast transform

A direct computation of @eq:rmc-wht needs $2^m - 1$ additions or subtractions for each $a$, so $2^m (2^m - 1)$ in all. By @eq:rmc-sylvester we can transform the two halves of $F$ first and combine them with one more layer.

::: algorithm alg:rmc-fht (Fast Walsh-Hadamard transform)
1. input: a list $F$ of $2^m$ numbers
2. for $i = 1, \dots, m$:
3. | for each point $x$ with $x_i = 0$: $(F(x), F(x + e_i)) \leftarrow (F(x) + F(x + e_i), \; F(x) - F(x + e_i))$
4. output: $F$
:::

```go file=examples/D5/reedmuller/reedmuller.go region=fht
for h := 1; h < len(F); h *= 2 {
    for x := range F {
        if x&h == 0 {
            F[x], F[x+h] = F[x]+F[x+h], F[x]-F[x+h]
            count += 2
        }
    }
}
```

::: theorem thm:rmc-fht (The fast transform) {lean="none: needs an invariant of the rounds of the fast transform and a count of its operations; the proof is long"}
For a list $F$ of $2^m$ numbers, @alg:rmc-fht returns $\widehat{F}$. It uses $m 2^m$ additions and subtractions.
:::

::: proof
By induction on $i$, after the pass for $x_i$ the entry at the place $(a_1, \dots, a_i, x_{i+1}, \dots, x_m)$ is
$$ \sum_{x_1, \dots, x_i \in \mathbb{F}_2} F(x_1, \dots, x_m) (-1)^{a_1 x_1 + \dots + a_i x_i} . $$
Before the first pass this is $F$. In the pass for $x_i$ the two entries of a pair have $x_i = 0$ and $x_i = 1$ and agree in the other places. The new entry for $a_i = 0$ is their sum, and for $a_i = 1$ it is their difference. This is the sum over $x_i$ with the sign $(-1)^{a_i x_i}$. For $i = m$ the entry at $a$ is $\widehat{F}(a)$.

Each pass has $2^{m-1}$ pairs with one addition and one subtraction. The $m$ passes need $m 2^m$ operations.
:::

@fig:rmc-butterfly shows the three passes for $m = 3$. The fast Fourier transform is built in the same way.

::: figure fig:rmc-butterfly {fig=d5-rmc-butterfly width=0.95}
The fast transform for $m = 3$. Each layer combines pairs of entries. A dashed line enters with a minus sign. The input is the list $(-1)^{y(x)}$ of the word $y = 00011110$.
:::

::: example ex:rmc-decode (Seven errors in $\operatorname{RM}(1, 5)$)
Send the word of $1 + x_1 + x_3$, and let the letters at the points with the numbers $1, 6, 11, 14, 19, 24, 30$ be wrong. The transform of the received word takes $5 \cdot 32 = 160$ operations, against $32 \cdot 31 = 992$ for the direct sums. The result is in @fig:rmc-decode. The value at $a = (1, 0, 1, 0, 0)$ is $-18$, and all others lie between $-10$ and 10. So $b = 1$, and the distance is $(32 - 18)/2 = 7$. The decoder returns $x_1 + x_3 + 1$.

Up to 7 errors always leave a value of size at least $32 - 14 = 18$ at the sent $a$, and values of size at most 14 at all others.
:::

::: figure fig:rmc-decode {fig=d5-rmc-decode width=1}
The transform of the received word of @ex:rmc-decode at the 32 points $a$, numbered as in @eq:rmc-order. The value at the number 5 is $-18$. The shaded band is the range from $-14$ to 14, where all other values must lie for 7 errors.
:::

The ground station did these steps in hardware. The machine for the fast transform was called the Green machine, after its designer [@massey1992]. The real receiver did not first decide each bit. It used the measured signal values as the list $F$.

## One bit from two letters

To find one bit $a_i$ of the message of a Hadamard codeword, two letters are enough:
$$ a \cdot x + a \cdot (x + e_i) = a_i \quad \text{for every } x . $$ {#eq:rmc-two-letters}

::: proposition prop:rmc-local (Local decoding with two letters)
Let $m \ge 1$, $a \in \mathbb{F}_2^m$ and $0 \le \delta \le 1$. Let $y$ differ from the word $(a \cdot x)_x$ in at most $\delta 2^m$ positions. Choose $x \in \mathbb{F}_2^m$ uniformly. Then $y(x) + y(x + e_i) = a_i$ with probability at least $1 - 2 \delta$.
:::

::: proof
The point $x$ is uniform, so $y(x)$ is wrong with probability at most $\delta$. The point $x + e_i$ is also uniform, so $y(x + e_i)$ is wrong with probability at most $\delta$. The two events are not independent, but the probability that one of them occurs is at most the sum $2 \delta$. If neither occurs, @eq:rmc-two-letters gives $a_i$.
:::

::: lean prop:rmc-local
:::

For $\delta < 1/4$ this is better than a coin toss, and we can repeat it and take the majority. The number of letters read does not depend on $m$. The price is the rate $m/2^m$.

## Waves on a group {#sec:rmc-link-n8 link=N8}

N8 studies the same [[walsh-hadamard-transform|transform]] on the group $\mathbb{F}_2^m$ and proves @thm:rmc-fht by the block form of the matrix (@prop:fagr-walsh). The signs $(-1)^{a \cdot x}$ are the waves of this group.

## Balanced signs {#sec:rmc-link-d4 link=D4}

D4 calls the same matrices [[hadamard-matrix|Hadamard matrices]] (@def:dsc-hadamard). There they give families of sets for which every colouring with two colours is unbalanced. Whether every multiple of 4 is the order of such a matrix is an open question.

::: check chk:rmc-hadamard
1. Let $y = 0010$ with $m = 2$. Compute the transform of $(-1)^y$. How many nearest words does $y$ have in $\operatorname{RM}(1, 2)$?
2. How many errors does $\operatorname{RM}(1, 6)$ correct, and how large is then $|\widehat{F}(a)|$ at the sent $a$ at least?
3. A word of the Hadamard code has 10% wrong letters. What does @prop:rmc-local say?
:::
