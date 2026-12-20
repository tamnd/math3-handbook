---
title: Exercises
---

::: exercise exr:eccr-f5-five {level=1}
On $y^2 = x^3 + x + 1$ over $\mathbb{F}_5$, let $P = (0, 1)$. Compute $2P$, $4P$ and $5P$ by double-and-add, with the formulas of @prop:glaw-formulas.
:::

::: exercise exr:eccr-binary-100 {level=1}
Write 100 in binary. List the multiples of $P$ that @alg:eccr-double-add passes through for $100P$, and count the doublings and additions. Compare with @prop:eccr-double-add-cost.
:::

::: exercise exr:eccr-toy-exchange {level=1}
On $y^2 = x^3 + x + 1$ over $\mathbb{F}_5$, with $G = (0, 1)$, Alice picks $a = 2$ and Bob picks $b = 4$. Find $A$, $B$ and the shared point. The group has order 9 (@prop:glaw-f5-cyclic).
:::

::: exercise exr:eccr-jacobian {level=1}
On $y^2 = x^3 + x + 1$ over $\mathbb{F}_{101}$, double the Jacobian point $(91 : 1 : 1)$, which is $2G$, by @eq:eccr-jacobian-double. Convert the result to affine coordinates and check that it is $4G = (21, 30)$.
:::

::: exercise exr:eccr-lean-gcd {level=1 lean=true}
In Lean, prove `Nat.gcd 455839 1198 = 599` by `norm_num`. Why does this gcd split 455839, and how does it relate to the step of @fig:eccr-ecm where 599 appears?
:::

::: exercise exr:eccr-bsgs-101 {level=2}
On the curve of @ex:eccr-f101, solve $Q = kG$ for $Q = (55, 65)$ by baby steps and giant steps with $m = 11$. You may use the baby steps $jG$ for $0 \leq j \leq 10$, and $11G = (93, 84)$.
:::

::: exercise exr:eccr-ecm-1715 {level=2}
Factor $n = 1715$ by ECM with the curve $y^2 = x^3 + 4x + 1$ and $P = (0, 1)$. Compute $2P$, then $3! P = 3(2P)$ and $4! P = 4(3! P)$ by double-and-add modulo $n$, and stop at the first denominator that is not a unit. Then explain why the factor 5 appears, from the orders of $P$ modulo 5 and modulo 7.
:::

::: exercise exr:eccr-ladder-cost {level=2}
Let $n$ have exactly 256 binary digits. Count the group operations of @alg:eccr-ladder, and of @alg:eccr-double-add at best, on average and at worst. Why do the extra operations of the ladder buy safety against an attacker who measures time?
:::

::: exercise exr:eccr-nonce-numbers {level=2}
In @ex:eccr-ecdsa-small, the same nonce $k = 20$ also signs $h_2 = 31$. Compute the signature $(r, s_2)$. Then recover $k$ and $d$ from the two signatures by @prop:eccr-nonce-reuse, as an attacker would.
:::

::: exercise exr:eccr-pohlig-numbers {level=2}
On the curve of @ex:eccr-f101, solve $Q = kG$ for $Q = (64, 66)$ by @prop:eccr-pohlig-hellman. Find $k$ modulo 3, 5 and 7 from $35Q$, $21Q$ and $15Q$, and combine.
:::

::: exercise exr:eccr-running-times {level=2}
NIST matches RSA moduli of 1024, 2048, 3072, 7680 and 15360 bits with curves of 160, 224, 256, 384 and 512 bits [@barker2020]. Compute $\log_2$ of $L_n[1/3, (64/9)^{1/3}]$, without the $o(1)$, for the moduli, and $\log_2 \sqrt{n}$ for the curves. How well do the two columns agree?
:::

::: exercise exr:eccr-ecm-compute {level=2 compute=true}
Let $p = 100000000003$ and $q = 999999999989$, two primes of 12 digits, and $n = pq$. Run ECM with bound $B = 10^4$ on the curves $y^2 = x^3 + ax + 1$ with $P = (0, 1)$ for $a = 1, 2, 3, \dots$, which stand in for random curves. How many curves do you try before $n$ splits, and at which $k$? Count $\#E(\mathbb{F}_p)$ for the curve that succeeds, and explain the result.
:::

::: exercise exr:eccr-ladder-proof {level=3}
Prove @prop:eccr-ladder-correct.
:::

::: exercise exr:eccr-pohlig-proof {level=3}
Prove @prop:eccr-pohlig-hellman.
:::

::: exercise exr:eccr-ecm-proof {level=3}
Prove @thm:eccr-ecm-works.
:::

::: exercise exr:eccr-ecdsa-proof {level=3}
Prove @prop:eccr-ecdsa-correct.
:::

::: exercise exr:eccr-supersingular {level=4 source=koblitz1987}
Koblitz proposed curves over $\mathbb{F}_{2^m}$ such as $y^2 + y = x^3$, and Miller made the same proposal over prime fields [@koblitz1987; @miller1986]. Let $m$ be odd and $q = 2^m$. (a) Show that $x \mapsto x^3$ is a bijection of $\mathbb{F}_q$. (b) Show that $y^2 + y = c$ has two solutions $y$ when $\operatorname{Tr}(c) = 0$ and none otherwise, where $\operatorname{Tr}(c) = c + c^2 + c^4 + \dots + c^{2^{m-1}}$. (c) Deduce that $\#E(\mathbb{F}_q) = q + 1$, so $E$ is supersingular (@def:ecff-supersingular). (d) Explain why the MOV attack of @sec:eccr-attacks makes this curve weak.
:::

::: exercise exr:eccr-ecm-fixed-order {level=4 source=lenstra1987}
Lenstra stresses that ECM gains over Pollard's $p - 1$ method because the group order varies with the curve [@lenstra1987]. (a) Let $p \equiv 3 \pmod 4$ be a prime factor of $n$, and run ECM with the one curve $y^2 = x^3 - x$. Use @prop:ecff-x3-minus-x to show that the bound $B$ suffices for $p$ whenever $p + 1$ divides $B!$. (b) Explain why ECM with this one curve is no better than a method of order $p + 1$, while random curves give orders spread over the interval of @thm:ecff-hasse.
:::
