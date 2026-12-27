---
title: Solutions
---

## Check yourself

::: answer chk:eccp-opening
1. $166^2 = 27556 = 27 \cdot 1019 + 43$, and $2^3 - 3 \cdot 2 + 41 = 43$.
2. The point $Q = (0, 0)$ has order 2, so $kQ = O$ for an even $k$. The receiver then answers $O$, and the adversary learns $k \equiv 0 \pmod 2$.
3. Part 4 of @prop:eccp-invalid-curve uses that the group of $E$ has prime order. With cofactor 4 the group $E(\mathbb{F}_p)$ has order $4n$, and a point that satisfies the equation can have order 2 or 4. Its answer $kQ$ then tells $k \bmod 2$ or $k \bmod 4$. The receiver must also test $nQ = O$, as full validation does, or use only keys that are multiples of 4.
:::

::: answer chk:eccp-edwards
1. $1^2 + 0^2 = 1 = 1 + d \cdot 1 \cdot 0$. By @eq:eccp-edwards-add, $2(1, 0) = \bigl(0/1, (0 - 1)/1\bigr) = (0, -1)$, and $4(1, 0) = (0, -1) + (0, -1) = \bigl(0/1, (1 - 0)/1\bigr) = (0, 1)$. So $(1, 0)$ has order 4.
2. For $y = 1$ the equation gives $x^2 + 1 = 1 + 34x^2$, so $33x^2 = 0$. Since $33 \ne 0$ in $\mathbb{F}_{1019}$, $x = 0$. In general the same step needs only $d \ne 1$.
3. Each digit costs one doubling of @eq:eccp-xdbl and one addition of @eq:eccp-xadd-proj, whatever its value. From $R_0 = O$ and $R_1 = P$, a scalar of 255 bits costs 255 doublings and 255 additions.
:::

::: answer chk:eccp-endomorphisms
1. The rule @eq:eccp-wnaf gives, from the right, the digits $0, 0, 0, -3, 0, 0, 0, 0, 0, 0, 1$. So $1000 = 2^{10} - 3 \cdot 2^3$, as for $w = 3$. The table holds $P, 3P, 5P, 7P$. The loop meets two nonzero digits: it starts with $P$ for the top digit and then makes one subtraction of $3P$. A loop that starts from $O$ counts two additions.
2. An element $\beta \ne 1$ with $\beta^3 = 1$ has order 3 in $\mathbb{F}_p^\times$, so 3 divides $p - 1$. For $p \equiv 2 \pmod 3$ the map $x \mapsto x^3$ is a bijection of $\mathbb{F}_p$, since $\gcd(3, p - 1) = 1$. Then $\beta = 1$ is the only cube root of 1, and the map is the identity.
3. $c_1 = 37 \cdot 500/1039 \approx 17.8$ and $c_2 = 15 \cdot 500/1039 \approx 7.2$ round to 18 and 7. Then $(k_1, k_2) = (500, 0) - 18(22, -15) - 7(15, 37) = (-1, 11)$. Indeed $-1 + 11 \cdot 140 = 1539 = 1039 + 500$, and the program finds $500G = -G + 11\,\phi(G) = (741, 317)$.
:::

::: answer chk:eccp-anomalous
1. $p + 1 - t = p$ holds exactly for $t = 1$. So the condition fixes one value of $t$, and $t = 1$ lies in the Hasse range $\lvert t \rvert \le 2\sqrt{p}$.
2. Before the last step the algorithm doubles points $j\tilde{P}$ with $1 \le j < p$ and adds $\tilde{P}$ to $j\tilde{P}$ with $2 \le j \le p - 2$. Since $\tilde{P}$ has order $p$, these points are not $O$ or $\pm\tilde{P}$, and none has $\tilde{y} = 0$, since the order $p$ is odd. So the denominators $x_2 - x_1$ and $2y_1$ are prime to $p$. The step to $pP$ adds $P$ to $S$ with $\tilde{S} = -\tilde{P}$. There $x_S - x_1$ is divisible by $p$, and part 3 reads $t(pP)$ from it in place of a division.
3. If $pP \in E(p^2)$, then $v_p(t(pP)) \ge 2$, so $p^2$ divides $x_S - x_1$ and $\psi_P = 0$. By part 1, $t(pQ) \equiv k\,t(pP) \equiv 0 \pmod{p^2}$, so $\psi_Q = 0$ as well. The quotient $0/0$ gives nothing, and step 6 draws a new lift.
:::

::: answer chk:eccp-mov
1. $13 \equiv -1 \pmod 7$, so $13 \not\equiv 1$ and $13^2 \equiv 1$, and $k = 2$. The theorem applies, since $7 \ne 13$ and $7 \nmid 12$. Next $11 \equiv 1 \pmod 5$, so $k = 1$. The theorem does not apply, since $5 \mid 10$. Part 2 would claim $E[5] \subseteq E(\mathbb{F}_{11})$, but $E[5]$ has 25 points and $E(\mathbb{F}_{11})$ has 10.
2. It is used twice. In part 1 it excludes $E[n] \subseteq E(\mathbb{F}_p)$ through @prop:isog-roots-of-unity. In part 2 it lets us solve $s(p - 1) \equiv c \pmod n$. For an example take $y^2 = x^3 - x$ over $\mathbb{F}_7$ and $n = 2$, with $P = (0, 0)$. Then $E[2] = \{O, (0, 0), (1, 0), (-1, 0)\}$ lies in $E(\mathbb{F}_7)$, so $E[2] \cap E(\mathbb{F}_7)$ is not $\langle P \rangle$.
3. The element $\zeta$ lies in $\mu_{17}$, and $1019 = 60 \cdot 17 - 1$, so $\zeta^{1019} = \zeta^{-1}$. The map $z \mapsto z^{1019}$ fixes $\mathbb{F}_{1019}$ and sends $i$ to $i^{1019} = -i$, since $1019 \equiv 3 \pmod 4$. So $\zeta^{-1}$ is the conjugate $498 - 885i = 498 + 134i$. Indeed $498^2 + 885^2 \equiv 1 \pmod{1019}$.
:::

