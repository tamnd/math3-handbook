---
title: Solutions
---

## Check yourself

::: answer chk:bwd-opening
1. $t = 5$ and $t = 4$.
2. It returns $y$ if $y$ is a codeword, and reports a failure otherwise.
3. For the binary Hamming codes. They are perfect, so the balls of radius 1 cover all words.
:::

::: answer chk:bwd-welch
1. Then $w = 0$ and $t = 2$, so there are $7^2 = 49$ solutions.
2. $E = 1$, and $N$ is a polynomial of degree less than $k$ with $N(\alpha_i) = y_i$. It exists only if $y$ is a codeword.
3. The $n - w$ correct points must be $n - w$ different roots of $P$.
:::

::: answer chk:bwd-syndromes
1. $e = 0$. For $S = 0$ we have $\Omega \equiv 0$, so $\Omega = 0$ since its degree is less than $2t$. By @eq:bwd-omega-value this needs $w = 0$.
2. $\Lambda = 1 - 2x = 1 + 5x$ and $\Omega = Y_1 X_1 = 8 = 1$. The syndromes $4 \cdot 2^j$ give $S = 1 + 2x + 4x^2 + x^3$.
3. Yes. The congruence stays true, $\deg(x\Lambda) = w + 1 \le t$, and $\deg(x\Omega) \le w < t$.
:::

::: answer chk:bwd-pgz
1. $w = t$, since $H_t$ is singular for $w < t$.
2. $H_2$ has the rows $(1, 2)$ and $(2, 4)$, so it is singular. $H_1 = (1)$ is invertible, so $w = 1$. Then $\Lambda_1 = -2$, so $X_1 = 2$ and $\Omega = 1$. Forney's formula gives $Y_1 = -1/(-2) = 4$.
3. $X_l^{-1}$ is a simple zero of $\Lambda$, and the derivative is not 0 at a simple zero.
:::

::: answer chk:bwd-sugiyama
1. The stop is at $r_4$, and $\deg t_4 = 10 - \deg r_3 = 3$. So there are 3 errors.
2. The next polynomial $t_{i+1}$ has the degree $2t - \deg r_i > t$. So it is not in a solution of the key equation.
:::

::: answer chk:bwd-massey
1. Both have $L = 1$. The registers are $C = 1 + x$ for $1, 1, 1, 1$, and $C = 1$ for $1, 0, 0, 0$.
2. $20 + 1 - 7 = 14$.
3. $2w$. Any $2w$ consecutive syndromes have complexity $w$, and by @prop:bwd-lc-determined only one register of this length generates them. The receiver does not know $w$, so it reads all $2t$.
:::

::: answer chk:bwd-erasures
1. From $2e + 10 \le 32$ we get 11 errors.
2. $t = 2$, so 2 errors and 4 syndromes.
3. The number $s$ changes the length, so that $n - s \ge k$ is needed. The number $e$ is compared with the unique decoding radius $\lfloor (n - s - k)/2 \rfloor$ of the shorter code.
:::

## Exercises

::: solution exr:bwd-hand
Here $E = x + a$. The six linear equations have the one solution $E = x + 5 = x - 2$ and $N = x^2 + 3 = (x + 2)(x - 2)$. So $f = x + 2$, and the point 2 is wrong. This is the third letter: it should be 4, not 1.

For $t = 2$ we have $w = 1$. By @prop:bwd-welch-locator the solutions are $E = (x - 2)(x - a)$ and $N = (x + 2)E$ for the 7 elements $a$ of $\mathbb{F}_7$.
:::

::: solution exr:bwd-lc-one
For $L \le 3$ the equation for $j = 3$ says $1 = 0$. For $L = 4$ there is no equation, so all $q^4$ registers of length 4 work. For $0, 0, 0, 1, 0$ the complexity is at least 4. With length 4 the only equation is $s_4 + c_1 s_3 = c_1 = 0$, so it is 4.
:::

::: solution exr:bwd-one-error
From $S_1 = Y_1 X_1$ and $S_2 = Y_1 X_1^2$ we get $X_1 = S_2/S_1$ and $Y_1 = S_1^2/S_2$. Here $\Lambda' = -X_1$ and $\Omega = Y_1 X_1$, so $-\Omega/\Lambda' = Y_1$. In the example $X_1 = 2$ and $Y_1 = 1/2 = 4$.
:::

