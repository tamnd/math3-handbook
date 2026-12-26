---
title: Solutions
---

## Check yourself

::: answer chk:owfn-opening
1. With $z_{k+3} = c_0 z_k + c_1 z_{k+1} + c_2 z_{k+2}$ the bits $001011$ give $c_2 = 0$, $c_1 = 1$ and $c_0 + c_2 = 1$. So $c = (1, 1, 0)$ and $z_{k+3} = z_k + z_{k+1}$. The next two bits are $z_6 = z_3 + z_4 = 1$ and $z_7 = z_4 + z_5 = 0$.
2. By @eq:owfn-far, $\Delta(G(s), u) \ge 1 - 2^{\lambda - \lambda - 10} = 1 - 2^{-10}$.
3. The definition asks for every efficient distinguisher, and one hundred fixed tests are only one hundred distinguishers. The register of @ex:owfn-register passes many counts and fails one test of linear algebra.
:::

::: answer chk:owfn-one-way
1. No. The adversary returns any word of the length $\lambda$, which it reads from $1^\lambda$. Each such word is a preimage of $0^\lambda$, so it always wins.
2. The roots are $\pm 2$ modulo 7 and $\pm 2$ modulo 11. The Chinese remainder theorem gives $2$, $75$, $9$ and $68$. Only $9 = 3^2$ is a square. The others are not squares modulo 7 or modulo 11, since $-2 \equiv 5$ is no square modulo 7 and $2$ is no square modulo 11.
3. No. The constant $2^{-20}$ is not negligible, because it is not below $\lambda^{-21}$ for large $\lambda$.
:::

::: answer chk:owfn-hard-core
1. For uniform $x$ the bit $x_\lambda$ is independent of $f(x) = x_1 \cdots x_{\lambda - 1}$. So each adversary returns $x_\lambda$ with probability exactly $\frac12$, and its advantage is 0. But $f$ is not one-way: the word $y\,0$ is a preimage of $y$. A hard-core bit does not make a function one-way.
2. $\ell = \lceil \log_2(2 \cdot 256/0.0001 + 1) \rceil = \lceil \log_2 5120001 \rceil = 23$, since $2^{22} = 4194304$ and $2^{23} = 8388608$. Each bit gets $2^{23} - 1 = 8388607$ votes.
3. They are not independent: the third word is determined by the first two. They are pairwise independent: each pair consists of two independent uniform words, as the proof of @thm:owfn-goldreich-levin shows with $J = \{1\}$, $J' = \{1, 2\}$ and the other pairs in the same way.
:::

::: answer chk:owfn-generators
1. In the step that says that $f(s) \,\|\, u$ is uniform on $\{0, 1\}^{\lambda + 1}$. A bijection sends the uniform law to the uniform law.
2. The output has $\ell + \lambda = 3\lambda$ bits, so the chain has $\ell = 2\lambda$ steps. The loss is $2\lambda$.
3. Yes. Flipping every bit is an efficient bijection, and it sends the uniform law to the uniform law. Rule 2 of @prop:secd-indist-equivalence applies. In exact form, a distinguisher against the new function flips its input and runs a distinguisher against $G$, with the same advantage.
:::

::: answer chk:owfn-next-bit
1. The predictor names the position $\ell(\lambda)$, and it returns the xor of the bits $z_1, \ldots, z_{\ell - 1}$ that it sees.
2. By part 2 of @thm:owfn-next-bit it has the advantage $2^{-10}/2^{20} = 2^{-30}$.
3. $s_0 = 9$, $s_1 = 81 - 77 = 4$, $s_2 = 16$, $s_3 = 256 - 231 = 25$ and $s_4 = 625 - 616 = 9$. The bits $z_i = s_i \bmod 2$ for $i = 0, 1, 2, 3$ are $1, 0, 0, 1$. The states repeat with the period 4, so the toy modulus is useless.
:::

::: answer chk:owfn-functions
1. $F_k(0^\lambda) \oplus F_k(1^\lambda) = k \oplus k \oplus 1^\lambda = 1^\lambda$ for each key. The adversary returns 1 if the xor of the two answers is $1^\lambda$. A random function gives two independent uniform answers, and their xor is $1^\lambda$ with probability $2^{-\lambda}$. The advantage is $1 - 2^{-\lambda}$.
2. The path of $011$ goes left to $\mathtt{68}$, right to $\mathtt{a9}$ and right to $\mathtt{8e}$, so $F_k(011) = \mathtt{8e}$. The path of $110$ goes right to $\mathtt{48}$, right to $\mathtt{bd}$ and left to $\mathtt{68}$, so $F_k(110) = \mathtt{68}$.
3. Each inner node needs one call, which gives both of its children. There are $1 + 2 + \cdots + 2^{n-1} = 2^n - 1$ inner nodes.
:::