::: answer chk:eccp-pairings
1. Write $Q = aP$ and $R = bP$. Bilinearity gives $\hat{e}(Q, R) = \hat{e}(P, P)^{ab} = \hat{e}(R, Q)$.
2. On $\langle P \rangle$ every value is $e_n(aP, bP) = e_n(P, P)^{ab} = 1$. So the test $e_n(X, Y) = e_n(P, Z)$ holds for every triple, and its answer carries no information.
3. Each party would need a map $e$ of four points with $e(aP, bP, cP, dP) = e(P, P, P, P)^{abcd}$, and would raise the value at the three points of the others to its own secret. A pairing combines only two points. From $\hat{e}(bP, cP)$ and $dP$ a party would still need $\hat{e}(P, P)^{bcd}$, and the pairing gives no map from $\mathbb{G}_T \times \mathbb{G}$ to $\mathbb{G}_T$ for it.
:::

::: answer chk:eccp-ibe
1. $d_{bob} = 50P$, and $50 = 2 \cdot 17 + 16$ with $16 \equiv -1 \pmod{17}$, so $d_{bob} = -P = (568, -136) = (568, 883)$. The mask is $V \oplus m$, and its first two bytes are $\texttt{5438} \oplus \texttt{6869} = \texttt{3c51}$.
2. The key of that name is $s \cdot \beta(bP) = \beta(abP)$. To give it, $\mathcal{B}$ would need $abP$, the computational Diffie-Hellman value of $aP$ and $bP$. With $abP$ it could find $\hat{e}(abP, cP) = \hat{e}(P, P)^{abc}$ at once, and it does not know $abP$.
3. By @eq:eccp-bls12, $p - \chi = (\chi - 1)^2(\chi^4 - \chi^2 + 1)/3 = \frac{(\chi - 1)^2}{3} \cdot r = hr$. Since $\chi \equiv 1 \pmod 3$, $h$ is an integer.
:::

::: answer chk:eccp-isogenies
1. Here $a = -1$, $b = 0$ and $x_0 = 1$, so $v = 3 - 1 = 2$. The image is $E' : y^2 = x^3 - 11x - 14$. Then $4 \cdot (-11)^3 + 27 \cdot (-14)^2 = -5324 + 5292 = -32$, and $j = 1728 \cdot (-5324)/(-32) = 287496 = 66^3$. Modulo 1019 this is 138, the value $H(0)$ of @ex:eccp-cgl.
2. A curve has three subgroups of order 2. One of them is the kernel of the dual of the last step, and a step to it is the step back. So two choices remain, and one bit chooses. The kernel of the step back is spanned by $(r_0, 0)$, where $r_0 = X(x_1)$ is the image of the next root $x_1$ of the old curve.
3. An integer $[m_0]$ has degree $m_0^2$ (@prop:isog-deg-n), a square. But $\deg \alpha = 2^{3 + 4} = 2^7$ is not a square, since 7 is odd.
:::

## Exercises

::: solution exr:eccp-double
First, $166^2 = 27556 = 27 \cdot 1019 + 43$ and $2^3 - 3 \cdot 2 + 41 = 43$, so $G$ lies on the curve. The tangent slope is $\lambda = (3 \cdot 2^2 - 3)/(2 \cdot 166) = 9/332$. The Euclidean algorithm gives $1019 = 3 \cdot 332 + 23$, $332 = 14 \cdot 23 + 10$, $23 = 2 \cdot 10 + 3$ and $10 = 3 \cdot 3 + 1$. Back substitution gives
$$ 1 = 7 \cdot 10 - 3 \cdot 23 = 7 \cdot 332 - 101 \cdot 23 = 310 \cdot 332 - 101 \cdot 1019 , $$
so $1/332 = 310$, and $\lambda = 9 \cdot 310 = 2790 \equiv 752$. Then $x_3 = 752^2 - 2 \cdot 2 = 565504 - 4$. Since $565504 = 554 \cdot 1019 + 978$, $x_3 = 974$. Next $y_3 = 752(2 - 974) - 166$. Here $-972 \equiv 47$ and $752 \cdot 47 = 35344 = 34 \cdot 1019 + 698$, so $y_3 = 698 - 166 = 532$. For the check, $532^2 = 283024 \equiv 761$. With $974 \equiv -45$, the right side is $-91125 + 135 + 41 = -90949 \equiv 761$, since $90 \cdot 1019 = 91710$.
:::

