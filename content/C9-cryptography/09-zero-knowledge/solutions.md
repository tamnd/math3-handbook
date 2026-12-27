---
title: Solutions
---

## Check yourself

::: answer chk:zkpf-opening
1. The copy $H$ is isomorphic to both graphs, so the honest prover answers 0, by step 2. Then $\mathcal{V}$ accepts exactly when $b = 0$, half of the time. By @prop:zkpf-non-isomorphism no other rule does better.
2. The error after $k$ rounds is $2^{-k}$. Since $2^{-19} \approx 1.9 \cdot 10^{-6}$ and $2^{-20} \approx 9.5 \cdot 10^{-7}$, 20 rounds are needed.
3. Soundness. A cheating prover sends back the bit it got, and $\mathcal{V}$ accepts every pair of graphs, isomorphic or not.
:::

::: answer chk:zkpf-simulator
1. It guesses $c'$ uniformly and keeps the try when $c' = 0$. So a try is kept with probability $1/2$, and a round needs 2 tries on average.
2. The simulator chooses $H$ after it knows $c$, because it can start $\mathcal{V}^*$ again. A real prover must send $H$ first, and the challenge is then new to it.
3. A round fails after 40 tries with probability $2^{-40}$. By the union bound the 100 rounds differ from the real view with probability at most $100 \cdot 2^{-40} \approx 9.1 \cdot 10^{-11}$, and this bounds the total variation distance.
:::