::: answer chk:owfn-permutations
1. There are $4! = 24$ permutations and $4^4 = 256$ functions.
2. $\Phi_0(L, R) = (R, L)$ exchanges the halves. Two such rounds give the identity.
3. The bound is $q(q-1)/2^{129}$, which is about $2^{-49}$ for $q^2 \approx 2^{80}$, so for $q \approx 2^{40}$.
:::

::: answer chk:owfn-luby-rackoff
1. All queries are different. If $R_i = R_j$, then $L_i \ne L_j$, and $X_i \oplus X_j = L_i \oplus L_j \oplus f_1(R_i) \oplus f_1(R_j) = L_i \oplus L_j \ne 0$.
2. Half a block has $n = 128$ bits, and $q(q-1)/2^{128} \approx 2^{80 - 128} = 2^{-48}$.
3. All five. A secure generator gives a one-way function (@exr:owfn-generator-one-way), a pseudorandom function gives a generator, and a pseudorandom permutation gives a pseudorandom function. A one-way permutation is a one-way function.
:::

## Exercises

::: solution exr:owfn-taps
The bits are $z_0, \ldots, z_7 = 1, 0, 0, 0, 1, 1, 1, 1$. The four equations of @eq:owfn-recurrence for $k = 0, 1, 2, 3$ are $c_0 = 1$, $c_3 = 1$, $c_2 + c_3 = 1$ and $c_1 + c_2 + c_3 = 1$. So $c = (1, 0, 0, 1)$, and $z_{k+4} = z_k + z_{k+3}$. The feedback polynomial is $x^4 + x^3 + 1$.

The next bits are $z_8 = z_4 + z_7 = 0$, $z_9 = z_5 + z_8 = 1$, $z_{10} = z_6 + z_9 = 0$ and $z_{11} = z_7 + z_{10} = 1$, so $0101$. Four more steps give $z_{12}, \ldots, z_{15} = 1, 0, 0, 1$, and then $z_{15}, \ldots, z_{18} = 1, 0, 0, 0$, the start state again. The state $(z_{15}, \ldots, z_{18})$ is the state $(z_0, \ldots, z_3)$, so the period divides 15. It is not 1 or 3, since $z_3 \ne z_0$, and it is not 5, since $z_6 \ne z_1$. So the period is 15.
:::

::: solution exr:owfn-integer-square
Let $y = x^2$ with $0 \le x < 2^\lambda$. The inverter finds the bits of $x$ from the highest to the lowest. It starts with $a = 0$. For $i = \lambda - 1, \ldots, 0$ it sets $a \gets a + 2^i$ if $(a + 2^i)^2 \le y$. Each step keeps the property that $a$ is the largest number with the bits found so far and $a^2 \le y$. At the end $a$ is the integer square root of $y$, which is $x$. This takes $\lambda$ squarings of numbers below $2^\lambda$.

The inverter uses the order of the integers: $x \le z$ exactly when $x^2 \le z^2$ for $x, z \ge 0$. The reduction modulo $N$ destroys this order. The size of $x^2 \bmod N$ says nothing about the size of $x$, and four numbers in $\{1, \ldots, N - 1\}$ have the same square. Square roots modulo $N$ are as hard as the factors of $N$, as the text says.
:::

::: solution exr:owfn-feistel-numbers
$g_1(11) = 34 \equiv 2$, so the first round gives $(11, 6 \oplus 2) = (11, 4)$. $g_2(4) = 21 \equiv 5$, so the second round gives $(4, 11 \oplus 5) = (4, 14)$.

Backward with @eq:owfn-feistel-inverse, $(4, 14)$ goes to $(14 \oplus g_2(4), 4) = (14 \oplus 5, 4) = (11, 4)$ and then to $(4 \oplus g_1(11), 11) = (4 \oplus 2, 11) = (6, 11)$.

The map $g_2$ is not a bijection: $g_2(r) = g_2(16 - r)$, for example $g_2(1) = g_2(15) = 6$. The network is still a bijection, by @prop:owfn-feistel.
:::

::: solution exr:owfn-feistel
For $(A, B) = \Phi_f(L, R) = (R, L \oplus f(R))$ the map of @eq:owfn-feistel-inverse gives $(B \oplus f(A), A) = (L \oplus f(R) \oplus f(R), R) = (L, R)$. In the other order, for any $(A, B)$, the block $(L, R) = (B \oplus f(A), A)$ has $\Phi_f(L, R) = (A, B \oplus f(A) \oplus f(A)) = (A, B)$. So the two maps are inverse to each other, and $\Phi_f$ is a bijection. A composition of bijections is a bijection, and $(\Phi_{f_r} \circ \cdots \circ \Phi_{f_1})^{-1} = \Phi_{f_1}^{-1} \circ \cdots \circ \Phi_{f_r}^{-1}$.