::: solution exr:eccp-edwards-identity
We use the sum of @eq:eccp-edwards-add where it is defined; for a nonsquare $d$ it is always defined, by @thm:eccp-edwards-complete. For $(0, 1) + (x, y)$ both denominators are $1 + 0 = 1$, and the sum is $(0 \cdot y + 1 \cdot x, 1 \cdot y - 0 \cdot x) = (x, y)$. For $(x, y) + (-x, y)$ the first coordinate is $(xy - yx)/(1 - dx^2y^2) = 0$. The second one is $(y^2 + x^2)/(1 + dx^2y^2)$, which is 1 by @eq:eccp-edwards. So the sum is $(0, 1)$.

The double of $(x, y)$ is $\bigl(2xy/(1 + dx^2y^2), (y^2 - x^2)/(1 - dx^2y^2)\bigr)$. It is $(0, 1)$ only if $xy = 0$. If $x = 0$, then $y^2 = 1$; the point $(0, 1)$ is neutral, and $2(0, -1) = (0, 1/1) = (0, 1)$. If $y = 0$, then $x = \pm 1$ and $2(\pm 1, 0) = (0, -1) \ne (0, 1)$. So $(0, -1)$ is the only point of order 2.
:::

::: solution exr:eccp-degree-1021
The degree is the order $k$ of $1019 \equiv -2$ in $(\mathbb{Z}/1021)^\times$, and $k$ divides $1020$. Repeated squaring, which the program repeats, gives
$$ (-2)^{20} = 2^{20} = 1048576 \equiv 9 , \qquad (-2)^{68} \equiv 802 , \qquad (-2)^{170} \equiv 1020 \equiv -1 , $$
and so $(-2)^{340} = \bigl((-2)^{170}\bigr)^2 \equiv 1$. Hence $k$ divides $340 = 2^2 \cdot 5 \cdot 17$. If $k$ were a proper divisor of 340, it would divide $340/2 = 170$, $340/5 = 68$ or $340/17 = 20$. The three values above are not 1, so $k = 340$. We needed the powers with the exponents 20, 68, 170 and 340.
:::

::: solution exr:eccp-invalid-count
(a) The set $\{3, 5, 7, 11\}$ has sum 26 and product $1155 \ge 1021$. We show that a set with sum at most 25 has product below 1021. Let $q$ be its largest prime, so $q \le 23$, and let the rest be a set of smaller primes with sum at most $25 - q$.

- $q = 23$: the rest has sum at most 2, and the product is at most $23 \cdot 2 = 46$.
- $q = 19$: the rest has sum at most 6, and the best is $\{2, 3\}$, with product $114$.
- $q = 17$: the rest has sum at most 8, and the best is $\{3, 5\}$, with product $255$.
- $q = 13$: the rest has sum at most 12, and the best is $\{2, 3, 7\}$, with product $546$.
- $q = 11$: the rest has sum at most 14, and the best is $\{2, 5, 7\}$, with product $770$.
- $q \le 7$: the product is at most $2 \cdot 3 \cdot 5 \cdot 7 = 210$.

So the least sum is 26. A search by the program confirms that $\{3, 5, 7, 11\}$ is the only set with sum 26 and product at least 1021. The curves of @ex:eccp-invalid-curve have points of these four orders.

(b) The point gives $r = k \bmod 1001$. Since $0 \le k < 1021$, the key is $r$ or $r + 1001$, and the second case occurs only for $r < 20$. One multiplication $rG$ compared with $K$ decides. For the key 437 there is only one candidate, since $437 + 1001 > 1020$.
:::

::: solution exr:eccp-montgomery-proof
Write $D = (u_1 - u_2)^2$, $s = u_1 + u_2$ and $q = u_1u_2$. Since $P \ne \pm Q$, the points have different $u$, so $D \ne 0$.

(a) The chord slope is $\lambda = (v_2 - v_1)/(u_2 - u_1)$, and $Bv_j^2 = f(u_j)$. So $B\lambda^2 = \bigl(f(u_1) + f(u_2) - 2Bv_1v_2\bigr)/D$, and @eq:eccp-montgomery-add gives $u(P + Q) = B\lambda^2 - A - s = (S - 2Bv_1v_2)/D$. For $P - Q = P + (-Q)$ replace $v_2$ by $-v_2$.

(b) We have $u_1^3 + u_2^3 = s^3 - 3qs$ and $u_1^2 + u_2^2 = s^2 - 2q$, so $f(u_1) + f(u_2) = s^3 - 3qs + As^2 - 2Aq + s$. Also $(A + s)D = (A + s)(s^2 - 4q) = As^2 - 4Aq + s^3 - 4qs$. The difference is $S = qs + 2Aq + s = s(q + 1) + 2Aq$. Next,
$$ (u_1^2 + Au_1 + 1)(u_2^2 + Au_2 + 1) = q^2 + Aqs + s^2 - 2q + A^2q + As + 1 , $$
and $f(u_1)f(u_2)$ is $q$ times this. Expand $S^2 = s^2(q + 1)^2 + 4Aqs(q + 1) + 4A^2q^2$. In $S^2 - 4f(u_1)f(u_2)$ the terms with $A$ cancel, and
$$ S^2 - 4f(u_1)f(u_2) = s^2\bigl((q + 1)^2 - 4q\bigr) - 4q(q^2 - 2q + 1) = (q - 1)^2(s^2 - 4q) = (u_1u_2 - 1)^2 D . $$
By (a), $u(P + Q)\,u(P - Q) = (S^2 - 4B^2v_1^2v_2^2)/D^2 = \bigl(S^2 - 4f(u_1)f(u_2)\bigr)/D^2 = (u_1u_2 - 1)^2/D$, which is @eq:eccp-xadd.

