---
title: Exercises
---

::: exercise exr:bsdm-traces-37 {level=1}
Let $E$ be $y^2 + y = x^3 - x$. Count the points of $E$ over $\mathbb{F}_2$, $\mathbb{F}_3$ and $\mathbb{F}_5$, and find $a_2$, $a_3$, $a_5$ and the factors $N_p/p$ of @eq:bsdm-partial-product.
:::

::: exercise exr:bsdm-conductor-32 {level=1}
Let $E$ be $y^2 = x^3 - x$. (a) Find $\Delta$ and $c_4$, and show that 2 is the only bad prime. (b) Explain why the equation is minimal at 2. (c) Show that the reduction at 2 is additive, so $E$ is not semistable. (d) The conductor is $32$, by Tate's algorithm [@cremona1997]. Which part of @def:bsdm-conductor does this use?
:::

::: exercise exr:bsdm-frey-odd {level=1}
Take the toy values $A = 3$, $B = 5$ of @fig:bsdm-frey, so $C = 8$, and the curve $y^2 = x(x - 3)(x + 5)$. Find $\Delta$ and $c_4$. Show that the reduction at 3 and at 5 is multiplicative, as in part (b) of @prop:bsdm-frey-discriminant.
:::

::: exercise exr:bsdm-lean-flt-four {level=1 lean=true}
Mathlib proves `FermatLastTheoremFor 4` as `fermatLastTheoremFour`. Use it to prove in Lean that $a^4 + b^4 \ne c^4$ for nonzero natural numbers $a$, $b$, $c$, and then for nonzero integers. Which part of the proof of @thm:bsdm-flt does this cover?
:::

::: exercise exr:bsdm-gamma0-cosets {level=1}
(a) Show that $\Gamma_0(2)$ has index 3 in $\mathrm{SL}_2(\mathbb{Z})$, with the coset representatives $I$, $S$ and $ST$. (b) Find the representative $I$ or $ST^j$, $-5 \le j \le 5$, whose $\Gamma_0(11)$-coset contains $\begin{pmatrix} 1 & 0 \\ 4 & 1 \end{pmatrix}$.
:::

::: exercise exr:bsdm-parity {level=1}
Let $w(E) = -1$. Put $s = 1$ in @eq:bsdm-functional-equation and deduce $L(E, 1) = 0$. What does the weak form then predict about $E(\mathbb{Q})$?
:::

::: exercise exr:bsdm-local-37 {level=2}
For 37a the reduction at 37 is nonsplit multiplicative. (a) Show that the local factor at 37 is $(1 + 37^{-s})^{-1}$, and that $a_{37^k} = (-1)^k$. (b) Find $a_{74}$ and $a_{111}$. (c) Show that the reduction of $y^2 + y = x^3 - x$ at 37 has exactly 39 points over $\mathbb{F}_{37}$, counting the node, without listing them.
:::

::: exercise exr:bsdm-level-eleven-ten {level=2}
(a) Expand $q(1 - q)^2(1 - q^2)^2 \cdots (1 - q^{10})^2$ up to $q^{10}$, where the factors $(1 - q^{11n})^2$ do not matter. Check that the coefficients are $1, -2, -1, 2, 1, 2, -2, 0, -2, -2$. (b) For 11a3, take $a_2 = -2$, $a_3 = -1$, $a_5 = 1$ and $a_7 = -2$, and build $a_n$ for $n \le 10$ by @prop:bsdm-local-factor. Compare.
:::

::: exercise exr:bsdm-frey-disc {level=2}
For $y^2 = x^3 + (B - A)x^2 - ABx$, compute $b_2$, $b_4$, $b_6$ and $b_8$, and then $\Delta = -b_2^2b_8 - 8b_4^3 - 27b_6^2 + 9b_2b_4b_6$. Show that $\Delta = 16A^2B^2(A + B)^2$ without using the roots, and deduce $\Delta = 16(abc)^{2p}$ for a Frey curve.
:::

::: exercise exr:bsdm-root-number-six {level=2}
Let $E_6$ be $y^2 = x^3 - 36x$, the curve of the congruent number 6, with conductor $N = 576$. (a) Check that $P = (-3, 9)$ lies on $E_6$, and that $x(2P) = 25/4$. Deduce from Chapter 3 that $P$ has infinite order. (b) The rank of $E_6(\mathbb{Q})$ is 1 [@cremona1997]. What root number do the weak form and @eq:bsdm-parity predict? (c) The program finds $w = -1$ and $L'(E_6, 1) = 1.902460049018$. Is this consistent with (b) and with the rule of @thm:cnum-parity for $n \equiv 6 \pmod 8$?
:::

::: exercise exr:bsdm-compute {level=2 compute=true}
Use `Partial` of `examples/T4/lseries` to compute $P_E(X)$ for 11a3, 37a, 389a and 5077a at the 61 bounds $X = 10^{3 + k/20}$, $0 \le k \le 60$. Fit a line to the points $(\log\log X, \log P_E(X))$ by least squares, and compare the slopes with the ranks. Repeat the fit on the 9 bounds $X = 10^{k/4}$, $4 \le k \le 12$. Which range gives slopes closer to the ranks?
:::

::: exercise exr:bsdm-l-eleven {level=2}
For 11a3, use @eq:bsdm-l-one with $w = 1$ and $e^{-2\pi/\sqrt{11}} = 0.1504008$ to compute $L(E, 1)$ from the terms $n \le 7$. Compare the partial sums with $\Omega_E/25 = 0.2538418609$. How many terms give six decimal places?
:::

