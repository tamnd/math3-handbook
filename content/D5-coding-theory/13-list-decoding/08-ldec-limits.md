---
title: Toward capacity
---

By @thm:ldec-capacity there are codes over large alphabets that allow a fraction of errors near $1 - R$. The Guruswami-Sudan algorithm reaches $1 - \sqrt{R}$. At $R = 1/4$ these are $0.75$ and $0.5$. This section states without proof what is known about the gap.

## Two better families

::: proposition prop:ldec-parvaresh-vardy (Parvaresh and Vardy, stated) {lean="none: the codes of Parvaresh and Vardy are not in Mathlib; the book gives no proof"}
For each integer $m \ge 1$ there are families of codes of rate $R$ over growing alphabets, for $0 < R < 1/m$, that are list decoded in polynomial time from every fraction of errors below
$$ 1 - (mR)^{m/(m+1)} . $$ {#eq:ldec-parvaresh-vardy}
:::

A codeword gives at each point the values of $m$ polynomials that depend on each other. For $m = 2$ the fraction is larger than $1 - \sqrt{R}$ only for $R < 1/16$. So these codes [@parvaresh2005] help at low rates.

Guruswami and Rudra change the Reed-Solomon code. Let $\gamma$ be a primitive element of $\mathbb{F}_q$, and let $m$ divide $n = q - 1$. The *folded* code with parameter $m$ has the same messages $f$ with $\deg f < k$. Its letters are the columns
$$ \bigl( f(\gamma^{jm}), f(\gamma^{jm+1}), \dots, f(\gamma^{jm+m-1}) \bigr) , \qquad 0 \le j < n/m , $$ {#eq:ldec-folded}
in the alphabet $\mathbb{F}_q^m$ (@fig:ldec-folded).

::: figure fig:ldec-folded {fig=d5-ldec-folded width=0.8}
Folding with $m = 4$ and $n = 16$ over $\mathbb{F}_{17}$. Four consecutive values become one letter. Four errors in one column are now one wrong letter.
:::

The rate does not change. A decoder can use that the values in one column are related: they are the values of $f(x), f(\gamma x), f(\gamma^2 x), \dots$ at one point.

::: proposition prop:ldec-folded (Guruswami and Rudra, stated) {lean="none: the theorem of Guruswami and Rudra on folded codes is not in Mathlib; the book gives no proof"}
Let $0 < R < 1$ and $\varepsilon > 0$. There is a family of folded Reed-Solomon codes of rate at least $R$ with list decoding from a fraction $1 - R - \varepsilon$ of errors. The time, the size of the list and the size of the alphabet are polynomial in the length.
:::

The degrees of these polynomials grow when $\varepsilon$ becomes small [@guruswamirudra2008]. The volume P19 (Modern Coding Theory) treats these codes.

## Reed-Solomon codes themselves

Are Reed-Solomon codes better than $1 - \sqrt{R}$? It depends on the points $\alpha_i$. Take all $n = 2^h$ points of $\mathbb{F}_{2^h}$ and the dimension $k = n^{1 - \varepsilon}$, so that the rate $R$ tends to 0. Then, for infinitely many $n$ and some $y$, the list of codewords that agree with $y$ in at least $n R^{1/2 + \varepsilon}$ places is longer than every polynomial in $n$ [@kumarronzewi2026]. The Johnson radius corresponds to $n R^{1/2}$ places. For random points in a field whose size is linear in $n$, the code reaches the capacity with high probability [@alrabiah2025]. This result bounds the lists and gives no algorithm. A preprint of 2026 gives a polynomial-time algorithm that comes near the capacity over prime fields, for every constant rate and all choices of the points [@brakensiek2026].

## Other uses of lists

- *Soft information.* A receiver often knows how sure each letter is. Koetter and Vardy give several points $(\alpha_i, \beta)$ to one position, with multiplicities that grow with the probability of $\beta$ [@koettervardy2003]. The proof of @thm:ldec-multiplicity stays the same: the sum of the multiplicities on the curve $y = f(x)$ must exceed $D$.
- *List recovery.* Let each position have a short list of possible letters, for example from an inner decoder (Section 7.6). With $N$ points $(\alpha_i, \beta)$ in total, replace $n$ by $N$ in the count of the equations. Then @alg:ldec-gs finds all $f$ that pass through $t > \sqrt{N(k - 1)}$ of the points, if $r$ is large enough. D16 (Pseudorandomness) uses this to build extractors.
- *Hadamard codes.* The code $\operatorname{RM}(1, m)$ has relative distance $1/2$, and $J_2(1/2) = 1/2$. The algorithm of Goldreich and Levin lists all codewords within a fraction $1/2 - \varepsilon$ of errors (Section 9.7) [@goldreichlevin1989].

## What we did not cover

We left out fast interpolation, general factoring in two variables, list decoding of algebraic geometry codes, and lower bounds for the size of lists.

For binary codes a question stays open. By @thm:ldec-capacity, codes of rate near $1 - h(\rho)$ with short lists exist. No explicit family with an efficient list decoder is known that reaches this capacity [@kumarronzewi2026].

::: check chk:ldec-limits
1. For $R = 1/64$, compare the fractions of errors: unique decoding, Guruswami-Sudan, and @eq:ldec-parvaresh-vardy with $m = 2$.
2. In @fig:ldec-folded, which wrong letters of the folded code come from errors at the positions 0, 1, 2 and 3? And from errors at 0, 4, 8 and 12?
3. Each of 32 positions has two possible letters, so $N = 64$. Let $k = 4$ and let $r$ be large. Through how many of the 64 points must $f$ pass?
:::