(c) Since $2P \ne O$, $v \ne 0$. The tangent slope is $\lambda = f'(u)/(2Bv)$, so $B\lambda^2 = f'(u)^2/(4Bv^2) = f'(u)^2/(4f(u))$. Then $u(2P) = B\lambda^2 - A - 2u = \bigl(f'(u)^2 - 4(A + 2u)f(u)\bigr)/(4f(u))$. Now $f'(u)^2 = 9u^4 + 12Au^3 + (4A^2 + 6)u^2 + 4Au + 1$ and $4(A + 2u)f(u) = 8u^4 + 12Au^3 + (4A^2 + 8)u^2 + 4Au$. The difference is $u^4 - 2u^2 + 1 = (u^2 - 1)^2$, and $4f(u) = 4u(u^2 + Au + 1)$.

(d) On the curve of @fig:eccp-ladder, $A = -33$ and $u(P) = 72$. The program finds $(72^2 - 1)^2/\bigl(4 \cdot 72(72^2 - 33 \cdot 72 + 1)\bigr) \equiv 503 = u(2P)$. For $2P + P = 3P$ and $2P - P = P$, it finds $u(3P)\,u(P) = 310 \cdot 72 \equiv 921$ and $\bigl((503 \cdot 72 - 1)/(503 - 72)\bigr)^2 \equiv 921$. Neither formula contains $B$.
:::

::: solution exr:eccp-supersingular-proof
Let $a = p + 1 - \#E(\mathbb{F}_p)$ be the trace. By @def:ecff-supersingular, $p \mid a$, and by @thm:ecff-hasse, $\lvert a \rvert \le 2\sqrt{p}$. For $p \ge 5$ we have $2\sqrt{p} < p$, since $p > 4$. So $\lvert a \rvert < p$, hence $a = 0$ and $\#E(\mathbb{F}_p) = p + 1$.

Let $n > 2$ be a prime with $n \mid p + 1$. Then $n \ne p$, since $p \nmid p + 1$. If $n \mid p - 1$, then $n$ divides $(p + 1) - (p - 1) = 2$, which is false. So the embedding degree is not 1. Since $n$ divides $(p - 1)(p + 1) = p^2 - 1$, it is 2.
:::

::: solution exr:eccp-ddh-pairing
On input $(P, X, Y, Z)$, the distinguisher $\mathcal{D}$ computes $\hat{e}(X, Y)$ and $\hat{e}(P, Z)$, and returns 1 if they are equal and 0 otherwise. Let $g = \hat{e}(P, P)$, of order $n$. Write $X = aP$, $Y = bP$ and $Z = cP$. By bilinearity the two values are $g^{ab}$ and $g^c$, and they are equal exactly when $c \equiv ab \pmod n$.

In the real world $c = ab$, so $\mathcal{D}$ returns 1 with probability 1. In the random world $c$ is uniform in $\mathbb{Z}/n$ and independent of $a$ and $b$. For each fixed $a, b$, exactly one value of $c$ gives 1, so $\mathcal{D}$ returns 1 with probability $1/n$. The advantage of @def:dlgc-ddh is the difference $1 - 1/n$. The distinguisher computes two pairings, each with $O(\log n)$ operations in $\mathbb{F}_{p^k}$ by Miller's algorithm.
:::

::: solution exr:eccp-joux-proof
Part 1. By bilinearity, $\hat{e}(bP, cP)^a = (\hat{e}(P, P)^{bc})^a = \hat{e}(P, P)^{abc}$. The same computation gives $\hat{e}(aP, cP)^b$ and $\hat{e}(aP, bP)^c$.

Part 2. The algorithm $\mathcal{B}$ gets $(q, \mathbb{G}, \mathbb{G}_T, P, \hat{e}, aP, bP, cP)$, runs $\mathcal{E}$ on exactly this input, and returns the output of $\mathcal{E}$. In the exchange, $\mathrm{Gen}$ makes the group, and the parties draw $a, b, c$ independent and uniform in $\mathbb{Z}/q$. The view of $\mathcal{E}$ is the output of $\mathrm{Gen}$ with $aP, bP, cP$. So the input of $\mathcal{B}$ in @def:eccp-bdh has the same law as the view of $\mathcal{E}$, and the right answers agree: $K = \hat{e}(P, P)^{abc}$. Hence $\mathrm{Adv}_{\mathrm{BDH}}(\mathcal{B}) = \varepsilon$. The time of $\mathcal{B}$ is that of $\mathcal{E}$, plus the copy of its input.
:::