::: exercise exr:bsdm-convergence-product {level=3}
Give a second proof that the Euler product of @eq:bsdm-l-function converges for $\operatorname{Re} s > 3/2$. (a) Let $x_p$ be complex numbers, one for each prime, with $\sum_p |x_p| < \infty$ and $x_p \ne -1$. Show that $\prod_{p \le X}(1 + x_p)$ converges to a nonzero limit as $X \to \infty$. (b) Write the local factor at $p$ as $1 + x_p(s)$, and show that $|x_p(s)| \le 8p^{1/2 - \sigma}$ for $\sigma = \operatorname{Re} s > 3/2$. (c) Deduce that $L(E, s) \ne 0$ for $\operatorname{Re} s > 3/2$.
:::

::: exercise exr:bsdm-frey-two {level=3}
Prove part (c) of @prop:bsdm-frey-discriminant. (a) Put $x = 4X$ and $y = 8Y + 4X$ in @eq:bsdm-frey, and show that it becomes
$$ Y^2 + XY = X^3 + \frac{B - A - 1}{4}X^2 - \frac{AB}{16}X , $$
with integer coefficients when $A \equiv 3 \pmod 4$ and $32 \mid B$. (b) Show that the new equation has $\Delta' = (abc)^{2p}/2^8$ and $c_4' = A^2 + AB + B^2$. (c) Deduce that the reduction at 2 is multiplicative, and that the conductor is $\prod_{q \mid abc} q$.
:::

::: exercise exr:bsdm-local-factor-roots {level=3}
Give a second proof of the bound in @prop:bsdm-local-factor. Let $p$ be a good prime and write $1 - a_pT + pT^2 = (1 - \alpha T)(1 - \beta T)$. (a) Show that $\alpha$ and $\beta$ are complex conjugates with $|\alpha| = |\beta| = \sqrt{p}$. (b) Show that $a_{p^k} = \sum_{i + j = k}\alpha^i\beta^j$, and deduce $|a_{p^k}| \le (k + 1)p^{k/2}$. (c) Show that $a_{p^k} = (\alpha^{k + 1} - \beta^{k + 1})/(\alpha - \beta)$, and relate it to the formula with $\sin((k + 1)\theta)$.
:::

::: exercise exr:bsdm-deduce-flt {level=3}
Complete the reduction steps in the proof of @thm:bsdm-flt. (a) Show that a solution of $x^p + y^p = z^p$ in positive integers gives one with $\gcd(x, y, z) = 1$, and that its terms are then pairwise coprime with exactly one even. (b) Using that $p$ is odd, find a permutation of $(x, y, -z)$ and a common sign that give a normalized solution $(a, b, c)$. (c) Check that @prop:bsdm-frey-discriminant uses no positivity of $a$, $b$, $c$. (d) Write out the chain of @fig:bsdm-proof-map, and name the cited result used at each step.
:::

::: exercise exr:bsdm-birch1965 {level=4 source=birch1965}
Birch and Swinnerton-Dyer worked with the curves $y^2 = x^3 - Dx$ [@birch1965]. (a) Let $p \equiv 3 \pmod 4$ with $p \nmid 2D$. Show that $N_p = p + 1$, by pairing $x$ with $-x$. (b) Deduce that the factor of @eq:bsdm-partial-product at such $p$ is $1 + 1/p$ for every $D$, so that only the primes $p \equiv 1 \pmod 4$ tell these curves apart. (c) For $D = 1$ the program gives $L(E, 1) = 0.6555143886$ and $\Omega_E = 5.2441151086$. Compute $L(E, 1)/\Omega_E$. With $\#E(\mathbb{Q})_{\mathrm{tors}} = 4$ and $c_2 = 2$ [@cremona1997], which order of Ш does @eq:bsdm-strong predict?
:::

::: exercise exr:bsdm-frey1986 {level=4 source=frey1986}
Frey saw that his curves would have a discriminant too large for their conductor [@frey1986]. (a) Take $A = 3$, $B = 32$, $C = 35$, which satisfy the conditions of a normalized solution except that they are not $p$-th powers. Use @exr:bsdm-frey-two to find the minimal discriminant $\Delta'$ and the conductor $N$ of $y^2 = x(x - 3)(x + 32)$. Compute $\log|\Delta'|/\log N$. (b) For the Frey curve of a solution with $p \ge 5$, show that $\log|\Delta'|/\log N \ge 2p - 8\log 2/\log 6$. (c) Szpiro conjectured that $|\Delta| \le C_\varepsilon N^{6 + \varepsilon}$ for the minimal discriminant of every curve, with $C_\varepsilon$ depending only on $\varepsilon > 0$. Explain why solutions for infinitely many primes $p$ would contradict it.
:::

## Talk about it

1. The products of @fig:bsdm-opening do not converge, yet they predicted the conjecture. What do they measure?
2. @prop:bsdm-37-check matches ten digits. How much evidence is that, when Section 12.6 already covers rank 1?
3. Teach it: explain with @fig:bsdm-proof-map why a curve with discriminant $16(abc)^{2p}$ cannot exist, to a friend who knows only the statement of Fermat's last theorem.
4. Project: extend the search of @fig:bsdm-ranks to $|a_4|, |a_6| \le 400$ with `Survey`, and find which new classes of rank 2 appear below conductor 1000.