Now $\tau\, \Phi_f\, \tau (A, B) = \tau\, \Phi_f(B, A) = \tau(A, B \oplus f(A)) = (B \oplus f(A), A) = \Phi_f^{-1}(A, B)$. Since $\tau \tau$ is the identity,
$$ \Phi_{f_1}^{-1} \circ \cdots \circ \Phi_{f_r}^{-1} = \tau \Phi_{f_1} \tau \circ \tau \Phi_{f_2} \tau \circ \cdots \circ \tau \Phi_{f_r} \tau = \tau\, \Phi_{f_1} \circ \cdots \circ \Phi_{f_r}\, \tau . $$
:::

::: solution exr:owfn-two-rounds
*Part 1.* The adversary asks any block $(L, R)$ and returns 1 if the left half of the answer is $R$. One round answers $(R, L \oplus f(R))$, so it returns 1 always. A uniform permutation answers with a uniform block, and $2^n$ of the $2^{2n}$ blocks have the left half $R$. So it returns 1 with probability $2^{-n}$, and the advantage is $1 - 2^{-n}$.

*Part 2.* After two rounds the block $(L, R)$ goes to $(A, B)$ with $A = L \oplus f_1(R)$. For $(L', R)$ the left half is $A' = L' \oplus f_1(R)$, so $A \oplus A' = L \oplus L'$ for all round functions. The adversary returns 1 if this holds, so it returns 1 always for the network.

For a uniform permutation $P$, fix the first answer $P(L, R) = (A, B)$. The second answer is uniform among the other $2^{2n} - 1$ blocks. The test passes exactly when its left half is $A \oplus L \oplus L'$. This half differs from $A$, so all $2^n$ blocks with it are among the other blocks. The test passes with probability exactly $2^n/(2^{2n} - 1)$, which gives @eq:owfn-two-rounds. For $n = 4$ this is $16/255$.
:::

::: solution exr:owfn-switching
A repeated query gets the old answer in both worlds. Let $\mathcal{D}'$ run $\mathcal{D}$ and answer a repeated query from its own table. Then $\mathcal{D}'$ asks only different queries, at most $q$ of them, and it returns 1 with the same probabilities as $\mathcal{D}$ in both worlds. So we may assume that all queries are different.

Both games run on the same random choices: those of $\mathcal{D}$, uniform words $y_1, \ldots, y_q \in S$, and new uniform draws when game $\mathsf{P}$ needs them. Query $i$ is answered as follows.

- In game $\mathsf{R}$ the answer is $y_i$.
- In game $\mathsf{P}$ the answer is $y_i$ if $y_i$ differs from all earlier answers. Otherwise the answer is a new uniform element among the values that are not yet answers.

In game $\mathsf{R}$ the answers to different queries are independent and uniform, so it is the world of $R$. In game $\mathsf{P}$, given all that came before, the answer $i$ is uniform on the $N - i + 1$ unused values. If $y_i$ is unused, it is uniform on these values, and otherwise the new draw is. These are the answers of a uniform permutation at different points, so game $\mathsf{P}$ is the world of $P$.

Let $F$ be the event that some $y_i$ equals some $y_j$ with $j < i$. Until $F$ happens both games answer with the words $y_i$, so $\mathcal{D}$ asks the same queries in both. Outside $F$ the two games are the same run, and $\mathcal{D}$ returns the same bit in both. By @lem:secd-difference the difference of the two probabilities is at most $\Pr[F]$. The word $y_i$ is uniform and independent of $y_1, \ldots, y_{i-1}$, so $\Pr[y_i \in \{y_1, \ldots, y_{i-1}\}] \le (i-1)/N$. The union bound gives
$$ \Pr[F] \le \sum_{i=1}^{q} \frac{i - 1}{N} = \frac{q(q-1)}{2N} . $$
:::

::: solution exr:owfn-copy-bit
The distinguisher gets a word $w\,c$ with $w$ of $\ell(\lambda)$ bits and one more bit $c$. It returns 1 if $c = w_1$. On $G'(s)$ it returns 1 always. On a uniform word of $\ell + 1$ bits the bit $c$ is independent of $w$, so it returns 1 with probability $\frac12$. The advantage is $\frac12$.

For $G'(s) = G(s) \,\|\, \beta(G(s))$ the distinguisher returns 1 if $c = \beta(w)$. It runs in polynomial time, since $\beta$ does. The same count gives the advantage $\frac12$, which is not negligible. So $G'$ is not secure, although its first $\ell$ bits are pseudorandom. A bit that is a function of the visible bits is never random.
:::

::: solution exr:owfn-generator-one-way
$G$ is computed in polynomial time. Let $\mathcal{A}$ be an inverter for $G$. The distinguisher $\mathcal{D}$ gets $1^\lambda$ and $w$ of $2\lambda$ bits. It computes $x' = \mathcal{A}(1^\lambda, w)$ and returns 1 if $G(x') = w$.

