---
title: Self-dual codes and Gleason's theorem
---

In this section $C$ is a binary self-dual code of length $n$, and all its weights are divisible by 4. Examples are $\mathcal{G}_{24}$, the extended Hamming code $[8, 4, 4]$ with $x^8 + 14x^4y^4 + y^8$, and the extended quadratic residue codes of length $p + 1$ for a prime $p \equiv 7 \pmod 8$ (@exr:cycc-qr-self-dual). By @thm:lcod-dual-dimension $n$ is even and $|C| = 2^{n/2}$.

::: proposition prop:macw-invariant (Two substitutions) {lean="none: the order 192 of the group of substitutions needs a list of its elements over the complex numbers; the proof is long"}
The weight enumerator $W_C(x, y)$ does not change under the substitutions
$$ \sigma \colon (x, y) \mapsto \Bigl( \frac{x + y}{\sqrt 2}, \frac{x - y}{\sqrt 2} \Bigr) , \qquad \tau \colon (x, y) \mapsto (x, iy) , $$ {#eq:macw-substitutions}
where $i^2 = -1$. They generate a group $G$ of 192 linear substitutions.
:::

::: proof
The identity gives $W_C(x, y) = 2^{-n/2} W_C(x + y, x - y)$. Since $W_C$ is homogeneous of degree $n$, this is the statement for $\sigma$. For $\tau$ use $i^4 = 1$.

To count $G$, look at the action on $z = x/y$. It sends $z$ to $(z + 1)/(z - 1)$ and to $-iz$. Both maps permute the six values $0, \infty, 1, -1, i, -i$, and they permute the three pairs $\{0, \infty\}$, $\{1, -1\}$, $\{i, -i\}$. A map $z \mapsto (az + b)/(cz + d)$ is determined by the images of $\infty$, 0 and 1. For $\infty$ there are 6 choices, then 0 goes to the partner, and 4 choices remain for 1. So at most 24 maps occur. The maps join all six values into one orbit, and the four powers of $z \mapsto -iz$ fix $\infty$. By @thm:pol-orbit-stabilizer there are at least $6 \cdot 4 = 24$ maps.

Two elements of $G$ give the same map exactly when they differ by a scalar factor $c$. The determinants of $\sigma$ and $\tau$ are $-1$ and $i$. So a scalar in $G$ has $(c^2)^4 = 1$, that is $c^8 = 1$. The product of the matrices of $\sigma, \tau, \sigma, \tau, \sigma, \tau$ is
$$ \left( \frac{1}{\sqrt 2} \begin{pmatrix} 1 & 1 \\ 1 & -1 \end{pmatrix} \begin{pmatrix} 1 & 0 \\ 0 & i \end{pmatrix} \right)^{3} = \zeta I , \qquad \zeta = \frac{1 + i}{\sqrt 2} = e^{2\pi i/8} . $$ {#eq:macw-zeta}
So all 8 scalars occur, and $|G| = 24 \cdot 8 = 192$.
:::

::: proposition prop:macw-doubly-even-length (The length is divisible by 8) {lean="none: rests on prop:macw-invariant"}
A binary self-dual code whose weights are all divisible by 4 has a length divisible by 8.
:::

::: proof
By @prop:macw-invariant and @eq:macw-zeta, $W_C(x, y) = W_C(\zeta x, \zeta y) = \zeta^n W_C(x, y)$. Since $W_C \ne 0$, $\zeta^n = 1$, and 8 divides $n$.
:::

The next theorem describes the polynomials that are invariant under $G$. We state it without proof.

::: theorem thm:macw-gleason (Gleason's theorem) {lean="none: the ring of the invariants of this group is not in Mathlib; the proof is long"}
Let $\varphi = x^8 + 14x^4y^4 + y^8$ and $\xi = x^4y^4(x^4 - y^4)^4$. Let $C$ be a binary self-dual code of length $n$ whose weights are all divisible by 4. Then there are unique integers $c_0, \dots, c_m$ with $m = \lfloor n/24 \rfloor$, $c_0 = 1$ and
$$ W_C(x, y) = \sum_{j=0}^{m} c_j \, \varphi^{n/8 - 3j} \, \xi^j . $$ {#eq:macw-gleason}
:::

This is **Gleason's theorem on weight enumerators** [@gleason1971]. The hard part is that numbers $c_j$ exist. One proof counts the invariant polynomials of each degree with Molien's formula, and finds that the products of powers of $\varphi$ and $\xi$ are enough [@rainssloane2002]. The rest is short: the lowest power of $y$ in $\varphi^{n/8-3j} \xi^j$ is $y^{4j}$, with the coefficient 1. So $A_0, A_4, \dots, A_{4m}$ determine $c_0, \dots, c_m$ one after the other, as integers.

::: example ex:macw-golay (The extended Golay code)
For $n = 24$ the theorem gives $W = \varphi^3 + c_1 \xi$. The coefficient of $x^{20}y^4$ is $42 + c_1$, and $\mathcal{G}_{24}$ has no word of weight 4. So $W = \varphi^3 - 42\xi$ (@fig:macw-golay). For $y^8$ this gives $591 + 168 = 759$, and for $y^{12}$ it gives $2828 - 252 = 2576$, as in @prop:macw-golay-weights.
:::

::: figure fig:macw-golay {fig=d5-macw-golay width=1}
The coefficients of $\varphi^3$, of $-42\xi$ and of their sum, the weight enumerator of $\mathcal{G}_{24}$. They cancel at the weights 4 and 20. The three plots have different scales.
:::

## The minimum distance

::: theorem thm:macw-mallows-sloane (Bound of Mallows and Sloane) {lean="none: rests on thm:macw-gleason"}
Let $C$ be a binary self-dual code of length $n$ whose weights are all divisible by 4. Its minimum distance satisfies
$$ d \le 4 \Bigl\lfloor \frac{n}{24} \Bigr\rfloor + 4 . $$ {#eq:macw-mallows}
:::

::: proof
Let $N = n/8 = 3m + v$ with $v \in \{0, 1, 2\}$, so $m = \lfloor n/24 \rfloor$. Suppose $d > 4m + 4$. Then $d \ge 4m + 8$. Put $x = 1$ and $y^4 = z$, and let $f = 1 + 14z + z^2$ and $h = z(1 - z)^4/f^3$. By @thm:macw-gleason $W_C = f^N \sum_{j \le m} c_j h^j$, and $W_C = 1 + O(z^{m+2})$ by our assumption. Here $O(z^r)$ is a power series with no term below $z^r$. So $f^{-N} = \sum_{j \le m} c_j h^j + O(z^{m+2})$. The series $h$ begins with $z$, so every power series in $z$ is a power series in $h$, and $O(z^{m+2})$ becomes $O(h^{m+2})$. So the coefficient of $h^{m+1}$ in $f^{-N}$ is 0.

We compute this coefficient. We have $z = h \, \phi(z)$ with $\phi(z) = f^3 (1 - z)^{-4}$. By @thm:lgi-lagrange-powers, applied to each power of $z$ in a power series $F(z)$, the coefficient of $h^r$ in $F$ is $\frac{1}{r} [z^{r-1}] F'(z) \phi(z)^r$ for $r \ge 1$. Take $F = f^{-N}$ and $r = m + 1$. Since $f' = 14 + 2z$ and $-N - 1 + 3(m + 1) = 2 - v$, the coefficient is
$$ -\frac{N}{m + 1} \, [z^m] \, (14 + 2z) \, f^{2-v} \, (1 - z)^{-4m-4} . $$ {#eq:macw-extremal-count}
All coefficients of the three factors are nonnegative, since $2 - v \ge 0$. The product of the constant terms of the first two with the coefficient of $z^m$ in the third is positive. So the number is negative, a contradiction.
:::

If $d = 4m + 4$, the code is called extremal. The same computation with the term $A_{4m+4} z^{m+1}$ in $W_C$ shows that $A_{4m+4}$ is then the number @eq:macw-extremal-count without its sign. For $n = 24$ it is $\frac{3}{2} \cdot 506 = 759$. The extended quadratic residue code of length 48 has $d = 12$, so it is extremal, with 17296 words of weight 12.

Extremal codes exist for all lengths up to 64 that are divisible by 8 [@rainssloane2002]. For $n = 72$ the bound is 16 (@fig:macw-mallows). It is not known if a code with $d = 16$ exists, and a preprint of December 2026 still calls this question open [@baekkim2026].

::: figure fig:macw-mallows {fig=d5-macw-mallows width=0.9}
The bound @eq:macw-mallows and the largest known minimum distance, for the lengths $8, 16, \dots, 72$. They agree up to $n = 64$.
:::

::: check chk:macw-gleason
1. The $[8, 4, 4]$ code has $W = \varphi$. A self-dual code of length 16 whose weights are all divisible by 4 has which weight enumerator?
2. A binary self-dual code of length 32 has only weights divisible by 4. How large can $d$ be, by @thm:macw-mallows-sloane?
3. The code $\{00, 11\}$ is self-dual. Which of the two substitutions changes its weight enumerator?
:::
