---
title: Exercises
---

::: exercise exr:eccp-double {level=1}
Check by hand that $G = (2, 166)$ lies on the prime curve $y^2 = x^3 - 3x + 41$ over $\mathbb{F}_{1019}$. Then compute $2G$ with the tangent formula of @eq:glaw-short-add. Find the inverse of $2 \cdot 166$ modulo 1019 with the extended Euclidean algorithm, and check that the result $(974, 532)$ lies on the curve.
:::

::: exercise exr:eccp-edwards-identity {level=1}
Let $E_d$ be an Edwards curve as in @def:eccp-edwards. Use only @eq:eccp-edwards-add to show that $(0, 1) + P = P$ and $(x, y) + (-x, y) = (0, 1)$ for every point $P = (x, y)$ of $E_d$. Then show that $(0, -1)$ is the only point of order 2.
:::

::: exercise exr:eccp-degree-1021 {level=1}
Show that the embedding degree of the prime curve $y^2 = x^3 - 3x + 41$ over $\mathbb{F}_{1019}$ with respect to $n = 1021$ is 340, as @sec:eccp-mov says. Use $1019 \equiv -2 \pmod{1021}$, the factorization $1020 = 2^2 \cdot 3 \cdot 5 \cdot 17$, and repeated squaring. Which powers of $-2$ do you need to compute?
:::

::: exercise exr:eccp-invalid-count {level=2}
In @alg:eccp-invalid-curve the searches of step 3 cost fewer than $\ell_1 + \dots + \ell_r$ additions. (a) For the prime curve, with $n = 1021$, show that every set of distinct primes with product at least 1021 has sum at least 26, and find the set that reaches 26. (b) @ex:eccp-invalid-curve also uses a single point of order $1001 < 1021$. Explain why this point is enough to find $k$.
:::

::: exercise exr:eccp-montgomery-proof {level=2}
Prove part 2 of @prop:eccp-montgomery-form. Let $f(u) = u^3 + Au^2 + u$, and let $P = (u_1, v_1)$ and $Q = (u_2, v_2)$. (a) Show that $u(P \pm Q) = (S \mp 2Bv_1v_2)/(u_1 - u_2)^2$ with $S = f(u_1) + f(u_2) - (A + u_1 + u_2)(u_1 - u_2)^2$. (b) Show that $S = (u_1 + u_2)(u_1u_2 + 1) + 2Au_1u_2$ and $S^2 - 4f(u_1)f(u_2) = (u_1 - u_2)^2(u_1u_2 - 1)^2$, and deduce @eq:eccp-xadd. (c) Prove the formula for $u(2P)$. (d) Check both formulas with the numbers of @fig:eccp-ladder.
:::

::: exercise exr:eccp-supersingular-proof {level=2}
Prove @prop:eccp-supersingular-degree. Use the Hasse bound (@thm:ecff-hasse) to show that the trace is 0. Then show that a prime $n > 2$ with $n \mid p + 1$ is not $p$, does not divide $p - 1$, and divides $p^2 - 1$.
:::

::: exercise exr:eccp-ddh-pairing {level=2}
Let $\langle P \rangle$ have prime order $n$, with a modified pairing $\hat{e}$ for which $\hat{e}(P, P)$ has order $n$. Write out the distinguisher $\mathcal{D}$ that returns 1 when @eq:eccp-ddh-test holds. Compute its probability of output 1 on a Diffie-Hellman triple and on a random triple, as in @def:dlgc-ddh, and show that its advantage is $1 - 1/n$. How many pairings does it compute?
:::

::: exercise exr:eccp-joux-proof {level=2}
Prove @prop:eccp-joux. For part 2, describe the algorithm for the bilinear problem, and explain why its input has exactly the law of the view of the eavesdropper.
:::

::: exercise exr:eccp-bf-malleable {level=2}
(a) Show that the scheme of @eq:eccp-bf is not secure in a game where the adversary may also ask for the decryption of every ciphertext other than $c^*$ under $id^*$. Give an adversary with advantage $\frac12$. (b) In @ex:eccp-ibe, which message does Bob read from $(U, \texttt{5439})$? (c) Show that the authority can decrypt every ciphertext $(U, V)$ for any name with its master key $s$ alone, without computing $d_{id}$ first.
:::