On $w = G(s)$ for a uniform $s$ this is the inversion game, so $\mathcal{D}$ returns 1 with probability $\Pr[\mathcal{A} \text{ wins}]$. On a uniform $w$ it returns 1 only if $w$ is a value of $G$ on a word of $\lambda$ bits. Words of other lengths have values of other lengths. There are at most $2^\lambda$ such values among $2^{2\lambda}$ words, so this has probability at most $2^{-\lambda}$. Hence
$$ \mathrm{Adv}(\mathcal{D}) \ge \Pr[\mathcal{A} \text{ wins}] - 2^{-\lambda} . $$
$\mathcal{D}$ runs $\mathcal{A}$ one time and $G$ one time. If $\mathcal{A}$ is efficient, so is $\mathcal{D}$, and its advantage is negligible. So $\Pr[\mathcal{A} \text{ wins}]$ is negligible too.
:::

::: solution exr:owfn-prefix
*Part 1.* Let $n \ge 2$. The adversary asks $0$ and $00$ and gets $a$ and $b$. It returns 1 if $b = G_0(a)$. For $F_k$ this always holds, since $F_k(00) = G_0(G_0(k)) = G_0(F_k(0))$. For a random function $b$ is uniform and independent of $a$, so it holds with probability $2^{-\lambda}$. The advantage is $1 - 2^{-\lambda}$.

*Part 2.* The world $K_j$ gives uniform labels to the nodes at depth $j$ and computes only the labels below them. A query $x$ with $\lvert x \rvert < j$ asks for a label above depth $j$, and $K_j$ has no answer for it. Let $K_j$ answer such a query with a new uniform word. Then $K_n$ is the world of a random function, but $K_{j,0}$ no longer gives the answers of $K_{j-1}$. In $K_{j-1}$ the answer to a query of length $j - 1$ is a label $s$, and its children have the labels $G_0(s)$ and $G_1(s)$. In $K_{j,0}$ the answer is a new word with no relation to them. The adversary of part 1 sees exactly this difference. The proof needs that each query is a leaf at depth $n$.

*Part 3.* The word $e(x)$ has exactly $n$ bits and ends with a 1 followed by zeros. Remove the zeros at the end and then the last 1, and $x$ is back. So $e$ is injective. Let $\mathcal{D}$ attack $x \mapsto F_k(e(x))$ on words of fewer than $n$ bits. The adversary $\mathcal{D}'$ against $F$ on words of $n$ bits runs $\mathcal{D}$ and answers each query $x$ with its own oracle at $e(x)$. With $F_k$ as oracle, $\mathcal{D}$ sees $F_k(e(x))$. With a random function $R$, it sees $R(e(x))$. Different $x$ give different points $e(x)$, so these are independent uniform words: the answers of a random function on the short words. So $\mathrm{Adv}(\mathcal{D}') = \mathrm{Adv}(\mathcal{D})$, with the same number of queries, and @thm:owfn-ggm applies.
:::

::: solution exr:owfn-affine
*Part 1.* Write blocks as vectors $z = (L, R)$ in $\mathbb{F}_2^{2n}$. Then $\Phi_{f_i}(z) = A_i z \oplus d_i$ with the linear map $A_i(L, R) = (R, L \oplus M_i R)$ and $d_i = (0, c_i)$. A composition of affine maps is affine, so the network is $P(z) = B z \oplus d$ with a linear $B$ and $d = P(0)$. Then
$$ P(x \oplus y) = Bx \oplus By \oplus d = (Bx \oplus d) \oplus (By \oplus d) \oplus d = P(x) \oplus P(y) \oplus P(0) . $$

*Part 2.* Take two different nonzero blocks $u$ and $v$. The adversary asks $0$, $u$, $v$ and $u \oplus v$, four different blocks, and returns 1 if $P(u \oplus v) = P(u) \oplus P(v) \oplus P(0)$. For each network it returns 1, by part 1. For a uniform permutation the values $P(0)$, $P(u)$ and $P(v)$ are different. The target $t = P(u) \oplus P(v) \oplus P(0)$ is none of them: $t = P(0)$ would give $P(u) = P(v)$, and $t = P(u)$ would give $P(v) = P(0)$, and $t = P(v)$ in the same way. Given the first three answers, $P(u \oplus v)$ is uniform on the other $2^{2n} - 3$ blocks, so it equals $t$ with probability exactly $1/(2^{2n} - 3)$. The advantage is $1 - 1/(2^{2n} - 3)$.

