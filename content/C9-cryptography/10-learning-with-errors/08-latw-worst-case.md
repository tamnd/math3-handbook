---
title: From the worst case to the average case
---

@thm:latw-regev-secure says that Regev's scheme is as secure as decision LWE. Why should LWE be hard? Regev answered with a **worst-case to average-case reduction**: an algorithm that solves LWE for random secrets and random matrices gives an algorithm that solves lattice problems on every lattice [@regev2009]. The catch is that the second algorithm runs on a quantum computer. This section states the theorem, proves its classical half from facts that we name, and describes its quantum half. It is the milestone of the volume: a cipher whose security rests on a problem that is hard in the worst case.

Throughout, $\alpha \in (0, 1)$ and $q \ge 2$. The error law $\bar\Psi_\alpha$ is the law of $\lfloor y \rceil \bmod q$, where $y$ is normal with the width $\alpha q$, that is, with the density $(\alpha q)^{-1} \rho_{\alpha q}$. Search $\mathrm{LWE}_{q, \alpha}$ means search LWE with this error law and as many samples as the algorithm asks for. The discrete Gaussian sampling problem $\mathrm{DGS}_\varphi$ asks, for a lattice $L$ and a width $r > \varphi(L)$, for a sample of $D_{L, r}$.

## The theorem