::: solution exr:eccp-bf-malleable
(a) The adversary takes any $id^*$ and two different messages $m_0, m_1$, and gets $c^* = (U, V)$. Let $\Delta$ be a nonzero string of $n$ bits. It asks for the decryption of $(U, V \oplus \Delta)$ under $id^*$, which is not $c^*$. The answer is $V \oplus \Delta \oplus H_2(\hat{e}(d_{id^*}, U)) = m_b \oplus \Delta$. The adversary adds $\Delta$, gets $m_b$, and returns the $b'$ with $m_{b'} = m_b$. Then $\Pr[b' = b] = 1$, and the advantage is $\lvert 1 - \frac12 \rvert = \frac12$.

(b) The mask is $\texttt{3c51}$, by the check of @sec:eccp-ibe. So Bob reads $\texttt{5439} \oplus \texttt{3c51} = \texttt{6868}$, which is `hh`. One flipped bit of $V$ flips the last bit of `i`.

(c) With symmetry and bilinearity, $\hat{e}(U, Q_{id})^s = \hat{e}(rP, Q_{id})^s = \hat{e}(Q_{id}, sP)^r = g_{id}^r$. So the authority gets the mask element from $U$, $H_1(id)$ and $s$, and it reads $m = V \oplus H_2(g_{id}^r)$.
:::

::: solution exr:eccp-square-d
(a) Since $c^2 = d$,
$$ x_2^2 + y_2^2 = \frac{1}{dy_1^2} + \frac{1}{dx_1^2} = \frac{x_1^2 + y_1^2}{dx_1^2y_1^2} = \frac{1 + dx_1^2y_1^2}{dx_1^2y_1^2} , $$
by @eq:eccp-edwards for $(x_1, y_1)$. Also $1 + dx_2^2y_2^2 = 1 + d/(d^2x_1^2y_1^2) = (dx_1^2y_1^2 + 1)/(dx_1^2y_1^2)$. The two sides agree, so $(x_2, y_2) \in E_d$. Then $dx_1x_2y_1y_2 = d x_1y_1 \cdot \bigl(-1/(c^2x_1y_1)\bigr) = -1$, and $1 + dx_1x_2y_1y_2 = 0$.

(b) The point $(1/(cy_1), 1/(cx_1))$ lies on $E_d$ by the same computation, since only squares of the coordinates occur. For it $dx_1x_2y_1y_2 = +1$, so $1 - dx_1x_2y_1y_2 = 0$.

(c) Take $c = 2$. The program checks that $(2, 605)$ lies on $E_4$. Here $2 \cdot 605 = 1210 \equiv 191$ and $1/191 = 1003$, since $191 \cdot 1003 = 188 \cdot 1019 + 1$. Also $1/4 = 255$, since $4 \cdot 255 = 1020$. So the two points are $(1003, 764)$ and $(1003, 255)$. The program finds $dx_1x_2y_1y_2 = 1018 = -1$ for the first and $1$ for the second.

(d) The proof reached $d = \bigl((x_1 + \varepsilon y_1)/(x_1y_1(x_2 + y_2))\bigr)^2$ or the same with minus signs, a square. For a nonsquare $d$ this is a contradiction. For $d = c^2$ it is no contradiction at all, and (a) and (b) show that such pairs exist.
:::

::: solution exr:eccp-glv-proof
The lattice $\Lambda$ contains $(n, 0)$ and $(0, n)$, so it has rank 2, and a ball holds only finitely many of its points. So $v_1$ and $v_2$ exist.

(a) The vectors $v_2 \pm v_1$ are not multiples of $v_1$, so $\lvert v_2 \pm v_1 \rvert \ge \lvert v_2 \rvert$. Squaring gives $\pm 2 v_1 \cdot v_2 + \lvert v_1 \rvert^2 \ge 0$ for both signs, so $2\lvert v_1 \cdot v_2 \rvert \le \lvert v_1 \rvert^2$. Suppose that some $w \in \Lambda$ is not an integer combination of $v_1, v_2$. Write $w = xv_1 + yv_2$ with real $x, y$. Subtract integer multiples of $v_1$ and $v_2$ to get $w' \in \Lambda$ with $\lvert x \rvert, \lvert y \rvert \le \frac12$, and $w' \ne 0$. If $y = 0$, then $w' = xv_1$ is shorter than $v_1$, which is false. If $y \ne 0$, then $w'$ is not a multiple of $v_1$, so $\lvert w' \rvert \ge \lvert v_2 \rvert$. But
$$ \lvert w' \rvert \le \lvert x \rvert \lvert v_1 \rvert + \lvert y \rvert \lvert v_2 \rvert \le \tfrac12(\lvert v_1 \rvert + \lvert v_2 \rvert) \le \lvert v_2 \rvert , $$
where the first inequality is strict if $x \ne 0$, since $v_1$ and $v_2$ are not parallel. If $x = 0$, then $\lvert w' \rvert \le \frac12 \lvert v_2 \rvert$. In both cases $\lvert w' \rvert < \lvert v_2 \rvert$. This is a contradiction, so $v_1, v_2$ is a basis. The index of a lattice in $\mathbb{Z}^2$ is the absolute value of the determinant of a basis, so $\lvert v_1 \rvert \lvert v_2 \rvert \sin\theta = n$, where $\theta$ is the angle between them. Since $\lvert \cos\theta \rvert = \lvert v_1 \cdot v_2 \rvert/(\lvert v_1 \rvert \lvert v_2 \rvert) \le \lvert v_1 \rvert/(2\lvert v_2 \rvert) \le \frac12$, we get $\sin\theta \ge \sqrt{3}/2$ and $\lvert v_1 \rvert \lvert v_2 \rvert \le 2n/\sqrt{3}$.

(b) For $(a, b) \in \Lambda$, $a \equiv -b\lambda \pmod n$, so $a^2 - ab + b^2 \equiv b^2(\lambda^2 + \lambda + 1) \equiv 0 \pmod n$. For $(a, b) \ne 0$, $a^2 - ab + b^2 = (a - b/2)^2 + 3b^2/4 > 0$, so it is at least $n$. Also $\lvert ab \rvert \le (a^2 + b^2)/2$, so $a^2 - ab + b^2 \le \frac32(a^2 + b^2)$. Hence $\lvert v \rvert^2 \ge 2n/3$ for every nonzero $v \in \Lambda$, in particular for $v_1$.

(c) By (a) and (b), $\lvert v_2 \rvert \le (2n/\sqrt{3})/\sqrt{2n/3} = 2n/\sqrt{2n} = \sqrt{2n}$, and $\lvert v_1 \rvert \le \lvert v_2 \rvert$. The rounding leaves $(k_1, k_2) = (c_1 - \lfloor c_1 \rceil)v_1 + (c_2 - \lfloor c_2 \rceil)v_2$, where $\lfloor c \rceil$ is the nearest integer. Its length is at most $(\lvert v_1 \rvert + \lvert v_2 \rvert)/2 \le \sqrt{2n}$, and $\lvert k_1 \rvert$ and $\lvert k_2 \rvert$ are at most this length. In @ex:eccp-glv-toy, $v_1 \cdot v_2 = -225$ and $2 \cdot 225 \le 709$. The bounds read $709 \ge 2 \cdot 1039/3 \approx 692.7$ and $\sqrt{709 \cdot 1594} \approx 1063.1 \le 2 \cdot 1039/\sqrt{3} \approx 1199.7$.
:::

::: solution exr:eccp-modified-pairing-proof
(a) Since $i \in \mathbb{F}_{p^2}$, $\phi$ maps points with coordinates in $\mathbb{F}_{p^2}$ to such points, and $\phi(x, y)$ lies on $E$ by the computation before @prop:eccp-modified-pairing. The map $(x, y) \mapsto (-x, iy)$ is linear and invertible, so it maps lines to lines, and with $\phi(O) = O$ it maps the vertical lines through $O$ to vertical lines. A line meets $E$ in three points, counted with multiplicity, and $\phi$ keeps these meetings, since it maps the curve onto itself. By the chord and tangent law, $P_1 + P_2 + P_3 = O$ exactly when the three points lie on a line. So $\phi(P_1 + P_2) = \phi(P_1) + \phi(P_2)$, and $\phi$ has the inverse $\phi^3$. Finally $\phi(\phi(x, y)) = \phi(-x, iy) = (x, i^2y) = (x, -y) = -(x, y)$.

(b) The point $P = (x, y)$ has odd order $n > 2$, so $y \ne 0$, since points with $y = 0$ have order 2. If $iy$ lay in $\mathbb{F}_p$, then $i = iy/y$ would lie in $\mathbb{F}_p$, but $-1$ is not a square modulo $p \equiv 3 \pmod 4$. So $\phi(P) \notin E(\mathbb{F}_p)$, and in particular $\phi(P) \notin \langle P \rangle$. Also $n\phi(P) = \phi(nP) = O$. Since $n \mid p + 1$, $n \ne p$. Since $\gcd(p - 1, p + 1) = 2$ and $n$ is odd, $n \nmid p - 1$. Also $p > 3$, since $3 + 1 = 4$ has no odd prime factor. So $\phi$ is a distortion map, and @thm:eccp-mov applies to $P$.

(c) For $a, b \in \mathbb{Z}$, $\hat{e}(aP, bP) = e_n(aP, b\,\phi(P)) = e_n(P, \phi(P))^{ab}$, by bilinearity of $e_n$ and since $\phi$ is a homomorphism. This is bilinear in both arguments and symmetric in them. By (b), $T = \phi(P)$ lies in $E[n] \setminus \langle P \rangle$. So by part 3 of @thm:eccp-mov, $R \mapsto e_n(R, T)$ is injective on $\langle P \rangle$, and $\hat{e}(P, P) \ne 1$. Its order divides the prime $n$, so it is $n$. Since $n \nmid p - 1$ and $n \mid p^2 - 1$, the embedding degree is 2, and part 3 of the theorem gives $\mu_n \subseteq \mathbb{F}_{p^2}^\times$.
:::

::: solution exr:eccp-degree-count
(a) We have $n_{\min} = p - 2\sqrt{p} + 1 = (\sqrt{p} - 1)^2$. So $n_{\min}^{k + 1} > p^k$ means $p(1 - x)^{2(k + 1)} > 1$ with $x = 1/\sqrt{p}$. Since $0 < 1 - x < 1$ and $2(k + 1) \le 14$, Bernoulli's inequality gives $(1 - x)^{2(k + 1)} \ge (1 - x)^{14} \ge 1 - 14x$. So the left side is at least $p - 14\sqrt{p} = \sqrt{p}(\sqrt{p} - 14) \ge 15 > 1$, since $\sqrt{p} \ge 15$.

(b) A prime $n \ne p$ of the interval with degree $k$ divides $p^k - 1$. If $p^k - 1$ had $k + 1$ prime factors of size at least $n_{\min}$, counted with multiplicity, then $p^k - 1 \ge n_{\min}^{k + 1} > p^k$. So it has at most $k$ of them. For $k = 1$, the prime $n$ would divide $p - 1$ with $n \ge n_{\min} > (p - 1)/2$. The last inequality is $(\sqrt{p} - 1)(\sqrt{p} - 3) > 0$. Then $n = p - 1$, which is even and larger than 2, so not prime. For $k = 2, \dots, 6$ we get at most $2 + 3 + 4 + 5 + 6 = 20$ primes.

(c) For $p = 1019$ the interval is $957 \le n \le 1083$. None of the prime factors in the list lies in it: the factors are 509 or less, or 1301 or more. So no prime of the interval has a degree of at most 6. This agrees with @fig:eccp-degrees, where the least degree is 12, for $n = 1033$. The bound 20 of (b) is far from sharp here.
:::

::: solution exr:eccp-cgl-mirror
The order of the program gives $r_1 = 1$ and $r_2 = -1$ at the start. So the first step of a string that starts with 0 has the kernel $\{O, (1, 0)\}$, and with 1 it has the kernel $\{O, (-1, 0)\}$.

(a) By part 1 of @prop:eccp-cgl, the kernel $K$ of a walk $\phi = \phi_s \cdots \phi_1$ is cyclic of order $2^s$. It contains the kernel of $\phi_1$, of order 2, which is therefore its only subgroup of order 2. This kernel is $\{O, (x_0, 0)\}$ with $x_0 = \pm 1$.

(b) By @prop:isog-deg-n, $E_0[2^s] \cong (\mathbb{Z}/2^s)^2$. Fix a point $e$ of order 2. The map $R \mapsto 2^{s - 1}R$ maps $E_0[2^s]$ onto $E_0[2]$, so $e = 2^{s - 1}h$ for some $h$ of order $2^s$. In coordinates $h = (a, b)$ with $a$ or $b$ odd, say $a$. Then $h$ and $h' = (0, 1)$ form a basis, since the determinant $a$ is a unit modulo $2^s$. A point $g = xh + yh'$ has $2^{s - 1}g = e$ exactly when $x$ is odd and $y$ is even. These are $2^{s - 1} \cdot 2^{s - 1} = 4^{s - 1}$ points, all of order $2^s$. A cyclic subgroup of order $2^s$ with the point $e$ has $2^{s - 1}$ generators, all in this set, and two such subgroups share no generator. So there are $4^{s - 1}/2^{s - 1} = 2^{s - 1}$ of them.

(c) By (a) and (b), the kernels lie in a set of $2 \cdot 2^{s - 1} = 2^s$ subgroups. By part 1 of @prop:eccp-cgl the $2^s$ strings of length $s$ give $2^s$ different kernels. So each subgroup of the set is the kernel of exactly one walk.

(d) Let $\phi : E_0 \to E$ be the walk of $0w$, of length $s$, with kernel $K$. The automorphism $[i](x, y) = (-x, iy)$ maps $(1, 0)$ to $(-1, 0)$, so $[i]K$ is cyclic of order $2^s$ with the point $(-1, 0)$ of order 2. By (c) it is the kernel of the walk $\psi : E_0 \to E'$ of one string $m'$, and $m'$ starts with 1. The isogeny $\phi[i]^{-1}$ has the kernel $[i]K = \ker \psi$. All steps are separable, since each kernel has as many points as the degree. By @lem:isog-factor, $\phi[i]^{-1} = \lambda\psi$ for an isogeny $\lambda : E' \to E$. Degrees give $\deg \lambda = 1$, so $\hat{\lambda}\lambda = [1]$ and $\lambda$ is an isomorphism. Hence $j(E) = j(E')$, that is $H(0w) = H(1w')$ with $m' = 1w'$.
:::

::: solution exr:eccp-sidh-torsion
(a) Since $\alpha$ is separable, $\ker \alpha$ has $D$ points (@thm:isog-kernel-degree). A point of $E[N] \cap \ker \alpha$ has an order that divides $N$ and $D$, so it is $O$. Also $N\alpha(R) = \alpha(NR) = O$ for $R \in E[N]$. So $\alpha$ maps $E[N]$ injectively into $E_A[N]$. Both groups have $N^2$ points by @prop:isog-deg-n, so the map is a bijection, and the images of a basis are a basis. For $R = xP_B + yQ_B$, $\alpha(R) = x\,\alpha(P_B) + y\,\alpha(Q_B)$.

(b) By part 5 of @thm:isog-weil-properties and part 1 of @thm:isog-dual,
$$ e_N(\alpha P_B, \alpha Q_B) = e_N(P_B, \hat{\alpha}\alpha Q_B) = e_N(P_B, DQ_B) = e_N(P_B, Q_B)^D . $$

(c) Let $\beta = \alpha - \alpha'$, an element of $\operatorname{Hom}(E, E_A)$, and suppose $\beta \ne 0$. It kills $E[N]$, the kernel of the separable map $[N]$. By @lem:isog-factor, $\beta = \lambda[N]$ with $\lambda \ne 0$, so $\deg \beta = N^2 \deg \lambda \ge N^2$. By @prop:isog-deg-quadratic, $\deg \beta = \deg \alpha + \deg \alpha' + B(\alpha, -\alpha')$, and $B(\alpha, -\alpha')^2 \le 4D^2$. So $\deg \beta \le 4D$, against $N^2 > 4D$. Hence $\beta = 0$.

(d) In SIDH, $D = \ell_A^{e_A}$ and $N = \ell_B^{e_B}$ are prime to each other, and they have about the same size. So $N^2 > 4D$ holds, and the published points fix the secret isogeny $\alpha$ among all isogenies of degree $D$ from $E$ to $E_A$. Then they also fix its kernel $\langle R_A \rangle$. Part (c) gives no efficient method to find $\alpha$. That the recovery is efficient is the result of 2022 [@nistir8545, Section 3.4].
:::

::: solution exr:eccp-fermat-quotient
(a) By Fermat's theorem $a^{p - 1} \equiv 1 \pmod p$, so $q(a)$ is defined. If $a \equiv a' \pmod{p^2}$, then $a^{p - 1} \equiv a'^{p - 1} \pmod{p^2}$, and $q(a) = q(a')$. Write $a^{p - 1} \equiv 1 + p\,q(a)$ and $b^{p - 1} \equiv 1 + p\,q(b) \pmod{p^2}$. The product is $1 + p(q(a) + q(b)) \pmod{p^2}$, so $q(ab) \equiv q(a) + q(b) \pmod p$.