*Part 3.* @thm:owfn-luby-rackoff assumes that the round functions are pseudorandom. Affine functions are not: the queries $0$, $u$, $v$ and $u \oplus v$ to $f$ show $f(u \oplus v) = f(u) \oplus f(v) \oplus f(0)$, which a random function satisfies with probability $2^{-n}$. Many rounds do not repair a weak round function.
:::

::: solution exr:owfn-stretch
For $0 \le i \le \ell$ let $H_i$ be the word $u_1 \cdots u_i\, z_{i+1} \cdots z_\ell \,\|\, s_\ell$, where $u_1, \ldots, u_i$ are fair bits, $s_i$ is a uniform state, and $z_{j}$ and $s_j$ for $j > i$ follow from $s_i$ by the chain. All of these are independent. Then $H_0 = G^\ell(s)$, and $H_\ell$ is a uniform word of $\ell + \lambda$ bits.

The distinguisher $\mathcal{B}$ gets a word $w = s' \,\|\, c$ of $\lambda + 1$ bits. It draws $I$ uniformly from $\{1, \ldots, \ell\}$ and fair bits $u_1, \ldots, u_{I-1}$. It puts $z_I = c$ and $s_I = s'$, and it computes $z_{I+1}, \ldots, z_\ell$ and $s_\ell$ from $s_I$ with $\ell - I \le \ell - 1$ runs of $G$. It returns the bit of $\mathcal{D}$ on
$$ u_1 \cdots u_{I-1}\, z_I\, z_{I+1} \cdots z_\ell \,\|\, s_\ell . $$

Fix $I = i$. If $w = G(s)$ for a uniform $s$, then $s$ plays the part of a uniform state $s_{i-1}$, and the word has the law $H_{i-1}$. If $w$ is uniform, then $z_i$ is a fair bit and $s_i$ is a uniform state, independent of each other, and the word has the law $H_i$. Let $\pi_i = \Pr[\mathcal{D}(H_i) = 1]$. Then
$$ \Pr[\mathcal{B}(G(s)) = 1] - \Pr[\mathcal{B}(u) = 1] = \frac1\ell \sum_{i=1}^{\ell} (\pi_{i-1} - \pi_i) = \frac{\pi_0 - \pi_\ell}{\ell} . $$
The absolute value is $\mathrm{Adv}(\mathcal{D})/\ell$, exactly. If $\mathcal{D}$ is efficient, so is $\mathcal{B}$, and $\mathrm{Adv}(\mathcal{D}) = \ell\, \mathrm{Adv}(\mathcal{B})$ is negligible.
:::

::: solution exr:owfn-first-bit
*Part 1.* Take inputs of $2m$ bits with halves $x_1, x_2$ of $m$ bits. Inputs of odd length have a first part that is one bit shorter, and the argument is the same. Let $\mathcal{A}$ invert $f$ with probability $\delta$. An inverter for $h$ gets $y = h(x_2)$, draws $x_1$, and runs $\mathcal{A}$ on $(x_1, y)$. This input has the law of $f(x_1, x_2)$. If $\mathcal{A}$ returns $(x_1', x_2')$ with $f(x_1', x_2') = (x_1, y)$, then $h(x_2') = y$. So the inverter for $h$ wins with probability $\delta$, and $\delta$ is negligible for each efficient $\mathcal{A}$. The first bit of the input is the first bit of the value, so an adversary returns it and wins always, with the advantage $\frac12$.

*Part 2.* Let $\mathcal{A}$ invert $f$ with probability $\delta$. An inverter $\mathcal{B}$ for $g$ gets $y = g(x)$, draws $a$ uniformly from $\{1, \ldots, n\}$ and a fair bit $c$, and runs $\mathcal{A}$ on $(y, a, c)$. If $\mathcal{A}$ returns $(x', a')$ with $f(x', a') = (y, a, c)$, then $\mathcal{B}$ returns $x'$, and $g(x') = y$. The bit $c$ equals $x_a$ with probability $\frac12$, independent of $x$ and $a$. Given $c = x_a$, the input of $\mathcal{A}$ has the law of $f(x, a)$. So $\Pr[\mathcal{B} \text{ wins}] \ge \frac12 \delta$, and $f$ is one-way.

