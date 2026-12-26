---
title: Gaussians on lattices
---

The proofs of Ajtai and Regev turn a lattice into uniform randomness. They choose a random point of the lattice, reduce it modulo a coarser lattice, and need the result to be close to uniform. The tool is the Gaussian function on a lattice. When its width passes a threshold, the smoothing parameter, the Gaussian mass of every coset of the lattice is the same up to a tiny error. This section proves that fact from a version of the Poisson summation formula.

## The Gaussian function

For $s > 0$ and $x \in \mathbb{R}^n$ put
$$ \rho_s(x) = e^{-\pi \lvert x \rvert^2 / s^2} , \qquad \rho_s(S) = \sum_{x \in S} \rho_s(x) $$ {#eq:latw-rho}
for a countable set $S$. The integral of $\rho_s$ over $\mathbb{R}^n$ is $s^n$. So $s^{-n} \rho_s$ is a density, and it is the density of $n$ independent normal laws $\mathcal{N}(0, \sigma^2)$ of @def:normal-law with $\sigma = s/\sqrt{2\pi}$, since $\pi \lvert x \rvert^2 / s^2 = \lvert x \rvert^2/(2\sigma^2)$. Lattice cryptography writes $s$, not $\sigma$, because the factor $\pi$ then disappears from the formulas below.

::: definition def:latw-discrete-gaussian (Discrete Gaussian)
Let $L$ be a lattice, $c \in \mathbb{R}^n$ and $s > 0$. The **discrete Gaussian** $D_{L + c, s}$ is the law on the coset $L + c$ with
$$ D_{L + c, s}(x) = \frac{\rho_s(x)}{\rho_s(L + c)} \qquad (x \in L + c) . $$
:::

The sum $\rho_s(L + c)$ is finite, because a ball of radius $r$ holds at most a constant times $r^n$ points of $L + c$. For a wide Gaussian, $D_{L,s}$ looks like a sample of the continuous normal law, rounded to the lattice. For a narrow one it is almost always $0$. On $L = \mathbb{Z}$, the law $D_{\mathbb{Z}, 1}$ takes the value $0$ with probability $0.9204$. The law $D_{\mathbb{Z}, 2}$ takes it with probability $0.49999651$, and its variance is $0.636508$, against $\sigma^2 = 4/(2\pi) = 0.636620$ for the continuous law.

## Poisson summation for the Gaussian

The Fourier transform turns $\rho_s$ into $s^n \rho_{1/s}$: a wide Gaussian becomes a narrow one. The Poisson summation formula turns a sum over $L$ into a sum over the dual lattice $L^*$. Together they give the formula on which this section rests.

::: proposition prop:latw-poisson (The Gaussian mass of a coset)
Let $L$ be a lattice of full rank in $\mathbb{R}^n$, let $s > 0$ and $x \in \mathbb{R}^n$. Then
$$ \rho_s(L + x) = \frac{s^n}{\det L} \sum_{w \in L^*} \rho_{1/s}(w)\, e^{2\pi i \langle w, x \rangle} . $$ {#eq:latw-poisson}
:::

Section 10.9 derives @eq:latw-poisson from the Poisson summation formula for lattices of N8 and the self-duality of the Gaussian under the Fourier transform. Here we check it in the case $L = \mathbb{Z}$, $x = 0$. Then $L^* = \mathbb{Z}$, and the formula says $\sum_k e^{-\pi k^2/s^2} = s \sum_k e^{-\pi s^2 k^2}$. With the theta function of @def:gz-theta this is $\theta(1/s^2) = s\, \theta(s^2)$, which is @prop:gz-theta with $t = s^2$.

Two features of @eq:latw-poisson matter. The term $w = 0$ gives $s^n / \det L$, the same for every coset. Every other term has absolute value at most $\rho_{1/s}(w)$, which is tiny when $s$ is large compared with $1 / \lvert w \rvert$. So the coset masses differ from $s^n/\det L$ by at most $\frac{s^n}{\det L} \rho_{1/s}(L^* \setminus \{0\})$.

## The smoothing parameter

::: definition def:latw-smoothing (Smoothing parameter)
Let $L$ be a lattice of full rank and $\varepsilon > 0$. The **smoothing parameter** $\eta_\varepsilon(L)$ is the least $s > 0$ with $\rho_{1/s}(L^* \setminus \{0\}) \le \varepsilon$.
:::

The least $s$ exists. The sum $\rho_{1/s}(L^* \setminus \{0\}) = \sum_{w \ne 0} e^{-\pi s^2 \lvert w \rvert^2}$ is continuous and strictly decreasing in $s$. It tends to $0$ as $s \to \infty$, and to infinity as $s \to 0$. Scaling the lattice scales the parameter: $(cL)^* = c^{-1} L^*$, so $\eta_\varepsilon(cL) = c\, \eta_\varepsilon(L)$ for $c > 0$.

::: lemma lem:latw-smoothing (Smoothing)
Let $L$ be a lattice of full rank in $\mathbb{R}^n$, let $0 < \varepsilon < 1$, and let $s \ge \eta_\varepsilon(L)$.

(a) For every $x \in \mathbb{R}^n$, $\rho_s(L + x)$ lies between $(1 - \varepsilon) s^n / \det L$ and $(1 + \varepsilon) s^n / \det L$.

(b) Let $Y$ have the density $s^{-n} \rho_s$ on $\mathbb{R}^n$, and let $\mathcal{P}$ be a cell of $L$. The point $Y \bmod L$ of $\mathcal{P}$ is within total variation $\varepsilon/2$ of the uniform law on $\mathcal{P}$.

(c) Let $L'$ be a lattice with $L \subseteq L'$, so that $L$ has finite index in $L'$. The coset $X + L$ of a sample $X$ of $D_{L', s}$ is within total variation $\varepsilon/(1 - \varepsilon)$ of the uniform law on $L'/L$.

(d) $\eta_\varepsilon(L) \ge \sqrt{\ln(2/\varepsilon)/\pi} \, / \lambda_1(L^*)$.
:::

::: proof
(a) In @eq:latw-poisson the term $w = 0$ is $1$, and the other terms have the total absolute value at most $\rho_{1/s}(L^* \setminus \{0\})$. That number is at most $\varepsilon$, because $s \ge \eta_\varepsilon(L)$ and the sum decreases in $s$. The sum is real, since the terms for $w$ and $-w$ are conjugate.

(b) The density of $Y \bmod L$ at $x \in \mathcal{P}$ is the sum of the density of $Y$ over $x + L$, namely $f(x) = s^{-n} \rho_s(L + x)$. By (a), $\lvert f(x) - 1/\det L \rvert \le \varepsilon / \det L$. Integrate over $\mathcal{P}$, whose volume is $\det L$: the total variation is $\frac12 \int_{\mathcal{P}} \lvert f(x) - \frac{1}{\det L} \rvert \, dx \le \frac{\varepsilon}{2}$.

(c) Let $k = [L' : L]$. The coset $c + L$ with $c \in L'$ has the probability $\rho_s(c + L) / \rho_s(L')$. By (a) its numerator lies in $[1 - \varepsilon, 1 + \varepsilon]\, s^n/\det L$. The denominator is the sum of the $k$ numerators, so it lies in $[1 - \varepsilon, 1 + \varepsilon]\, k s^n/\det L$. So the probability lies between $\frac{1 - \varepsilon}{1 + \varepsilon} \frac1k$ and $\frac{1 + \varepsilon}{1 - \varepsilon} \frac1k$, and it differs from $\frac1k$ by at most $\frac{2\varepsilon}{1 - \varepsilon} \frac1k$. Half the sum over the $k$ cosets is at most $\frac{\varepsilon}{1 - \varepsilon}$.

(d) Let $w \in L^*$ have $\lvert w \rvert = \lambda_1(L^*)$, and put $s = \eta_\varepsilon(L)$. The vectors $w$ and $-w$ already give $\varepsilon \ge \rho_{1/s}(L^* \setminus \{0\}) \ge 2 e^{-\pi s^2 \lambda_1(L^*)^2}$. Take logarithms and solve for $s$.
:::

Part (c) is the form that the reductions use. Take $L' $ to be a lattice $\Lambda$ and $L = q\Lambda$. Then $\Lambda / q\Lambda$ is the group $\mathbb{Z}_q^n$: a point $v = aB$ of $\Lambda$, with the basis $B$, has the class $a \bmod q$. So if $s \ge \eta_\varepsilon(q\Lambda) = q\, \eta_\varepsilon(\Lambda)$, the coefficients modulo $q$ of a sample of $D_{\Lambda, s}$ are within $\varepsilon/(1-\varepsilon)$ of uniform on $\mathbb{Z}_q^n$. This is how a lattice point becomes a column of $A$.

Part (d) gives a lower bound. An upper bound in terms of the successive minima of $L$ itself is also known. Micciancio and Regev proved
$$ \eta_\varepsilon(L) \le \sqrt{\frac{\ln(2n(1 + 1/\varepsilon))}{\pi}} \; \lambda_n(L) $$ {#eq:latw-smoothing-upper}
for every lattice $L$ of rank $n$ [@micciancioregev2007]. For $\varepsilon$ negligible, such as $\varepsilon = 2^{-n}$, the factor is about $\sqrt n$. So the smoothing parameter is never far above $\lambda_n(L)$. We use @eq:latw-smoothing-upper without proof.

## The integers as an example

For $L = \mathbb{Z}$ the dual is $\mathbb{Z}$, and $\rho_{1/s}(\mathbb{Z} \setminus \{0\}) = 2 \sum_{k \ge 1} e^{-\pi s^2 k^2}$. The Go function computes this sum.

```go file=examples/C9/lattices/regev.go region=gauss
// GaussTail returns the sum of exp(-pi s^2 k^2) over the nonzero integers k.
// It is the mass of the Gaussian of width 1/s on the nonzero points of the
// dual lattice of Z, which is Z again.
func GaussTail(s float64) float64 {
    sum := 0.0
    for k := 1.0; ; k++ {
        term := math.Exp(-math.Pi * s * s * k * k)
        if term < 1e-300 {
            return 2 * sum
        }
        sum += term
    }
}
```

It gives $1.5000$ at $s = 0.4$, $0.0864348$ at $s = 1$, $0.00170288$ at $s = 1.5$ and $6.97468 \cdot 10^{-6}$ at $s = 2$. So $\eta_\varepsilon(\mathbb{Z}) = 2$ for $\varepsilon = 6.97 \cdot 10^{-6}$. The bound (d) is close here: for $\varepsilon = 2^{-20}$ the true value is $\eta_\varepsilon(\mathbb{Z}) = 2.15252$, and (d) gives $\sqrt{\ln(2^{21})/\pi} = 2.15252$ as well, because the terms $k = \pm 1$ carry almost all of the sum. @fig:latw-smoothing shows the coset masses.

::: figure fig:latw-smoothing {fig=c9-latw-smoothing width=0.86}
The coset mass $\rho_s(\mathbb{Z} + x)/s$ for $0 \le x \le 1$ and three widths. For $s = 0.4$ (ink, dotted) it runs from $2.5$ at $x = 0$ down to $0.037$ at $x = \frac12$. For $s = 1$ (ink) it stays within $0.0864$ of $1$. For $s = 2$ (accent) it differs from $1$ by less than $7 \cdot 10^{-6}$, which is invisible: every coset has the same mass.
:::

::: example ex:latw-smoothing (Smoothing the running lattice)
The running lattice $L$ has $L^* = \frac{1}{11}\{(u, v) \in \mathbb{Z}^2 : u + 3v \equiv 0 \pmod{11}\}$, with the shortest dual vectors $\pm\frac{1}{11}(3, -1)$ of length $0.2875$. By (d), $\eta_\varepsilon(L) \ge \sqrt{\ln(2/\varepsilon)/\pi}/0.2875$, which is $7.49$ for $\varepsilon = 2^{-20}$. The upper bound @eq:latw-smoothing-upper with $n = 2$ and $\lambda_2(L) = \sqrt{13}$ gives $\eta_\varepsilon(L) \le \sqrt{\ln(4(1 + 2^{20}))/\pi} \cdot 3.6056 = 7.94$. A numerical search over the dual lattice gives the true value $7.4908$, slightly above the lower bound. So a Gaussian of width $s = 7.5$ on the running lattice has, up to a relative error of $2^{-20}$, the same mass on every coset.
:::

::: pitfall pit:latw-sigma-s (The width is not the standard deviation)
The parameter $s$ of $\rho_s$ is $\sqrt{2\pi}$ times the standard deviation $\sigma$ of the matching normal law. Papers and libraries differ: some write $D_{L,\sigma}$ with the standard deviation, some with $s$. A factor $\sqrt{2\pi} \approx 2.5$ in the width of the errors changes the security of a scheme, so check which one a source means before you copy its parameters.
:::

::: check chk:latw-gaussian
1. Compute $\rho_s(\mathbb{Z})$ for $s = 1$ from the numbers above, and the probability that $D_{\mathbb{Z}, 1}$ takes the value $0$.
2. Show that $\eta_\varepsilon(2\mathbb{Z}) = 2\eta_\varepsilon(\mathbb{Z})$ directly from the definition.
3. For which $s$ does part (c) of @lem:latw-smoothing say that $D_{\mathbb{Z}, s} \bmod 2$ is within $0.01$ of a fair bit?
:::