::: theorem thm:latw-regev-worst-case (Regev's theorem)
(a) Let $q = q(n)$ be an integer and $\alpha = \alpha(n) \in (0, 1)$ with $\alpha q > 2 \sqrt n$. If an efficient algorithm solves search $\mathrm{LWE}_{q, \alpha}$ in dimension $n$, then an efficient quantum algorithm solves $\mathrm{SIVP}_\gamma$ and $\mathrm{GapSVP}_\gamma$ on every lattice of rank $n$, for some $\gamma = \tilde O(n/\alpha)$.

(b) Let $q$ be a prime between $n^2$ and $2n^2$, let $\alpha = 1/(\sqrt n \log_2^2 n)$ and let $m \ge (1 + c)(n + 1) \log_2 q$ for a constant $c > 0$. Suppose that an efficient adversary tells encryptions of $0$ from encryptions of $1$ in Regev's scheme with the errors $\bar\Psi_\alpha$, with non-negligible advantage. Then an efficient quantum algorithm solves $\mathrm{SIVP}_\gamma$ and $\mathrm{GapSVP}_\gamma$ on every lattice of rank $n$, for some $\gamma = \tilde O(n^{3/2})$.
:::

Here $\tilde O(f)$ means at most $f$ times a power of $\log n$. Part (a) needs no polynomial bound on $q$, because the reduction uses only the search problem and never the equivalence of @thm:latw-search-decision [@regev2009, Theorem 3.1]. The samples must have polynomial length, so in effect $q \le 2^{\mathrm{poly}(n)}$ [@peikert2016]. Part (b) follows from part (a). @thm:latw-regev-secure turns the adversary into a distinguisher for decision LWE with non-negligible advantage, since $\delta$ of @eq:latw-leftover is $2^{-\Omega(n \log n)}$ for this $m$. @thm:latw-search-decision turns it into an algorithm for search LWE, because $q$ is a polynomial-size prime. Then (a) applies with $n/\alpha = n^{3/2} \log_2^2 n$. For correctness, the noise of a ciphertext is a sum of at most $m$ errors of width $\alpha q$. Its width is at most $\alpha q \sqrt m$, which is of the order $q \sqrt{\log n}/\log_2^2 n$, far below $q/4$ for large $n$. So the decryption fails with negligible probability. @exr:latw-regev-numbers puts in numbers.

The rest of the section is about part (a).

## The plan

The proof works with Gaussian samples of a lattice $L$ and makes them narrower step by step. A sample of $D_{L, r}$ with a small $r$ is a short vector of $L$, and $n$ independent ones solve $\mathrm{SIVP}$. Wide samples are easy to make, and narrow ones are hard. Each step of the proof has two halves.

1. Classical half: samples of $D_{L, r}$ and the LWE algorithm solve BDD on the dual lattice $L^*$ at the distance $d = \alpha q/(\sqrt 2\, r)$.
2. Quantum half: an algorithm for BDD on $L^*$ at the distance $d$ gives samples of $D_{L, r'}$ with $r' = \sqrt n/(\sqrt 2\, d) = r \sqrt n/(\alpha q)$.

Since $\alpha q > 2\sqrt n$, the new width is $r' < r/2$. @fig:latw-iteration shows the iteration.

## The classical half

We use three facts from Regev's paper and prove the rest.

*Fact A (the error law).* Let $L$ have the basis $B$, let $r \ge \sqrt 2\, q\, \eta_\varepsilon(L)$ with $\varepsilon$ negligible, and let $x = y + x'$ with $y \in L^*$ and $\lvert x' \rvert \le \alpha q/(\sqrt 2\, r)$. Draw $v$ from $D_{L, r}$ and a normal $e$ with the width $\alpha q/\sqrt 2$. Given the class $a = vB^{-1} \bmod q$ of $v$, the law of $\langle x', v \rangle + e$ is within negligible total variation of a normal law of width $\beta q$ for some $\beta \le \alpha$ that depends on $\lvert x' \rvert$ [@regev2009, Corollary 3.10].

*Fact B (unknown widths).* An algorithm for search $\mathrm{LWE}_{q, \alpha}$ gives an algorithm that finds $s$ from samples with the errors $\bar\Psi_\beta$, for any unknown $\beta \le \alpha$, with probability exponentially close to $1$ [@regev2009, Lemma 3.7]. It adds normal noise of many trial widths, so that one trial brings the width close to $\alpha q$, and checks each answer.

*Fact C (from samples to short vectors).* An algorithm for $\mathrm{DGS}_\varphi$ with $\varphi \ge \sqrt 2\, \eta_\varepsilon(L)$ gives an algorithm for $\mathrm{SIVP}$ with the factor $2\sqrt n\, \varphi(L)/\lambda_n(L)$. An algorithm for $\mathrm{DGS}$ at the width $\sqrt{2n}\, \eta_\varepsilon(L)/\alpha$ also gives one for $\mathrm{GapSVP}_{O(n/\alpha)}$ [@regev2009, Lemmas 3.17 and 3.20].

::: proposition prop:latw-bdd-lwe (From LWE to BDD)
Assume an algorithm $\mathcal{W}$ that solves search $\mathrm{LWE}_{q, \alpha}$. Let $L$ be a lattice of full rank in $\mathbb{R}^n$, let $\varepsilon$ be negligible and let $r \ge \sqrt 2\, q\, \eta_\varepsilon(L)$. Given polynomially many samples of $D_{L, r}$, there is an efficient classical algorithm that solves $\mathrm{BDD}_d$ on $L^*$ for $d = \alpha q/(\sqrt 2\, r)$, with probability exponentially close to $1$.
:::

::: proof
First, $d$ is a valid distance for BDD. Since $\varepsilon$ is negligible, $\varepsilon < 0.01$ for large $n$, and @lem:latw-smoothing (d) gives $\eta_\varepsilon(L) \ge \sqrt{\ln 200/\pi}/\lambda_1(L^*) > 1.29/\lambda_1(L^*)$. So $d \le \alpha q/(2 q\, \eta_\varepsilon(L)) < \alpha \lambda_1(L^*)/2.58 < \lambda_1(L^*)/2$. Let $D = (B^{-1})^{T}$ be the dual basis, so $\langle wD, aB \rangle = \langle w, a \rangle$ for integer vectors $w$ and $a$.

Step 1: the closest dual point modulo $q$. Let $x$ be within $d$ of $L^*$, with the closest point $y = wD$, and put $x' = x - y$. Draw $v$ from $D_{L, r}$, write $v = \bar a B$ with $\bar a \in \mathbb{Z}^n$, put $a = \bar a \bmod q$, and output the pair
$$ \bigl( a,\ b \bigr), \qquad b = \lfloor \langle x, v \rangle + e \rceil \bmod q , $$
where $e$ is normal with the width $\alpha q / \sqrt 2$. Since $\langle y, v \rangle = \langle w, \bar a \rangle$ is an integer,
$$ b \equiv \langle w \bmod q, a \rangle + \lfloor \langle x', v \rangle + e \rceil \pmod q . $$
By @lem:latw-smoothing (c), applied to $q L \subseteq L$ with $r \ge \eta_\varepsilon(qL) = q\, \eta_\varepsilon(L)$, the class $a$ is within $\varepsilon/(1 - \varepsilon)$ of uniform on $\mathbb{Z}_q^n$. By Fact A, given $a$, the error is within negligible distance of $\bar\Psi_\beta$ for some $\beta \le \alpha$. So the pairs are, up to a negligible distance, LWE samples with the secret $s = w \bmod q$. By Fact B the algorithm finds $w \bmod q$.

Step 2: all of $w$. Put $x_1 = x$ and $w_1 = w$. Given $x_i$ within $d/q^{i-1}$ of the point $w_i D$, Step 1 applied to $x_i$ (which is also within $d$) gives $c_i = w_i \bmod q$. Put
$$ x_{i+1} = \frac{x_i - c_i D}{q}, \qquad w_{i+1} = \frac{w_i - c_i}{q} \in \mathbb{Z}^n . $$
Then $x_{i+1} - w_{i+1} D = (x_i - w_i D)/q$, so $x_{i+1}$ is within $d/q^i$ of the dual point $w_{i+1} D$. This point is the closest one, since $d/q^i < \lambda_1(L^*)/2$.

After $n$ steps the distance is at most $d/q^n < \lambda_1(L^*)/(2 q^n) \le 2^{-n} \lambda_1(L^*)/2$. Run @alg:latw-lll on $D$ (scaled to integer entries). By @eq:latw-lll-decay and fact 2 of @sec:latw-lll, the reduced basis has $\lvert b_i^* \rvert^2 \ge 2^{1-i} \lvert b_1 \rvert^2 \ge 2^{1-n} \lambda_1(L^*)^2$ for every $i$. So the distance $d/q^n$ is less than $\frac12 \min_i \lvert b_i^* \rvert$, and @prop:latw-babai (b) returns the closest point $w_{n+1} D$. Now go back up: $w_i = q w_{i+1} + c_i$ for $i = n, n-1, \ldots, 1$. The answer is $y = w_1 D$.

Each of the $n$ calls of Step 1 fails with probability exponentially small, and so does the whole algorithm.
:::

Step 2 is the same recursion that a base-$q$ expansion uses. Each call of the LWE algorithm reads one digit of the coefficients of $y$, and the division by $q$ brings the next digit into place. The proof uses LWE only through the secret modulo $q$, which is why LWE, a problem modulo $q$, can solve a problem over the real numbers.

## The quantum half

::: proposition prop:latw-quantum-step (From BDD to samples)
There is an efficient quantum algorithm that, given a lattice $L$ of full rank in $\mathbb{R}^n$, a number $d < \lambda_1(L^*)/2$ and an algorithm that solves $\mathrm{BDD}_d$ on $L^*$, outputs a sample of $D_{L, \sqrt n/(\sqrt 2\, d)}$ [@regev2009, Lemma 3.14].
:::

We do not prove it, but here is its idea. A quantum computer can prepare a superposition of points of $\mathbb{R}^n$ in which each point $y$ near $L^*$ appears with an amplitude given by a Gaussian of width about $d$ around the lattice points. Each such point is the sum $y = w + x'$ of a dual point $w$ and a short offset $x'$. The BDD algorithm computes $w$ from $y$, so the computer can subtract it and keep only $x'$, a Gaussian in $x'$ placed on every point of $L^*$. The quantum Fourier transform then turns this periodic Gaussian on $L^*$ into a Gaussian on the dual of $L^*$, which is $L$, with the width $1/d$ up to the constants. This is @prop:latw-poisson again, now carried out by a physical device. Measuring gives the sample. The step that subtracts $w$ needs the BDD algorithm to run on a superposition of inputs, which a quantum computer allows and a classical one does not. Nobody knows how to do this step classically.

## Putting the halves together

::: algorithm alg:latw-iteration (Regev's iteration)
1. input: a lattice $L$ of rank $n$, a target width $r > \sqrt{2n}\, \eta_\varepsilon(L)/\alpha$, and the algorithm $\mathcal{W}$ for search $\mathrm{LWE}_{q, \alpha}$
2. put $r_i = r (\alpha q/\sqrt n)^i$ and choose $k$ with $r_k > 2^{2n} \lambda_n(L)$
3. make polynomially many samples of $D_{L, r_k}$ classically, from an LLL basis of $L$
4. for $i = k, k - 1, \ldots, 1$:
5. $\quad$ with the samples of $D_{L, r_i}$, solve BDD on $L^*$ at the distance $\alpha q/(\sqrt 2\, r_i)$ by @prop:latw-bdd-lwe
6. $\quad$ with that algorithm, make polynomially many samples of $D_{L, r_{i-1}}$ by @prop:latw-quantum-step
7. return the samples of $D_{L, r_0} = D_{L, r}$
:::

Step 3 uses that a wide Gaussian hardly sees the lattice: draw a point of the continuous Gaussian and move it to a lattice point by the cell of the LLL basis. For $r_k > 2^{2n} \lambda_n(L)$ the result is within $2^{-\Omega(n)}$ of $D_{L, r_k}$ [@regev2009, Lemma 3.2]. Regev shows that $k = 3n$ is enough. In step 5 the condition $r_i \ge \sqrt 2\, q\, \eta_\varepsilon(L)$ of @prop:latw-bdd-lwe holds for every $i \ge 1$, because $r_i \ge r_1 = r \alpha q/\sqrt n > \sqrt 2\, q\, \eta_\varepsilon(L)$. In step 6 the new width is $\sqrt n/(\sqrt 2 \cdot \alpha q/(\sqrt 2\, r_i)) = r_i \sqrt n/(\alpha q) = r_{i-1}$.

Each step makes new samples from old ones, and the new ones come from fresh quantum runs. So a polynomial number of samples at each width is enough for all the steps. At the end, Fact C turns the samples of $D_{L, r}$ with $r$ slightly above $\sqrt{2n}\, \eta_\varepsilon(L)/\alpha$ into $n$ independent vectors of length at most $2\sqrt n\, r$. By @eq:latw-smoothing-upper with $\varepsilon = 2^{-n}$, $\eta_\varepsilon(L) \le \sqrt{n}\, \lambda_n(L)$ for large $n$, so the length is at most about $2\sqrt 2\, n^{3/2} \lambda_n(L)/\alpha$. Regev's sharper count, with $\varepsilon$ only slightly negligible, gives $\tilde O(n/\alpha)$. This proves part (a) of @thm:latw-regev-worst-case, given the three facts and @prop:latw-quantum-step.

::: figure fig:latw-iteration {fig=c9-latw-iteration width=0.86}
The widths $r_i$ of Regev's iteration on a log scale, for $n = 256$, $q = 65537$ and $\alpha = 1/(\sqrt n \log_2^2 n) = 1/1024$. Then $\alpha q = 64 > 2\sqrt n = 32$, and each step divides the width by $\alpha q/\sqrt n = 4$. The iteration starts at $2^{2n} \lambda_n = 2^{512} \lambda_n$, where LLL can sample, and reaches the target $\sqrt{2n}\, \eta_\varepsilon/\alpha \approx 2^{17.4} \lambda_n$ (with $\varepsilon = 2^{-n}$) after $248$ steps.
:::

## A classical reduction

Can the quantum step be removed? Peikert found a classical reduction, at a price [@peikert2009].

::: theorem thm:latw-peikert (Peikert's theorem)
Let $\alpha \in (0, 1)$ and $q \ge 2^{n/2}$. If an efficient algorithm solves search $\mathrm{LWE}_{q, \alpha}$ in dimension $n$, then an efficient classical algorithm solves $\mathrm{GapSVP}_\gamma$ on every lattice of rank $n$, for every $\gamma \ge n/(\alpha \sqrt{\log n})$.
:::

So the factor is again $\tilde O(n/\alpha)$. The price is twofold. The modulus is exponential in $n$, so the samples are long, and the lattice problem is $\mathrm{GapSVP}$ only, not $\mathrm{SIVP}$. Peikert's paper states a more general form with smaller moduli for a variant of $\mathrm{GapSVP}$ [@peikert2009, Theorem 3.1]. Later work reduced standard $\mathrm{GapSVP}$ classically to LWE with a polynomial modulus, in a larger dimension, by changing the dimension and the modulus of LWE instances [@peikert2016].

The proof keeps the classical half and replaces the quantum half by two ideas. First, the samples of $D_{L, r}$ come from a classical sampler that works from an LLL basis. Such a basis is poor, so the sampler needs a width $r$ that can be exponentially larger than $\eta_\varepsilon(L)$. The distance $d = \alpha q/(\sqrt 2\, r)$ of @prop:latw-bdd-lwe is useful only when it is a fair fraction of $1/\eta_\varepsilon(L)$, so $q$ must be about as large as $r/\eta_\varepsilon(L)$. Second, the BDD algorithm is used on points $y + z$ with a dual point $y$ that the reduction chose itself. If $\lambda_1(L^*)$ is large, the algorithm must return $y$. If $\lambda_1(L^*)$ is small compared with $\lvert z \rvert$, then $y$ is hidden by the noise, and every algorithm fails often. So the rate of success tells the two cases apart. This solves $\mathrm{GapSVP}$ on $L^*$, and $L^*$ can be any lattice, since $L$ can. @exr:latw-peikert asks you to work out this test.

::: pitfall pit:latw-reduction-parameters (A reduction is not a parameter choice)
The reductions say that LWE is hard for large $n$ if worst-case lattice problems are hard. They lose polynomial factors, and they hold for errors of a specific shape. Schemes in use choose $n$, $q$ and the errors by the cost of the best known attacks, as in @rem:latw-sis-attack, and their parameters often fall outside the range in which the theorem applies. The theorem is the reason to trust the family of problems, not a certificate for a given key size.
:::

::: check chk:latw-worst-case
1. With $n = 256$, $q = 65537$ and $\alpha = 1/1024$, check that $\alpha q > 2\sqrt n$, and find the factor by which each step divides the width.
2. In Step 2 of the proof of @prop:latw-bdd-lwe, why is the dual point $w_{i+1} D$ the closest one to $x_{i+1}$?
3. Which step of @alg:latw-iteration needs a quantum computer, and why?
:::