(b) By the binomial theorem, $(a + pc)^{p - 1} \equiv a^{p - 1} + (p - 1)a^{p - 2}pc \equiv a^{p - 1} - pca^{p - 2} \pmod{p^2}$. Since $a^{p - 2} \equiv 1/a \pmod p$, we get $q(a + pc) \equiv q(a) - c/a$. As $c$ runs through $0, \dots, p - 1$, this takes every value modulo $p$. For $p = 5$, $q(2) = 3$ and $q(7) = 0$. For $p = 1019$ the program finds $q(2) = 724$ and $q(1021) = 214 = 724 - 1/2$.

(c) Fix the lifted curve $E$, and let $P$ and $P'$ be two lifts of $\tilde{P}$ on it. Then $R = P' - P$ lies in $E(p)$, and $t(pR) \equiv p\,t(R) \pmod{p^5}$ has valuation at least 2. By @thm:tors-filtration, $t(pP') \equiv t(pP) + t(pR) \equiv t(pP) \pmod{p^2}$, so $\psi_P$ depends only on $\tilde{P}$. The order $p$ of the group is used twice. First, multiplication by $p$ moves every lift into $E(p)$. Second, the same multiplication kills $E(p)/E(p^2)$, a group of order $p$, so the choice of the lift drops out. For $\mathbb{F}_p^\times$, the kernel of reduction is $1 + p\mathbb{Z}$ modulo $p^2$, and $1 + pc \mapsto c$ identifies it with the additive group of $\mathbb{F}_p$. To move $a$ into this kernel we raise it to the order $p - 1$. On the kernel this acts as $(1 + pc)^{p - 1} \equiv 1 - pc$, a bijection, since $p - 1$ is prime to $p$. So the ambiguity of the lift survives, as (b) shows.

(d) Let $h$ be such a homomorphism. For every $a$, $(p - 1)h(a) = h(a^{p - 1}) = h(1) = 0$ in $\mathbb{F}_p$. Since $p - 1 \equiv -1$ is a unit in $\mathbb{F}_p$, $h(a) = 0$. So no transfer of this additive kind exists for $\mathbb{F}_p^\times$. On a curve it needs a group of order $p$, which is the anomalous case.
:::

::: solution exr:eccp-anomalous-compute
The test `TestSmartExercise` of the package repeats these numbers. Modulo $1019^2$, @eq:eccp-lift gives $A \equiv 156931$ and $B \equiv 767340$, which reduce to 5 and 33. The program finds $S \equiv (358690, 85389)$ and $T \equiv (606834, 730108)$. Then $x_S - x_1 = 358688 = 352 \cdot 1019$ and $y_1 - y_S \equiv 414$, so $\psi_P = 352/414 = 55$. Also $x_T - x_2 = 606305 = 595 \cdot 1019$ and $y_2 - y_T \equiv 11$, so $\psi_Q = 595/11 = 332$. So $k = 332/55 = 321$ in $\mathbb{F}_{1019}$, and `Mul` confirms $321\tilde{P} = (529, 515)$.

The lifted curve is not the curve of @ex:eccp-anomalous, since $A$ is $156931$ and not $63183$. On each lifted curve, $\psi$ is a homomorphism from $\tilde{E}(\mathbb{F}_{1019}) \cong \mathbb{Z}/1019$ to $\mathbb{F}_{1019}$, by (c) of @exr:eccp-fermat-quotient. Two such homomorphisms that are not 0 differ by a factor in $\mathbb{F}_{1019}^\times$, here $364/55 = 266$. The factor cancels in the quotient $\psi_Q/\psi_P$. In both cases $y_1 - y_S \equiv 414 = 2 \cdot 207$, since $\tilde{S} = -\tilde{P}$.
:::

::: solution exr:eccp-lean
```lean
example {F : Type*} [Field F] [DecidableEq F] (W : WeierstrassCurve.Affine F)
    (h : Nat.card W.Point = 1021) : IsAddCyclic W.Point := by
  have : Fact (Nat.Prime 1021) := ⟨by norm_num⟩
  exact isAddCyclic_of_prime_card h
```
The first line proves that 1021 is prime with `norm_num` and makes the fact an instance. The lemma `isAddCyclic_of_prime_card` says that an additive group whose cardinality is a prime is cyclic. It finds the group structure of `W.Point` from Mathlib, and the hypothesis `h` gives the cardinality. The proof was checked with Lean and Mathlib. A second proof uses `isAddCyclic_of_card_dvd_prime` with `h ▸ dvd_rfl`.
:::
