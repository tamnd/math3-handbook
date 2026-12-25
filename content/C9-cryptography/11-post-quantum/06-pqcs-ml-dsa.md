---
title: ML-DSA
---

FIPS 204 gives the signature scheme ML-DSA, built from the candidate CRYSTALS-Dilithium [@fips204]. In the words of the standard, ML-DSA "uses the Fiat-Shamir With Aborts construction". Aside from the rejection step, its signing is similar in structure to Schnorr signatures (@def:dsig-schnorr). This section is about that step. We show why a signer of this kind must sometimes throw its answer away, and we prove that the answers that it keeps tell nothing about the key.

## An answer that leaks

In Schnorr's protocol the answer is $s = k + e x \bmod q$ with a uniform nonce $k \in \mathbb{Z}/q\mathbb{Z}$. For fixed $x$ and $e$, the map $k \mapsto k + e x$ is a bijection of $\mathbb{Z}/q\mathbb{Z}$. So $s$ is uniform, whatever the key is. The answer hides the key fully, and only a repeated nonce gives it away (@eq:dsig-extract).

ML-DSA works in the ring $R_q$ of @def:pqcs-ring with $n = 256$ and $q = 8380417$. Its key $s$ has small coefficients, and its challenge $c$ has coefficients in $\{-1, 0, 1\}$. The nonce $y$ is drawn with coefficients in a range far smaller than $q$, and the checker accepts only an answer with small coefficients (FIPS 204, Section 3). The answer is $z = y + c s$. Its coefficients are integers of moderate size, and the sum never wraps around modulo $q$. So the argument for Schnorr's protocol fails here. The nonce is uniform only on a box, and $z$ is uniform on that box moved by $c s$. The standard says that the answer "will be biased in a direction related to the private value". One coefficient already shows the effect.

::: example ex:pqcs-aborts-one (The rejection step in one dimension)
Let the nonce $y$ be uniform on $\{-8, \dots, 8\}$, a set of 17 integers. Let the challenge be $c = 1$, and compare the keys $s = 2$ and $s = -1$. Then $\lvert c s \rvert \le 2$, so we put $\beta = 2$.

Without a check, the answer $z = y + c s$ is uniform on $\{-6, \dots, 10\}$ for $s = 2$ and on $\{-9, \dots, 7\}$ for $s = -1$. The answers $8$, $9$ and $10$ occur only for $s = 2$, and the answers $-9$, $-8$ and $-7$ only for $s = -1$. Also, $y$ has the mean $0$, so $z$ has the mean $c s$. A listener who averages many answers with known challenges learns the key.

Now let the signer keep $z$ only when $\lvert z \rvert \le 8 - 2 = 6$. For either key, a kept answer $z$ comes from exactly one nonce, $y = z - c s$, and this nonce lies in $\{-8, \dots, 8\}$. So 13 of the 17 nonces pass, and each kept answer has the probability $\frac{1}{13}$. The kept answer is uniform on $\{-6, \dots, 6\}$ for both keys. A try passes with the probability $\frac{13}{17}$, and the mean number of tries is $\frac{17}{13} \approx 1.31$. @fig:pqcs-aborts shows the four laws.
:::

::: figure fig:pqcs-aborts {fig=c9-pqcs-aborts width=1.0}
The law of the answer $z = y + c s$ of @ex:pqcs-aborts-one, with $y$ uniform on $\{-8, \dots, 8\}$ and $c = 1$. Left: without a check, the laws for the keys $s = 2$ and $s = -1$ are shifted copies of each other; the light bars lie outside the band $\lvert z \rvert \le 6$. Right: the kept answers have the same uniform law on $\{-6, \dots, 6\}$ for both keys.
:::

## Rejection hides the key

The example is a case of a general fact. The proof follows the idea of @thm:rejection-correct, for a finite set in place of a density.