::: answer chk:zkpf-commitments
1. Since $m' = 5$ is the message itself, $r' = 77$ opens it. The element $h$ has order $q$, so $h^{r'} = C g^{-5}$ fixes $r'$ modulo $q$, and no other $r'$ works.
2. Hiding fails. The box is $g^m h^r = g^m$, which does not depend on $r$. An adversary computes $g^{m_0}$ and compares it with the box, and finds $b$ with probability 1.
3. Two openings to both bits put $\rho = G(s) \oplus G(s')$. There are at most $2^{2n}$ such strings. Among $2^{3n}$ values of $\rho$ they have probability at most $2^{-n}$. With $2n$ bits the bound would be $2^{2n}/2^{2n} = 1$, which says nothing.
:::

::: answer chk:zkpf-coloring
1. With a fixed $\tau$, each opened edge shows the colors $\tau(\chi(u))$ and $\tau(\chi(v))$. After enough rounds the verifier has seen every vertex, and $\tau \circ \chi$ is itself a 3-coloring. So it learns a witness. A new $\tau$ makes each opened pair a uniform pair of distinct colors.
2. One round fails to catch a bad edge with probability at most $2/3$. Since $(2/3)^{17} \approx 1.01 \cdot 10^{-3} > 2^{-10} \approx 9.77 \cdot 10^{-4}$ and $(2/3)^{18} \approx 6.8 \cdot 10^{-4}$, 18 rounds are needed.
3. A cheater commits to a map that is not a coloring. When the verifier asks for an edge with equal colors, it opens one of the two boxes to another color. The proof of soundness reads a coloring $\chi'$ from the boxes, and this needs one opening for each box.
:::

::: answer chk:zkpf-sigma
1. $a = 4^{10} \cdot 572^{-2} \bmod 2039 = 74$. Indeed $4^{10} \bmod 2039 = 530 = 74 \cdot 572^2 \bmod 2039$. The nonce is $k = \log_4 74 = 783$, since $783 + 2 \cdot 123 = 1029 \equiv 10 \pmod{1019}$.
2. By @eq:zkpf-rewind, at least $\varepsilon(\varepsilon - 1/N) = \frac12 \cdot \frac38 = \frac{3}{16}$.
3. It runs both simulators, with challenges $e_0$ and $e_1$ of its own choice. Both transcripts are accepting, and it never needs a witness.
:::

::: answer chk:zkpf-fiat-shamir
1. By @thm:zkpf-fiat-shamir, at most $(2^{60} + 1)/2^{128}$, about $2^{-68}$.
2. Then the false statement is fixed before the hash. By special soundness, each pair $(a_1, a_2)$ has an answer for at most one challenge. Each query $H(a_1, a_2)$ hits it with probability $1/1019$, as in the proof of @thm:zkpf-fiat-shamir. The attack works only because $A$ and $B$ come after $e$.
3. Yes. The hash input contains only $h$, the box and the first messages, so the copy is a valid vote. If the name of the voter is part of the hash input, the copied proof fails for the second voter. A new proof for the copied box needs $r$, which the second voter does not know.
:::

::: answer chk:zkpf-short
1. By @lem:zkpf-schwartz-zippel, at most $10/101$.
2. With $x$ known, the prover picks any $\mathbf{a}', \mathbf{b}'$ and computes $P' = \mathbf{g}'^{\mathbf{a}'} \mathbf{h}'^{\mathbf{b}'} u^{\langle \mathbf{a}', \mathbf{b}' \rangle}$. It picks any $R$ and solves $L^{x^2} P R^{x^{-2}} = P'$ for $L$. Then it passes the rest honestly, for any $P$. When $L$ and $R$ come first, the proof of @thm:zkpf-inner-product applies.
3. $2 \log_2 1024 = 20$ group elements and 2 numbers, against $2 \cdot 1024 = 2048$ numbers.
:::

::: answer chk:zkpf-kzg
1. $y = f(1) = 6$, and $f - 6 = X^2 + 3X - 4 = (X - 1)(X + 4)$, so $q = X + 4$ and $\pi = q(6)P = 10P$. The left exponent is $5 - 6 \equiv 16$, and the right exponent is $10 \cdot (6 - 1) = 50 \equiv 16 \pmod{17}$.
2. The prover sends $\pi' = \frac{f(s) - 0}{s - 4} P = 5 \cdot 2^{-1} P = 5 \cdot 9 P = 11P$. Then the left exponent is $5 - 0 = 5$, and the right one is $11 \cdot 2 = 22 \equiv 5 \pmod{17}$.
3. One group element for the commitment and one for the proof, with the value $y$, against 1001 coefficients.
:::

## Exercises

::: solution exr:zkpf-hand-run
The edges of $G_0$ are $01, 12, 23$, so $G_1$ has $\{2, 0\}, \{0, 3\}, \{3, 1\}$. The copy $H = \pi(G_0)$ has $\{3, 1\}, \{1, 0\}, \{0, 2\}$. For $c = 0$ the prover sends $\pi$, and $\pi(G_0) = H$ by construction. For $c = 1$ it sends $\psi = \pi \circ \sigma^{-1}$. Here $\sigma^{-1}$ sends $0, 1, 2, 3$ to $1, 3, 0, 2$, so $\psi = (\pi(1), \pi(3), \pi(0), \pi(2)) = (1, 2, 3, 0)$. Then $\psi$ sends the edges of $G_1$ to $\{3, 1\}, \{1, 0\}, \{0, 2\}$, which are the edges of $H$.
:::

::: solution exr:zkpf-pedersen-open
Modulo 2039: $\mathrm{Com}(3; 10) = 4^3 \cdot 9^{10} = 107$, $\mathrm{Com}(4; 20) = 843$ and $\mathrm{Com}(7; 30) = 485$. And $107 \cdot 843 \equiv 485$. In general $g^m h^r \cdot g^{m'} h^{r'} = g^{m + m'} h^{r + r'}$, so the product of two boxes is a box of the sum, with the sum of the random numbers.
:::

::: solution exr:zkpf-rounds
We need $(14/15)^k < 2^{-20}$, that is $k > 20 / \log_2(15/14) \approx 200.9$. So 201 rounds are needed. For $2^{-40}$ the bound is about 401.9, and 402 rounds are needed, which is twice the number of rounds up to rounding.
:::

::: solution exr:zkpf-leak
1. The honest prover answers the $b'$ with $H$ isomorphic to $G_{b'}$. So $\mathcal{V}^*$ learns to which of the two graphs $H$ is isomorphic.
2. The real view contains this answer, and it is right with probability 1. Let $\mathcal{S}$ be the simulator, with total variation distance at most $\nu(\lvert x \rvert)$ from the real view. The algorithm runs $\mathcal{S}(x, H)$ and outputs the answer in the simulated view. Its answer is wrong with probability at most $\nu(\lvert x \rvert)$, since the event "the answer is wrong" has probability 0 for the real view. It runs in expected polynomial time, as $\mathcal{S}$ does.
:::

::: solution exr:zkpf-parallel
Let $G_0$ and $G_1$ be non-isomorphic, and fix the copies $H_1, \dots, H_k$ that a prover sends. Each $H_i$ is isomorphic to at most one of $G_0$ and $G_1$. So for each $i$ at most one value $c_i$ has a correct answer, and at most one $c \in \{0, 1\}^k$ has correct answers in all copies. The challenge is uniform and independent of the copies, so the prover passes with probability at most $2^{-k}$.
:::

::: solution exr:zkpf-not-both
Fix $pk$. Let the hiding be perfect, let $c = \mathrm{Com}_{pk}(m; r)$, and let $m'$ be any message. The law of $\mathrm{Com}_{pk}(m'; r')$ for a uniform $r'$ equals the law of $\mathrm{Com}_{pk}(m; r)$, and $c$ has positive probability in the second. So $c = \mathrm{Com}_{pk}(m'; r')$ for some $r'$. The adversary picks $m \ne m'$ and $r$, and searches $R_{pk}$ for $r'$. It returns $(m, r, m', r')$ and wins with probability 1.

Let the binding be perfect. The adversary names $m_0 \ne m_1$ and gets $c$. It searches all pairs $(m, r)$ for an opening of $c$. Exactly one message $m$ has an opening, and it is $m_b$. So it returns the right $b$ with probability 1, and its advantage is $1/2$, the largest possible.
:::

::: solution exr:zkpf-elgamal-commitment
1. A box $(A, B)$ gives $r$ by $A = g^r$, since $g$ has order $q$, and then $g^m = B h^{-r}$ gives $m$ modulo $q$. So each box has openings to one message only.
2. The distinguisher $\mathcal{D}$ gets $(X, Y, Z)$. It gives $h = X$ to $\mathcal{A}$, gets $m_0, m_1$, draws $b$, and sends the box $(Y, g^{m_b} Z)$. It outputs 1 if $\mathcal{A}$ returns $b$. If $Z = g^{uv}$ for $X = g^u$, $Y = g^v$, this is the hiding game with $r = v$. So $\Pr[\mathcal{D} = 1] = \Pr[b' = b]$. If $Z$ is uniform, $g^{m_b} Z$ is uniform and independent of $b$, so $\Pr[\mathcal{D} = 1] = 1/2$. The advantage of $\mathcal{D}$ is $\lvert \Pr[b' = b] - \frac12 \rvert = \delta$.
:::

::: solution exr:zkpf-dleq
Completeness: $g^z = g^{k + ew} = a_1 A^e$, and $h^z = h^{k + ew} = a_2 B^e$.

Special soundness: from $(a, e, z)$ and $(a, e', z')$ with $e \ne e'$, divide the checks: $g^{z - z'} = A^{e - e'}$ and $h^{z - z'} = B^{e - e'}$. Put $w = (z - z')(e - e')^{-1} \bmod q$. Then $A = g^w$ and $B = h^w$.

Simulator: given $e$, draw a uniform $z$ and put $a_1 = g^z A^{-e}$ and $a_2 = h^z B^{-e}$. In an honest run with the challenge $e$, $z = k + ew$ is uniform because $k$ is, and $a$ is the same function of $(e, z)$ by the checks. So both laws are equal. The choice of $a_1$ and $a_2$ solves both checks, so the triple is accepting for every $(h, A, B)$, also when the two logarithms differ.
:::

::: solution exr:zkpf-or
Completeness: the simulated side is accepting by property 3 of @def:zkpf-sigma, also when its statement is false. The honest side is accepting for the challenge $e_b$, and $e_0 + e_1 = e$ by construction.

Special soundness: let $(a_0, a_1)$ have two accepting answers for the challenges $e \ne e'$, with parts $e_0, e_1$ and $e_0', e_1'$. Since $e_0 + e_1 \ne e_0' + e_1'$, some side $i$ has $e_i \ne e_i'$. On that side there are two accepting transcripts with one first message, and the extractor of side $i$ gives a witness for $x_i$.

Simulator: given $e$, draw a uniform $e_0$, put $e_1 = e - e_0$, and run the simulators of both sides on $e_0$ and $e_1$. By property 3 on each side both parts are accepting for every $(x_0, x_1)$, and $e_0 + e_1 = e$. So the output is always accepting.

Same law for both $b$: fix $e$. In an honest run with side $b$, the challenge $e_{1-b}$ is uniform, so $e_b = e - e_{1-b}$ is uniform too. Side $1 - b$ comes from its simulator on $e_{1-b}$. Side $b$ is an honest run with the challenge $e_b$, and it has the law of the simulator of side $b$ on $e_b$. So the transcript has the law of the simulator above, and this law does not depend on $b$.
:::

::: solution exr:zkpf-schwartz-zippel
For $m = 1$ a nonzero polynomial of degree at most $d$ has at most $d$ roots (@prop:idom-roots), so a uniform $r \in S$ is a root with probability at most $d / \lvert S \rvert$. Let $m > 1$, and write $f = \sum_{i=0}^{k} f_i X_m^i$, with $f_i$ in the first $m - 1$ variables and $f_k \ne 0$. Then $f_k$ has degree at most $d - k$. Let $r = (r', r_m)$ be uniform. By induction, $f_k(r') = 0$ with probability at most $(d - k)/\lvert S \rvert$. If $f_k(r') \ne 0$, then $f(r', X_m)$ is a nonzero polynomial of degree $k$ in one variable, and $r_m$ is independent of $r'$. So $f(r) = 0$ with probability at most $k / \lvert S \rvert$ in this case. Together, $\Pr[f(r) = 0] \le (d - k)/\lvert S \rvert + k/\lvert S \rvert = d/\lvert S \rvert$.
:::

::: solution exr:zkpf-compute
Each try guesses $c'$ uniformly and independently of $H$, so it is kept with probability $1/2$, whatever $\mathcal{V}^*$ asks. The number of tries in a round is geometric with mean 2 and variance 2. So 10000 rounds take about 20000 tries, give or take about $\sqrt{20000} \approx 141$. The path has 12 copies, and the kept $H$ is uniform among them. Each copy comes about $10000/12 \approx 833$ times, give or take $\sqrt{10000 \cdot \frac{1}{12} \cdot \frac{11}{12}} \approx 28$. Six of the 12 copies contain the edge $01$, so the verifier asks $c = 1$ in about half of the rounds.
:::

::: solution exr:zkpf-squares
1. Here $x = 100 \bmod 77 = 23$ and $a = 16$. The answer is $z = 4 \cdot 10 = 40$. The check: $40^2 = 1600 \equiv 60$ and $16 \cdot 23 = 368 \equiv 60 \pmod{77}$.
2. The verifier rejects a first message $a$ that is not a unit. From $(a, 0, z_0)$ and $(a, 1, z_1)$ we get $z_0^2 = a$ and $z_1^2 = a x$. Then $z_0$ is a unit, and $(z_1 z_0^{-1})^2 = x$. The simulator guesses $c'$, draws a uniform unit $z$, and puts $a = z^2 x^{-c'}$. It runs $\mathcal{V}^*$ on $a$, and keeps the try if the answer is $c'$. Squaring maps the units onto the squares, four to one, so $z^2$ is a uniform square. Multiplication by the square $x^{-c'}$ permutes the squares, so $a$ is a uniform square whatever $c'$ is. So a try is kept with probability $1/2$. Given $a$ and $c$, the honest $z = k w^c$ is uniform among the four square roots of $a x^c$, since $k$ is uniform among the roots of $a$. The simulated $z$ has the same law.
3. If $x$ is not a unit, the verifier rejects. If $x$ is a unit and not a square, each $a$ has an answer for at most one $c$, by part 2. So a round passes with probability at most $1/2$, and $k$ rounds with $2^{-k}$, as in Section 9.1. Zero knowledge follows round by round, as in the proof of @thm:zkpf-graph-isomorphism.
:::

::: solution exr:zkpf-weak-fs
1. Put $A = (g^z a_1^{-1})^{e^{-1}} = g^{(z - k_1)/e}$ and $B = (h^z a_2^{-1})^{e^{-1}} = h^{(z - k_2)/e}$. Then $a_1 A^e = g^{k_1} g^{z - k_1} = g^z$, and in the same way $a_2 B^e = h^z$. So the check passes. The two logarithms $(z - k_1)/e$ and $(z - k_2)/e$ differ modulo $q$, since $k_1 \ne k_2$. With $h \ne 1$, the statement $\log_g A = \log_h B$ is false.
2. The proof uses that, for a fixed false $x$ and a fixed $a$, one value $H(x, a)$ is uniform and must hit one good challenge. With $e = H(a)$, one value of the oracle serves every statement. By part 1, every $e \ne 0$ is a good challenge for some false statement, chosen after $e$ is known. So the union bound over the queries no longer applies.
:::

::: solution exr:zkpf-vote
1. Modulo 2039, the boxes are $(522, 701)$, $(1458, 1734)$ and $(1297, 1020)$. Their product is $(1009, 145)$. It is the box of $v = 2$ with $r = 300 + 17 + 600 = 917$.
2. $D = 1009^{456} \bmod 2039 = 1156$, and $C_2 D^{-1} = 145 \cdot 1156^{-1} \bmod 2039 = 16 = 4^2$. The search through $4^0, 4^1, 4^2, 4^3$ finds the sum 2.
3. The authority proves $\log_g h = \log_{C_1} D$, a statement of equal logarithms with the generators $g$ and $C_1$ and the witness $x$. The protocol @eq:zkpf-dleq with the transform of Section 9.6 makes a proof of one message. By @thm:zkpf-fiat-shamir it can be simulated from the statement, so it shows nothing about $x$ beyond the statement. If it passes, then $D = C_1^x$, and $C_2 D^{-1} = g^{\text{sum}}$ is the right decryption.
:::

::: solution exr:zkpf-naor
Binding: openings of one commitment to both bits mean $G(s) = G(s') \oplus \rho$ for some seeds $s, s'$, that is $\rho \in \{G(s) \oplus G(s') : s, s'\}$. This set has at most $2^{2n}$ elements. A uniform $\rho$ of $3n$ bits lies in it with probability at most $2^{2n} / 2^{3n} = 2^{-n}$.

Hiding: let $\mathcal{A}$ have advantage $\delta$ in the hiding game. The distinguisher $\mathcal{D}$ gets $y \in \{0, 1\}^{3n}$. It draws $\rho$ and gives it to $\mathcal{A}$. It gets $m_0, m_1$, draws $b$, and sends $y$ if $m_b = 0$ and $y \oplus \rho$ if $m_b = 1$. It outputs 1 if $\mathcal{A}$ returns $b$. If $y = G(s)$ for a uniform $s$, this is the hiding game, and $\Pr[\mathcal{D} = 1] = \Pr[b' = b]$. If $y$ is uniform, the commitment is uniform and independent of $b$, so $\Pr[\mathcal{D} = 1] = 1/2$. So $\mathcal{D}$ has advantage $\delta$, and $\delta$ is negligible when $G$ is secure.
:::

::: solution exr:zkpf-gmw-parallel
1. The boxes bind perfectly for every key that the verifier accepts, so copy $i$ fixes a map $\chi_i'$ from the vertices to the colors, as in the proof of @thm:zkpf-coloring. If the graph has no 3-coloring, each $\chi_i'$ has a bad edge. The $k$ edges of the verifier are uniform and independent of the boxes. So all $k$ copies pass with probability at most $(1 - 1/\lvert E \rvert)^k$.
2. The simulator for the honest verifier draws the $k$ edges first. In copy $i$ it draws a new key and gives the two ends of edge $i$ two distinct uniform colors and all other vertices the color 1. Then it makes the boxes and opens the asked ends. In a real run, the opened pair in each copy is also a uniform pair of distinct colors, because of the new $\tau$. The two views differ only in the boxes that are not opened, $k(n - 2)$ of them. A hybrid argument over these boxes, as in the proof of @thm:zkpf-coloring, turns a distinguisher with advantage $\Delta$ into an adversary in the hiding game for one box. This adversary has the advice $(x, w)$ and advantage at least $\Delta / (2k(n - 2))$.
3. A verifier that computes its edges from the boxes asks for edges that the simulator cannot know before it makes the boxes. The simulator must guess all $k$ edges at once. By hiding, its boxes do not show its guesses, so the $k$ guesses are all right with probability about $\lvert E \rvert^{-k}$. So it needs about $\lvert E \rvert^k$ tries, which is not polynomial when $k$ grows with $\lvert x \rvert$.
:::

::: solution exr:zkpf-bulletproofs
1. For $v = \sum_{i=0}^{n-1} a_i 2^i$ with digits $a_i \in \{0, 1\}$, $v = \langle \mathbf{a}, \mathbf{2}^n \rangle$, and $a_i(a_i - 1) = 0$ since $a_i$ is 0 or 1. Conversely, if each $a_i (a_i - 1) = 0$ in $\mathbb{Z}/q\mathbb{Z}$, then each $a_i$ is 0 or 1, and $v < 2^n$ for $2^n < q$.
2. Put $c_i = a_i (a_i - 1)$. Then $p(Y) = \sum_{i=0}^{n-1} c_i Y^i$ is a nonzero polynomial of degree at most $n - 1$. By @prop:idom-roots it has at most $n - 1$ roots, so $p(y) = 0$ for a uniform $y$ with probability at most $(n - 1)/q < n/q$. So the $n$ conditions become one condition, which a single inner product can express.
3. The argument on vectors of length $n$ sends $L$ and $R$ in each of $\log_2 n$ rounds, so the range proof sends $2 \log_2 n$ group elements and a fixed number more. With Pedersen boxes, the $n$ proofs by @alg:zkpf-or send for each digit its box $C_i$ and a first message of two elements, for the logarithms of $C_i$ and $C_i g^{-1}$ to the base $h$. That is $3n$ group elements. For $n = 64$ this is 192, against 12 and a fixed number.
:::

::: solution exr:zkpf-lean
```lean
example {F : Type*} [Field F] [Fintype F] [DecidableEq F]
    (p : Polynomial F) (hp : p ≠ 0) :
    (Finset.univ.filter (fun x => p.eval x = 0)).card ≤ p.natDegree := by
  calc (Finset.univ.filter (fun x => p.eval x = 0)).card
      ≤ p.roots.toFinset.card := by
        apply Finset.card_le_card
        intro x hx
        rw [Finset.mem_filter] at hx
        rw [Multiset.mem_toFinset, Polynomial.mem_roots hp]
        exact hx.2
    _ ≤ Multiset.card p.roots := Multiset.toFinset_card_le _
    _ ≤ p.natDegree := Polynomial.card_roots' p
```
Each zero of $p$ is a root, so the set of zeros lies in the set of roots, which is the multiset of roots without repeats. That set has at most as many elements as the multiset, and `Polynomial.card_roots'` bounds the multiset by the degree. The hypothesis $p \ne 0$ is needed for `Polynomial.mem_roots`: the zero polynomial has the empty multiset of roots in Mathlib, but every point is a zero.
:::
