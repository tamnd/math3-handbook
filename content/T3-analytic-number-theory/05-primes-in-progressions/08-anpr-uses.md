---
title: Uses
---

Look for a prime $p$ modulo which none of the numbers $-1$, $3$ and $5$ is a square. The first ones are $7$, $43$, $67$, $103$ and $127$. They are all $\equiv 7$ or $43 \pmod{60}$. Reciprocity turns a question about squares modulo $p$ into a question about the class of $p$, and then Dirichlet's theorem gives the primes. @fig:anpr-symbols shows the classes modulo 60.

## Prescribed symbols

::: proposition prop:anpr-prescribed-symbols (Primes with given Legendre symbols)
Let $\ell_1, \dots, \ell_r$ be different primes, let $\varepsilon_0, \varepsilon_1, \dots, \varepsilon_r$ be signs, and let $Q = 4 \ell_1 \cdots \ell_r$. A prime $p \nmid Q$ satisfies
$$ \Big( \frac{-1}{p} \Big) = \varepsilon_0 , \qquad \Big( \frac{\ell_i}{p} \Big) = \varepsilon_i \quad (1 \le i \le r) $$ {#eq:anpr-symbols}
exactly if it is in one of certain $\frac{\varphi(Q)}{2^{r + 1}}$ classes modulo $Q$, and these classes are prime to $Q$. So there are infinitely many such primes, and their share of all primes tends to $\frac{1}{2^{r + 1}}$.
:::

::: proof
*The symbols of $-1$ and $2$.* The first condition says $p \equiv \varepsilon_0 \pmod 4$. This is one class of the two units modulo 4. If 2 is one of the $\ell_i$, then $8 \mid Q$. By the supplements (@thm:qres-supplements) the pair of the symbols of $-1$ and $2$ is $(1, 1)$, $(-1, -1)$, $(1, -1)$ and $(-1, 1)$ for $p \equiv 1, 3, 5, 7 \pmod 8$. So the two conditions leave one class of the four units modulo 8.

*The symbol of an odd $\ell$.* By the reciprocity law (@thm:rcp-reciprocity)
$$ \Big( \frac{\ell}{p} \Big) = \Big( \frac p\ell \Big) (-1)^{\frac{\ell - 1}{2} \cdot \frac{p - 1}{2}} = \Big( \frac p\ell \Big) \varepsilon_0^{(\ell - 1)/2} . $$
So the condition gives $\big( \frac p\ell \big)$ a fixed value. By @prop:qres-half this leaves $\frac{\ell - 1}{2}$ of the $\ell - 1$ units modulo $\ell$.

*Together.* The number $Q$ is the product of $4$ or $8$ and the odd $\ell_i$. By the Chinese remainder theorem (@thm:zn-crt-map) the units modulo $Q$ are the systems of units modulo these factors. Each of the $r + 1$ conditions keeps half of them. So $\frac{\varphi(Q)}{2^{r + 1}}$ classes remain. This number is at least 1, and @thm:anpr-dirichlet gives infinitely many primes in each class. By @thm:anpr-prime-number each class has the share $\frac{1}{\varphi(Q)}$.
:::

::: figure fig:anpr-symbols {fig=t3-anpr-symbols width=0.95}
The 16 units modulo 60, one column for each. The three rows show the symbols of $-1$, $3$ and $5$ for the primes in the class: a filled square for $1$ and an empty one for $-1$. Each of the 8 patterns occurs in two columns.
:::

In @fig:anpr-symbols the classes 7 and 43 have three empty squares. The classes 1 and 49 have three filled squares. The prime 61 is the first one in these classes, and indeed $11^2 \equiv -1$, $8^2 \equiv 3$ and $26^2 \equiv 5 \pmod{61}$.

## Squares modulo all primes

The number 10 is a square modulo 3, 13, 31, 37, 41 and 43. If a number is a square modulo every prime, must it be a square?

::: corollary cor:anpr-squares (A local test for squares)
Let $n$ be an integer.

1. If $n$ is a square modulo $p$ for all primes $p$ with at most finitely many exceptions, then $n$ is a square.
2. If $n$ is not a square, then $\big( \frac np \big) = -1$ for half of the primes: the number of such $p \le x$, divided by $\pi(x)$, tends to $\frac12$.
:::

::: proof
Part 1 follows from part 2, and 0 is a square. So let $n$ be an integer that is not a square. Write $n = \pm m^2 \ell_1 \cdots \ell_r$ with $m \ge 1$, different primes $\ell_i$ and $r \ge 0$. Since $n$ is not a square, the sign is $-$ or $r \ge 1$.

Let $p$ be a prime that does not divide $2n$. Let $\varepsilon_0$ be the symbol of $-1$, and let $\varepsilon_i$ be the symbol of $\ell_i$. Then $\big( \frac np \big)$ is the product of some of the signs $\varepsilon_0, \dots, \varepsilon_r$: all the $\varepsilon_i$ with $i \ge 1$, and also $\varepsilon_0$ if $n < 0$. At least one sign occurs in this product. So for exactly half of the $2^{r + 1}$ choices of the signs the product is $-1$: change one sign that occurs, and the product changes. By @prop:anpr-prescribed-symbols the primes of each choice have the share $\frac{1}{2^{r + 1}}$. The $2^r$ choices with the product $-1$ have the share $\frac12$ together.
:::

::: example ex:anpr-ten (The number 10)
Here $n = 2 \cdot 5$, and $\big( \frac{10}{p} \big) = 1$ for $p \equiv \pm 1, \pm 3, \pm 9, \pm 13 \pmod{40}$. These are 8 of the 16 units modulo 40. Up to $10^6$ there are $78\,496$ primes other than 2 and 5, and 10 is a square modulo $39\,223$ of them. Half would be $39\,248$. The squares are a little behind, as in a race.
:::

For part 1 it is enough to find infinitely many primes with one pattern of signs, and @thm:anpr-dirichlet gives them. The corollary is a first example of a principle that returns often: a statement about one integer follows from statements modulo the primes.

::: example ex:anpr-root (A polynomial with roots modulo every prime)
For $f(X) = X^2 - n$ the corollary says: if $f$ has a root modulo every prime, then it has a root in $\mathbb{Z}$. For products this is false. The polynomial $(X^2 + 1)(X^2 - 2)(X^2 + 2)$ has a root modulo every prime, because one of the symbols of $-1$, $2$ and $-2$ is $1$ (their product is $\big( \frac{4}{p} \big) = 1$ for odd $p$). But it has no real root except $\pm \sqrt 2$, so it has no rational root. @exr:anpr-local-root asks for the details.
:::

## A larger theorem

Take any polynomial $f$ with integer coefficients, for example $X^3 - 2$, and ask for how many primes it splits into linear factors modulo $p$. For $X^2 - n$ the answer depends on the class of $p$ modulo $4n$. For $X^3 - 2$ no modulus $q$ decides it. The theorem of Chebotarev answers the question for every $f$ with the Galois group of $f$, and Dirichlet's theorem is the case of the polynomial $X^q - 1$. The volume A5 proves it.

::: check chk:anpr-uses
1. Find the least prime $p$ with $\big( \frac{-1}{p} \big) = 1$, $\big( \frac 2p \big) = -1$ and $\big( \frac 3p \big) = -1$.
2. For which share of the primes is $-3$ a square modulo $p$? Which classes are they?
3. Why does part 2 of @cor:anpr-squares need @thm:anpr-prime-number, and not only @thm:anpr-dirichlet?
:::