::: theorem thm:pqcs-aborts (Rejection hides the key)
Let $Y$ and $S$ be nonempty finite subsets of $\mathbb{Z}^m$, and let $V \subseteq \mathbb{Z}^m$ be a set of shifts such that $z - v \in Y$ for all $z \in S$ and $v \in V$. Fix $v \in V$. A try draws $y$ uniformly from $Y$, independent of all earlier tries, and puts $z = y + v$. It passes if $z \in S$. Repeat the tries up to the first pass, and let $Z$ be the answer of that try and $N$ the number of tries. Then:

1. Each try passes with the probability $p = \lvert S \rvert / \lvert Y \rvert$, and $N$ is geometric with the parameter $p$. So $\mathbb{E}[N] = \lvert Y \rvert / \lvert S \rvert$.
2. $Z$ is uniform on $S$.
3. $Z$ and $N$ are independent.

So the joint law of $(Z, N)$ is the same for every shift $v \in V$.
:::

::: proof
Take one try. For $z \in S$, the answer is $z$ exactly when $y = z - v$, and $z - v \in Y$ by the condition on $S$. So
$$ \Pr[\text{the try passes with the answer } z] = \Pr[y = z - v] = \frac{1}{\lvert Y \rvert} \quad \text{for each } z \in S . $$ {#eq:pqcs-abort-one-try}
Distinct $z$ give distinct nonces, so the events are disjoint. Their sum over $z \in S$ gives the probability $p = \lvert S \rvert / \lvert Y \rvert$ that the try passes.

The tries use independent nonces, so they are independent trials, each a success with the probability $p$. The number $N$ of the first success is geometric with the parameter $p$ (@def:geometric), with the mean $1/p$ (@prop:dl-geometric-mean-variance). This is part 1.

For $n \ge 1$ and $z \in S$, the event $\{N = n, Z = z\}$ says that tries $1$ to $n - 1$ fail and try $n$ passes with the answer $z$. By independence and @eq:pqcs-abort-one-try,
$$ \Pr[N = n, \ Z = z] = (1 - p)^{n-1} \cdot \frac{1}{\lvert Y \rvert} = (1 - p)^{n-1} p \cdot \frac{1}{\lvert S \rvert} . $$
Sum over $n$: $\Pr[Z = z] = 1/\lvert S \rvert$, which is part 2. The joint probability is the product of $\Pr[N = n]$ and $\Pr[Z = z]$, which is part 3. Neither $p$ nor the law of $Z$ contains $v$, which gives the last claim.
:::

In the terms of @def:rejection-sampler, the target is the uniform law on $S$, the proposal is the law of $y + v$, and $M = \lvert Y \rvert / \lvert S \rvert$. The ratio $f / (M g)$ is $1$ on $S$ and $0$ off $S$. So the test needs no extra coin: it only asks whether $z \in S$.

The usual choice of sets is a pair of boxes. Let $Y = \{-\gamma, \dots, \gamma\}^m$, let $V$ be the set of $v$ with $\lVert v \rVert_\infty \le \beta$, where $\beta < \gamma$, and let $S = \{-(\gamma - \beta), \dots, \gamma - \beta\}^m$. If $\lvert z_i \rvert \le \gamma - \beta$ and $\lvert v_i \rvert \le \beta$, then $\lvert z_i - v_i \rvert \le \gamma$, so the condition holds. A try passes with the probability
$$ p = \Big( \frac{2(\gamma - \beta) + 1}{2\gamma + 1} \Big)^m = (1 - x)^m , \qquad x = \frac{2\beta}{2\gamma + 1} . $$ {#eq:pqcs-abort-box}
The exponent $m$ makes this small unless $\gamma$ is large next to $m \beta$. By Bernoulli's inequality $(1 - x)^m \ge 1 - m x$. If $\gamma \ge 2 m \beta$, then $x < \beta / \gamma \le 1/(2m)$, so $p > \frac12$ and $\mathbb{E}[N] < 2$. The price is a larger answer: its coefficients reach $\gamma - \beta$, which is far more than the coefficients $\beta$ of $c s$.

FIPS 204 uses sets of this kind. It draws the coefficients of $y$ from $\{-\gamma_1 + 1, \dots, \gamma_1\}$, and it rejects when $\lVert z \rVert_\infty \ge \gamma_1 - \beta$ (Algorithm 7, line 23). Here $\beta = \tau \eta$ bounds the coefficients of $c s$; it is $78$, $196$ and $120$ for the three parameter sets. The set $S$ of answers with $\lVert z \rVert_\infty < \gamma_1 - \beta$ satisfies the condition of @thm:pqcs-aborts. The loop of the standard also checks other values in the same try (Algorithm 7, lines 23 and 28).

## Fiat-Shamir with aborts

Lyubashevsky made this idea into a method for signatures [@lyubashevsky2009]. Start from an identification scheme (@def:dsig-identification) whose prover may refuse to answer after it sees the challenge. A refusal ends the run, and a new run starts with a new commitment. The checker sees only the runs that end with an answer. **Fiat-Shamir with aborts** is the signature scheme that one gets from such a protocol by the method of Fiat and Shamir, with the challenge computed as a hash of the commitment and the message. With a key $s$, a public map $y \mapsto w$ for the commitment and a hash function $H$, signing a message $\mu$ goes as follows.

1. Draw a fresh nonce $y$ uniformly from $Y$, and compute the commitment $w$ from $y$.
2. Compute the challenge $c = H(w, \mu)$.
3. Compute $z = y + c s$. If $z \notin S$, throw away $y$, $w$, $c$ and $z$, and go back to step 1.
4. Output the signature, made of $z$ and of $c$ or $w$.

In the interactive protocol, the checker draws $c$ independently of $y$. Then @thm:pqcs-aborts applies for each fixed $c$, with $v = c s$. In the signature, $c = H(w, \mu)$ is computed from $y$. Model $H$ as a random oracle (@def:hmsg-random-oracle). If the point $(w, \mu)$ was not asked before, then $c$ is uniform and independent of $y$, and the theorem applies again for each value of $c$.

Three rules follow from the theorem and from Chapter 8.

- A rejected answer must never leave the signer. Kept and rejected answers together have the shifted law of @ex:pqcs-aborts-one, and that law shows the key.
- Each try needs a fresh nonce. Two answers $z = y + c s$ and $z' = y + c' s$ with one nonce give $z - z' = (c - c') s$. This is the fault of @eq:dsig-extract. FIPS 204 says that "the signer starts over from a new value of" $y$.
- The number of tries may be visible, for instance in the time that signing takes. Each try passes with the probability $\lvert S \rvert / \lvert Y \rvert$ whatever the challenge and the key are. So the law of $N$ shows nothing about $s$, and by part 3 of the theorem, $N$ shows nothing about the kept answer either.

Lyubashevsky later used normal laws in place of the uniform box [@lyubashevsky2012]. Then the ratio $f / (M g)$ takes values between $0$ and $1$ and not only these two, so the test needs the extra coin of @def:rejection-sampler. ML-DSA keeps the uniform box, for which the test is a comparison of integers. The sizes of its keys and signatures appear in @fig:pqcs-sizes of @sec:pqcs-next.

::: check chk:pqcs-ml-dsa
1. In @ex:pqcs-aborts-one, replace the nonce set by $\{-20, \dots, 20\}$ and take $\beta = 5$. Which answers does the signer keep? With what probability does a try pass?
2. In the same example without a check, the signer publishes 1000 answers for the key $s = 2$ and the challenge $c = 1$. What is the expected value of their mean?
3. Why does the condition $z - v \in Y$ for all $z \in S$ and $v \in V$ fail for $S = \{-7, \dots, 7\}$ in @ex:pqcs-aborts-one?
:::