Fix $i$. The adversary sees $(y, a, c)$. If $a = i$ it returns $c = x_i$, and otherwise it returns a fair bit. It is right with probability $\frac1n \cdot 1 + (1 - \frac1n) \cdot \frac12 = \frac12 + \frac{1}{2n}$. So no fixed bit $x_i$ is hard-core of $f$, when $n$ is a polynomial in $\lambda$.
:::

::: solution exr:owfn-inner-loop
*Part 1.* The words $r$ and $r \oplus e_i$ are both uniform. Each answer is wrong with probability at most $0.1$, so both are right with probability at least $0.8$, by the union bound. Then the xor is $\langle x, r \rangle \oplus \langle x, r \oplus e_i \rangle = x_i$ by @eq:owfn-linear.

*Part 2.* One vote draws a new $r$ and asks two questions. Different votes are independent, and each is right with probability at least $\frac12 + 0.3$. By @thm:secd-amplify the majority of $k$ votes is wrong with probability at most $e^{-2 \cdot 0.09\, k} = e^{-0.18k}$. By the union bound all $n$ bits are right with probability at least $1 - n e^{-0.18k}$. This is at least $0.9$ when $k \ge \ln(10n)/0.18$. For $n = 128$, $\ln 1280/0.18 = 39.75$, so $k = 40$, with $128\, e^{-7.2} = 0.096$. The loop asks $2kn = 10240$ questions.

*Part 3.* Both answers are right with probability at least $1 - 2(\frac12 - \varepsilon) = 2\varepsilon$, and $2\varepsilon \le \frac12$. This bound does not make the vote right more often than wrong, and some oracles reach it. For example, let the oracle answer $\langle x, r \rangle$ when $r_i = 0$, and also for a set of words with $r_i = 1$ that is a fraction $\varepsilon$ of all words. For the other words it answers wrong. It is right for $\frac12 + \varepsilon$ of the words. A vote uses the pair $r$ and $r \oplus e_i$, one word with $r_i = 0$ and one with $r_i = 1$. The xor is right exactly when the second word is in the set, so with probability $2\varepsilon$. For $\varepsilon < \frac14$ the majority tends to the wrong bit, and for $\varepsilon = \frac14$ it says nothing.
:::