::: solution exr:bwd-homogeneous
1. Now there are $t + 1$ unknowns in $E$ and $t + k$ in $N$. Together these are $2t + k + 1 = n + 1$ unknowns in $n$ homogeneous linear equations, so there is a nonzero solution.
2. The polynomial $P = N - fE$ has degree less than $t + k$ and at least $n - w \ge t + k$ roots. So $N = fE$. If $E = 0$, then $N = 0$ too.
:::

::: solution exr:bwd-too-many
Here $t = 1$ and $\deg N \le 1$. For $y_i = \alpha_i$ a solution $E = x + a$ makes $x(x + a) - N$ a polynomial of degree 2 with the three roots 1, 2, 3. This is impossible. For $y_i = \alpha_i^{-1}$ the pair $E = x$, $N = 1$ is a solution.

The codewords are the constant words. In both words the three letters are different, so each codeword has at least two errors. The theorem allows only one.
:::

::: solution exr:bwd-start
We have $S_j = \sum_l Y_l X_l^{b+j-1} = \sum_l Y'_l X_l^j$ with $Y'_l = Y_l X_l^{b-1} \ne 0$. So @thm:bwd-key-equation holds with the same $\Lambda$, and with $Y'_l$ in place of $Y_l$ in $\Omega$. Forney's formula gives $Y'_l$, and $Y_l = X_l^{1-b} Y'_l$.
:::

::: solution exr:bwd-two-errors
For two errors $S_1 = X_1 + X_2 \ne 0$, since $X_1 \ne X_2$. In characteristic 2,
$$ S_1^3 = X_1^3 + X_2^3 + X_1 X_2 (X_1 + X_2) = S_3 + X_1 X_2 S_1 . $$
So $X_1 X_2 = S_3/S_1 + S_1^2$, and $\Lambda = 1 + (X_1 + X_2) x + X_1 X_2 x^2$. For one error $S_1 = X_1 \ne 0$ and $S_3 = S_1^3$, so the last coefficient is 0, and $\Lambda = 1 + X_1 x$. So the receiver tests if $S_3 = S_1^3$.
:::

::: solution exr:bwd-transform
The recurrence is $S_j = -5 S_{j-2} = 2 S_{j-2}$. So $S_5 = 4$ and $S_6 = 4 = S_0$. Since $n = 6 = -1$ in $\mathbb{F}_7$, the inverse transform is $e_i = -\sum_{j=0}^{5} S_j 3^{-ij}$ with $(S_0, \dots, S_5) = (4, 1, 1, 2, 2, 4)$. For instance $3^{-1} = 5$ and
$$ e_1 = -(4 + 1 \cdot 5 + 1 \cdot 4 + 2 \cdot 6 + 2 \cdot 2 + 4 \cdot 3) = -41 = 1 . $$
The result is $e = (0, 1, 0, 0, 3, 0)$, as in @ex:bwd-key.
:::

::: solution exr:bwd-erasures-sharp
Take two codewords $c$ and $c'$ at the distance $d = n - k + 1 \le 2e + s$. Erase $s$ positions, and among them as many as possible where $c$ and $c'$ differ. At most $2e$ positions with $c_i \ne c'_i$ are left. Let $y$ agree with $c$ on at most $e$ of them and with $c'$ on the others, also at most $e$. Where $c_i = c'_i$, let $y_i = c_i$. Then $y$ can come from $c$ and from $c'$, and a decoder returns at most one of them.
:::

::: solution exr:bwd-lean
```lean
import Mathlib.Algebra.Polynomial.FieldDivision

open Polynomial

theorem bezout {F : Type*} [Field F] [DecidableEq F] (a b : F[X]) :
    ∃ s t : F[X], a * s + b * t = EuclideanDomain.gcd a b :=
  ⟨_, _, (EuclideanDomain.gcd_eq_gcd_ab a b).symm⟩
```

The statement is about the last row. A decoder stops earlier, at the first $r_i$ of degree less than $t$, and it needs the degree of $t_i$ there.
:::

::: solution exr:bwd-rank
By the proof of @thm:bwd-pgz the rank of $H_\nu$ is at most $w$. The first $w$ rows and columns of $H_\nu$ form $H_w$, which is invertible, so the rank is at least $w$. For $w = 0$ the matrix is 0.