::: exercise exr:eccp-square-d {level=3}
Let $p > 3$ and let $d = c^2$ be a nonzero square in $\mathbb{F}_p$ with $d \ne 1$. (a) Let $(x_1, y_1) \in E_d(\mathbb{F}_p)$ with $x_1y_1 \ne 0$. Show that $(x_2, y_2) = (1/(cy_1), -1/(cx_1))$ lies on $E_d$ and that $dx_1x_2y_1y_2 = -1$, so the first denominator of @eq:eccp-edwards-add is 0. (b) Find a second point that makes the other denominator 0. (c) For $p = 1019$, $d = 4$ and $(x_1, y_1) = (2, 605)$, compute both points. (d) Where does the proof of part 1 of @thm:eccp-edwards-complete break down for this $d$?
:::

::: exercise exr:eccp-glv-proof {level=3}
Prove the first claim of part 3 of @prop:eccp-glv. Let $\Lambda$ be the lattice of @sec:eccp-endomorphisms, of index $n$ in $\mathbb{Z}^2$. (a) Let $v_1$ be a shortest nonzero vector of $\Lambda$, and $v_2$ a shortest vector of $\Lambda$ that is not a multiple of $v_1$. Show that $2\lvert v_1 \cdot v_2 \rvert \le \lvert v_1 \rvert^2$ and that $v_1, v_2$ is a basis of $\Lambda$. Deduce $\lvert v_1 \rvert \lvert v_2 \rvert \le 2n/\sqrt{3}$. (b) For $(a, b) \in \Lambda$, show that $n$ divides $a^2 - ab + b^2$, and deduce $\lvert v_1 \rvert^2 \ge 2n/3$. (c) Conclude that the rounding of @sec:eccp-endomorphisms gives $\lvert k_1 \rvert, \lvert k_2 \rvert \le \sqrt{2n}$.
:::

::: exercise exr:eccp-modified-pairing-proof {level=3}
Prove @prop:eccp-modified-pairing. (a) Show that $\phi$ maps $E(\mathbb{F}_{p^2})$ to itself, respects the group law, and satisfies $\phi(\phi(R)) = -R$. (b) Show that $\phi(P) \notin E(\mathbb{F}_p)$, that $n \ne p$ and that $n \nmid p - 1$, and deduce that $\phi$ is a distortion map for $P$. (c) Prove that $\hat{e}$ is bilinear and symmetric, that $\hat{e}(P, P)$ has order $n$, and that its values lie in $\mathbb{F}_{p^2}$.
:::

::: exercise exr:eccp-degree-count {level=3}
Let $p \ge 225$ be a prime. (a) Show that $n_{\min} = p + 1 - 2\sqrt{p}$ satisfies $n_{\min}^{k + 1} > p^k$ for $1 \le k \le 6$. Use $n_{\min} = (\sqrt{p} - 1)^2$ and Bernoulli's inequality. (b) Deduce that at most 20 primes $n \ne p$ in the Hasse interval have an embedding degree of at most 6. Show that the degree 1 gives none. (c) For $p = 1019$ the program factors $p^k - 1$ for $k \le 6$. The factors are, in turn, $2 \cdot 509$, $2^3 \cdot 3 \cdot 5 \cdot 17 \cdot 509$, $2 \cdot 7 \cdot 509 \cdot 148483$, $2^4 \cdot 3 \cdot 5 \cdot 13 \cdot 17 \cdot 509 \cdot 39937$, $2 \cdot 71 \cdot 509 \cdot 1301 \cdot 11683891$ and $2^3 \cdot 3^2 \cdot 5 \cdot 7 \cdot 17 \cdot 19 \cdot 509 \cdot 18199 \cdot 148483$. How many primes of the Hasse interval have degree at most 6? Compare with @fig:eccp-degrees.
:::