::: solution exr:owfn-three-rounds
*Part 1.* With @eq:owfn-three-rounds, $X_1 = L_1 \oplus f_1(R)$ and $X_2 = L_2 \oplus f_1(R)$, so $X_1 \oplus X_2 = L_1 \oplus L_2$. The inverse of three rounds takes $(Y', Z')$ to $X' = Z' \oplus f_3(Y')$, $R' = Y' \oplus f_2(X')$ and $L' = X' \oplus f_1(R')$, and returns $(L', R')$. For $(Y', Z') = (Y_2, Z_2 \oplus L_1 \oplus L_2)$ we get
$$ X' = Z_2 \oplus f_3(Y_2) \oplus L_1 \oplus L_2 = X_2 \oplus L_1 \oplus L_2 = X_1 , $$
and then $R' = Y_2 \oplus f_2(X_1) = Y_2 \oplus Y_1 \oplus R$, since $Y_1 = R \oplus f_2(X_1)$.

*Part 2.* The adversary returns 1 if the right half of the third answer is $R \oplus Y_1 \oplus Y_2$. Let $P$ be a uniform permutation, and let $c = (Y_2, Z_2 \oplus L_1 \oplus L_2)$. Since $L_1 \ne L_2$, $c$ is not the second answer. It is the first answer with probability at most $1/(2^{2n} - 1)$, since the first answer is uniform on the blocks other than the second one. Otherwise $P^{-1}(c)$ is uniform on the $2^{2n} - 2$ blocks other than the two queries, and at most $2^n$ of them have the right half $R \oplus Y_1 \oplus Y_2$. So the test passes with probability at most
$$ \frac{1}{2^{2n} - 1} + \frac{2^n}{2^{2n} - 2} \le 2^{-n} + \frac{2^n}{2^{2n-1}} = 3 \cdot 2^{-n} , $$
since $2^{2n} - 1 \ge 2^n$ and $2^{2n} - 2 \ge 2^{2n-1}$ for $n \ge 1$. The network passes always. The advantage is at least $1 - 3 \cdot 2^{-n}$, which is not negligible. So three rounds with any round functions are not a strong pseudorandom permutation.

*Part 3.* With four rounds an inverse query $(Z', W')$ first computes $Y' = W' \oplus f_4(Z')$. The attack needs $Y' = Y_2$ together with a known change of the third input. If $Z' = Z_2$, then any change of $W'$ changes $Y'$, and $f_3(Y')$ is a new random value, so $X'$ is unknown. If $Z' \ne Z_2$, then $f_4(Z')$ is a new random value, and $Y'$ is unknown. In both cases no known difference reaches $X'$.
:::

::: solution exr:owfn-discrete-log
*Part 1.* By @thm:qres-euler-criterion, $y$ is a square modulo $p$ exactly when $y^{(p-1)/2} \equiv 1$. Here $g^{(p-1)/2} \equiv -1$, since $g$ has the order $p - 1$ and its square is 1. So $y^{(p-1)/2} = (g^{(p-1)/2})^x \equiv (-1)^x$. The last bit of $x$ is 0 exactly when $y^{(p-1)/2} \equiv 1$, and one power computes it.

*Part 2.* $(g^t)^2 = g^{2t} = y$, and $g^{t + (p-1)/2} = -g^t$ has the same square. The two are different, since $g^{(p-1)/2} \ne 1$, and modulo a prime $y$ has at most two square roots. The exponents are $t < (p-1)/2$ and $t + (p-1)/2 \le p - 2$, both in the range of $x$. So $h$ is 0 on the first root and 1 on the second.

*Part 3.* Let $y = g^x$. Repeat the following steps until $y = 1$.

1. Find the last bit $b$ of the exponent by part 1, and record it. If $b = 1$, replace $y$ by $y g^{-1}$. Now the exponent is $x - b = 2t$ with $t = \lfloor x/2 \rfloor < (p-1)/2$.
2. Compute a square root $r$ of $y$ with @alg:qres-sqrt, with $g$ as the nonresidue. The other root is $p - r$.
3. Ask the oracle for $h$ at $r$. If the answer is 0, the exponent of $r$ is $t$; otherwise the exponent of $p - r$ is $t$. Replace $y$ by the root with the exponent $t$.

Each round removes the last bit of the exponent, and the recorded bits are the bits of $x$ from the lowest to the highest. After at most $\lceil \log_2(p - 1) \rceil$ rounds the exponent is 0. So the algorithm asks about $\log_2 p$ questions, and each round costs a few powers modulo $p$.

*Part 4.* An oracle that is right for $\frac12 + \varepsilon$ of the units may be wrong on all the roots that part 3 asks about. The question $y g^c$ for a uniform $c$ has the exponent $x + c$ modulo $p - 1$, which is uniform and independent of $x$. So each such question gets a right answer with probability at least $\frac12 + \varepsilon$, whatever $x$ is, and new values of $c$ give independent questions. A majority vote as in @thm:secd-amplify then has a small error. The difficulty is that the oracle tells $h(x + c \bmod (p - 1))$ and not $h(x)$: the two differ when $x + c$ passes $(p - 1)/2$ or $p - 1$. Blum and Micali control these passes, and they get an algorithm for the discrete logarithm in time polynomial in $\log p$ and $1/\varepsilon$ [@blummicali1984].
:::

::: solution exr:owfn-weak-strong
For $x \in \{0, 1\}^\lambda$ and a place $i$ let $s_i(x)$ be the probability that $\mathcal{A}$ inverts the tuple with $f(x)$ at place $i$ and $f(x_j)$ for uniform $x_j$ at the places $j \ne i$. Put $\alpha = 1/(2t\,q(\lambda))$. A word $x$ is good if $s_i(x) \ge \alpha$ for some $i$, and bad otherwise.

*Part 1.* The inverter $\mathcal{I}$ gets $y = f(x)$. For each place $i$ it makes $T = \lceil 2t\,q(\lambda)\,\lambda \rceil$ tries. In a try it draws new words $x_j$ for $j \ne i$, runs $\mathcal{A}$ on the tuple with $y$ at place $i$, and stops with the part $x_i'$ of the answer if $f(x_i') = y$. It runs $\mathcal{A}$ at most $tT$ times, a polynomial number. If $x$ is good with the place $i$, then each try at $i$ wins with probability at least $\alpha$, independently. All of them fail with probability at most $(1 - \alpha)^T \le e^{-\alpha T} \le e^{-\lambda}$.

*Part 2.* Given $x_i = x$, the other parts of the input of $\mathcal{A}$ are uniform, so $\Pr[\mathcal{A} \text{ wins} \mid x_i = x] = s_i(x)$. Let $B$ be the set of bad words. Then
$$ \Pr[\mathcal{A} \text{ wins}] \le \sum_{i=1}^{t} \Pr[\mathcal{A} \text{ wins and } x_i \in B] + \Pr[\text{all } x_i \notin B] \le t \alpha + (1 - \Pr[B])^t , $$
because $\Pr[\mathcal{A} \text{ wins and } x_i \in B] = 2^{-\lambda} \sum_{x \in B} s_i(x) \le \alpha$. Here $t \alpha = 1/(2q(\lambda))$. Suppose that $\Pr[B] > 1/(2p(\lambda))$ for one of the $\lambda$ with $\delta \ge 1/q(\lambda)$. Then
$$ \frac{1}{q(\lambda)} \le \delta \le \frac{1}{2q(\lambda)} + \Bigl(1 - \frac{1}{2p(\lambda)}\Bigr)^{\lambda p(\lambda)} \le \frac{1}{2q(\lambda)} + e^{-\lambda/2} , $$
so $1/(2q(\lambda)) \le e^{-\lambda/2}$. This fails for all large $\lambda$, since $q$ is a polynomial. So for the large $\lambda$ among these, $\Pr[B] \le 1/(2p(\lambda))$.

*Part 3.* For these $\lambda$ the inverter of part 1 succeeds with probability at least
$$ \Bigl(1 - \frac{1}{2p(\lambda)}\Bigr)(1 - e^{-\lambda}) \ge 1 - \frac{1}{2p(\lambda)} - e^{-\lambda} > 1 - \frac{1}{p(\lambda)} , $$
as soon as $e^{-\lambda} < 1/(2p(\lambda))$. This happens for infinitely many $\lambda$, and $\mathcal{I}$ is efficient. That contradicts the assumption on $f$. So each efficient $\mathcal{A}$ inverts $g$ with negligible probability, and $g$, which is computed in polynomial time, is one-way.
:::

::: solution exr:owfn-compute
A short program with `StatePeriod` and `BitPeriod` gives the following.

| Seed | Period of the states | Period of the bits | Ones in one period |
| --- | --- | --- | --- |
| 2024 | 25908 | 25908 | 12948 |

For the seeds from 2 to 1000, 991 seeds give the period 25908 and 8 give the period 508. The 8 seeds are 264, 371, 412, 513, 518, 619, 660 and 767. The test `TestBBSSeeds` in `examples/C9/prng` checks these numbers.

By @prop:owfn-squares the state $s_0$ lies in $Q_N$. The squares modulo $1019$ form a cyclic group of order $509$, and the squares modulo $1031$ one of order $515 = 5 \cdot 103$. So the order $d$ of $s_0$ divides $509 \cdot 515 = 262135 = 5 \cdot 103 \cdot 509$. As in @ex:owfn-bbs, the period is the order of 2 modulo $d$. For a product $d$ of different primes this is the least common multiple of the orders of 2 modulo these primes. They are 4, 51 and 508 for 5, 103 and 509. So each period divides $\mathrm{lcm}(4, 51, 508) = 25908$, and the period is 25908 exactly when $103 \cdot 509$ divides $d$.

For the 8 seeds the order of $s_0$ is $5 \cdot 509 = 2545$: the factor 103 is missing, and the period is $\mathrm{lcm}(4, 508) = 508$. The factor 103 depends only on $s_0$ modulo $1031$. So the seeds $x$ and $1031 - x$, which have the same square modulo 1031, both give it or both miss it. The 8 seeds form the pairs $264 + 767$, $371 + 660$, $412 + 619$ and $513 + 518$, each with the sum 1031. A uniform square misses the factor 103 with probability $1/103$, and about $999/103 \approx 9.7$ seeds were to be expected.
:::

::: solution exr:owfn-lean
```lean
example {n : ℕ} (f : (Fin n → Bool) → (Fin n → Bool)) :
    Function.Involutive (fun p : (Fin n → Bool) × (Fin n → Bool) =>
      ((fun i => xor (p.1 i) (f p.2 i)), p.2)) := by
  intro p
  ext i <;> simp

example {n : ℕ} (f : (Fin n → Bool) → (Fin n → Bool)) :
    Function.Bijective (fun p : (Fin n → Bool) × (Fin n → Bool) =>
      (p.2, (fun i => xor (p.1 i) (f p.2 i)))) := by
  have h : Function.Involutive (fun p : (Fin n → Bool) × (Fin n → Bool) =>
      ((fun i => xor (p.1 i) (f p.2 i)), p.2)) := by
    intro p
    ext i <;> simp
  exact Prod.swap_bijective.comp h.bijective
```
For the involution, `ext i` splits the equation of pairs into the two halves and each half into its bits. The left half needs $(a \oplus b) \oplus b = a$, and `simp` proves it with its lemmas on `xor`. The right half is $R = R$. An involution is its own inverse, so it is a bijection. The round is the exchange `Prod.swap` after this map, and a composition of bijections is a bijection. The proof does not use any property of `f`.
:::