Over $\mathbb{F}_7$ take $X_1 = 1$, $Y_1 = 1$, $X_2 = 3$, $Y_2 = 2$. Then $S_1 = 1 + 6 = 0$, so $H_1$ is singular, but $w = 2$.
:::

::: solution exr:bwd-euclid-points
We have $\deg r_0 = n \ge t + k$, so $i \ge 1$ and $\deg r_{i-1} \ge t + k$. By @prop:ffc-euclid-degrees $\deg t_i = n - \deg r_{i-1} \le t$, and $t_i \ne 0$. From $r_i = s_i P + t_i R$ we get $r_i(\alpha_j) = y_j t_i(\alpha_j)$ for all $j$. So $r_i - f t_i$ has degree less than $t + k$, and it is zero at the $n - w \ge t + k$ correct points. So $r_i = f t_i$.

Interpolation and Euclid's algorithm both take $O(n^2)$ operations, and so do the products for $P$.
:::

::: solution exr:bwd-erasure-locator
1. All wrong letters of $y$ lie at the $e + s$ locations of the errors and the erasures. Take $\Omega$ as in @def:bwd-error-evaluator over all these locations. The value at an erased position may be 0. As in the proof of @thm:bwd-key-equation, $\Lambda \Gamma S \equiv \Omega$, and $\deg \Omega < e + s$. If $X_l$ is the location of an error, then $\Omega(X_l^{-1}) = Y_l X_l \prod (1 - X X_l^{-1}) \ne 0$, where $X$ runs through the other locations.
2. We have $A\Omega \equiv A\Lambda T \equiv \Lambda B \pmod{x^{2t}}$. Since $e \le u$, both sides have degree less than $e + u + s \le 2u + s \le 2t$. So $A\Omega = \Lambda B$. By part 1 $\Lambda$ and $\Omega$ are coprime, so $A = h\Lambda$ and $B = h\Omega$.
:::

::: solution exr:bwd-count
Take a sequence of length $M$ with complexity $L$, and add a term. For one value of the new term the register does not fail, and $L$ stays. For the other $q - 1$ values the new complexity is $\max(L, M + 1 - L)$, by the proof of @thm:bwd-massey. So for $1 \le L \le M + 1$, with $A_M(M + 1) = 0$:

- for $2L \le M$ we have $A_{M+1}(L) = A_M(L)$;
- for $2L = M + 1$ we have $A_{M+1}(L) = q A_M(L)$;
- for $2L \ge M + 2$ we have $A_{M+1}(L) = q A_M(L) + (q - 1) A_M(M + 1 - L)$.

For $M = 1$ the formula is right: $A_1(0) = 1$ and $A_1(1) = q - 1$. Suppose that it holds for $M$. In the first case the minimum is $2L - 1$ for $M$ and for $M + 1$. In the second case it is $M - 1$ for $M$, and $M = 2L - 1$ for $M + 1$. In the third case let first $L \le M$. Both $A_M(L)$ and $A_M(M + 1 - L)$ are known, and the sum is
$$ (q - 1) q^{2M - 2L + 1} + (q - 1)^2 q^{2M - 2L + 1} = (q - 1) q^{2(M+1) - 2L} . $$
For $L = M + 1$ the sum is $(q - 1) A_M(0) = q - 1$. The number $A_{M+1}(0)$ is 1.
:::

::: solution exr:bwd-compute
`TestDecoders` does this for $\operatorname{RS}_{256}[255, 223]$. With 16 errors all 1000 words are decoded correctly. With 17 errors all 1000 words give a failure, and the four decoders agree. By @ex:bwd-balls a random word lies in a ball with probability $2.6 \cdot 10^{-14}$, so a wrong codeword is not expected in 1000 trials.

`TestSmallCodes` does it for $\operatorname{RS}_{16}[15, 11]$. With 2 errors all words are right. With 3 errors 300 of the 1000 words give a wrong codeword and 700 a failure. This is of the same size as the quotient $0.364$.
:::

::: hint exr:bwd-paper
For part 1 use the proof of @thm:bwd-massey: $B$ has the length $L_B = j' + 1 - L$, and $m = M - j'$ at the end. For part 2 suppose that the rows are dependent, and let $j_0$ be the last row in the dependence. Then a register of length $j_0 - L$ generates $s_0, \dots, s_{j_0 - 1}$. Compare with @prop:bwd-massey-length. For part 3 read the title of the paper: it names both subjects.
:::