::: exercise exr:eccp-cgl-mirror {level=3}
Let $p \equiv 3 \pmod 4$ and $E_0 : y^2 = x^3 - x$, with walks as in @alg:eccp-cgl. (a) Show that the kernel of the walk of a string of length $s$ is a cyclic subgroup of order $2^s$ whose point of order 2 is $(1, 0)$ or $(-1, 0)$. (b) Show that $E_0[2^s]$ has exactly $2^{s - 1}$ cyclic subgroups of order $2^s$ with a given point of order 2. (c) Deduce that the walks of length $s$ give all $2^s$ such subgroups, each once. (d) Prove that for every string $w$ there is a string $w'$ of the same length with $H(0w) = H(1w')$.
:::

::: exercise exr:eccp-sidh-torsion {level=3}
Let $E$ be an elliptic curve over $\mathbb{F}_{p^2}$, let $\alpha : E \to E_A$ be a separable isogeny of degree $D$, and let $N$ be prime to $D$ and to $p$. Let $P_B, Q_B$ be a basis of $E[N]$. (a) Show that $\alpha$ is injective on $E[N]$, that $\alpha(P_B), \alpha(Q_B)$ is a basis of $E_A[N]$, and that these two points determine $\alpha$ on all of $E[N]$. (b) Show that $e_N(\alpha(P_B), \alpha(Q_B)) = e_N(P_B, Q_B)^D$. (c) Let $\alpha' : E \to E_A$ be an isogeny of degree $D$ that agrees with $\alpha$ on $E[N]$. Show that $\alpha' = \alpha$ if $N^2 > 4D$. (d) What does part (c) say about the public data of SIDH in @sec:eccp-isogenies, and what does it not say?
:::

::: exercise exr:eccp-fermat-quotient {level=4 source=smart1999}
The attack of @alg:eccp-smart moves a logarithm from a group of order $p$ into the additive group of $\mathbb{F}_p$. This exercise asks why the same idea fails for the group $\mathbb{F}_p^\times$. (a) For an integer $a$ prime to $p$, put $q(a) = (a^{p - 1} - 1)/p \bmod p$. Show that $q$ depends only on $a$ modulo $p^2$ and that $q(ab) \equiv q(a) + q(b) \pmod p$. (b) Show that $q(a + pc) \equiv q(a) - c/a \pmod p$. So $q$ does not define a map on $\mathbb{F}_p^\times$. (c) Explain the difference with @thm:eccp-anomalous. Show that $\psi_P$ does not depend on the choice of the lift of $\tilde{P}$ on a fixed lifted curve. Point to the step where the order $p$ of the group is used, and to the step for $\mathbb{F}_p^\times$ where the order $p - 1$ does not do the same. (d) Show that every homomorphism from $\mathbb{F}_p^\times$ to the additive group of $\mathbb{F}_p$ is 0.
:::

::: exercise exr:eccp-anomalous-compute {level=2 compute=true}
On the anomalous curve $y^2 = x^3 + 5x + 33$ over $\mathbb{F}_{1019}$, take $\tilde{P} = (2, 207)$ and $\tilde{Q} = (529, 515)$. With the type `Curve` of the package `curves` and the modulus $1019^2$, follow @ex:eccp-anomalous: lift both points with the same integers, compute $A$, $B$, $S = 1018P$ and $T = 1018Q$ modulo $1019^2$, then $\psi_P$, $\psi_Q$ and $k$. Check $k$ with `Mul`. Then explain why $\psi_P$ is not the value 364 of @ex:eccp-anomalous, although $\tilde{P}$ is the same point.
:::

::: exercise exr:eccp-lean {level=2 lean=true}
A group of prime order is cyclic, so every point $G \ne O$ of the prime curve generates its group. Prove it in Lean for a curve whose group of points has 1021 elements. Mathlib defines the points of an affine Weierstrass curve as `W.Point`, with an additive group structure. It also has `isAddCyclic_of_prime_card`, which needs the fact that 1021 is prime as an instance of `Fact (Nat.Prime 1021)`.

```lean
example {F : Type*} [Field F] [DecidableEq F] (W : WeierstrassCurve.Affine F)
    (h : Nat.card W.Point = 1021) : IsAddCyclic W.Point := by
  sorry
```
:::
