---
title: Projective families
---

Let $X$ be a process with the finite-dimensional distributions $\mu_J$. For finite sets $I \subseteq J$, @eq:kext-proj-compose gives $\mu_X \circ \pi_I^{-1} = (\mu_X \circ \pi_J^{-1}) \circ \pi_{JI}^{-1}$. So the law on $E^I$ is the image of the law on $E^J$ when we forget the times of $J \setminus I$. @fig:kext-projection shows this for three times.

::: figure fig:kext-projection {fig=p4-kext-projection width=1.0 panels=2}
The map $\pi_{JI}$ for $J = \{t_1, t_2, t_3\}$ and $I = \{t_1, t_3\}$. (a) A path $\omega$, its values at the three times, and the two values that $\pi_{JI}$ keeps. (b) The maps $\pi_J$, $\pi_I$ and $\pi_{JI}$, with $\pi_I = \pi_{JI} \circ \pi_J$.
:::

::: definition def:kext-projective-family (Projective family)
Let $(E, \mathcal{E})$ be a measurable space and $T$ a nonempty set. For each finite nonempty $J \subseteq T$, let $\mu_J$ be a probability on $(E^J, \mathcal{E}^{\otimes J})$. The family $(\mu_J)$ is a **projective family of measures** when
$$ \mu_J \circ \pi_{JI}^{-1} = \mu_I \qquad \text{for all finite nonempty } I \subseteq J \subseteq T . $$ {#eq:kext-projective}
:::

::: lean def:kext-projective-family
:::

The finite-dimensional distributions of each process form a projective family. The extension theorem of @sec:kext-extension is the converse.

In practice the laws come with ordered lists of times. Let $\nu_{t_1 \ldots t_k}$ be a law on $E^k$ for each list $t_1, \ldots, t_k$ of distinct times. Such a family defines a projective family exactly when, for all sets $B_i \in \mathcal{E}$ and each permutation $\sigma$ of $\{1, \ldots, k\}$,
$$ \nu_{t_{\sigma(1)} \ldots t_{\sigma(k)}}(B_{\sigma(1)} \times \cdots \times B_{\sigma(k)}) = \nu_{t_1 \ldots t_k}(B_1 \times \cdots \times B_k) , $$ {#eq:kext-permute}
$$ \nu_{t_1 \ldots t_k}(B_1 \times \cdots \times B_{k-1} \times E) = \nu_{t_1 \ldots t_{k-1}}(B_1 \times \cdots \times B_{k-1}) . $$ {#eq:kext-remove}
Indeed, @eq:kext-permute says that the law depends on the set $J = \{t_1, \ldots, t_k\}$ and not on the order. With it, @eq:kext-remove removes any one time, and repeated removals give each $\pi_{JI}$. Boxes form a π-system that generates $\mathcal{E}^{\otimes J}$, so equality on boxes suffices by @thm:pspace-law-unique. Conversely, both conditions are cases of @eq:kext-projective.

## Three sources of consistent families

::: example ex:kext-products (Products)
Let $\nu_t$ be a law on $E$ for each $t \in T$, and let $\mu_J = \bigotimes_{t \in J} \nu_t$ be the product law. For a box over $I \subseteq J$,
$$ \mu_J\Big(\pi_{JI}^{-1}\Big(\prod_{t \in I} B_t\Big)\Big) = \prod_{t \in I} \nu_t(B_t) \prod_{t \in J \setminus I} \nu_t(E) = \mu_I\Big(\prod_{t \in I} B_t\Big) , $$
since $\nu_t(E) = 1$. So the family is projective. A process with these laws has independent values $X_t$ with the laws $\nu_t$.
:::

A real function $K$ on $T \times T$ is positive semidefinite when it is symmetric and $\sum_{i, j} a_i a_j K(t_i, t_j) \ge 0$ for all finite lists of times $t_i$ and real numbers $a_i$. Then each matrix $K_J = (K(s, t))_{s, t \in J}$ is symmetric and positive semidefinite.

::: proposition prop:kext-gaussian-consistent (Gaussian families are consistent)
Let $m \colon T \to \mathbb{R}$, and let $K$ be positive semidefinite on $T \times T$. For a finite $J \subseteq T$ let $m_J = (m(t))_{t \in J}$ and $\mu_J = \mathcal{N}(m_J, K_J)$. Then $(\mu_J)$ is a projective family.
:::

::: proof
The law $\mu_J$ exists by part 1 of @prop:lind-gaussian-linear. For $I \subseteq J$ the map $\pi_{JI}$ is linear, $y \mapsto Ay$, where $A$ is the $I \times J$ matrix with $A_{tt} = 1$ for $t \in I$ and the other entries $0$. Let $Y \sim \mathcal{N}(m_J, K_J)$. By part 2 of @prop:lind-gaussian-linear, $AY \sim \mathcal{N}(A m_J, A K_J A^{\mathsf T})$. The vector $A m_J$ is $m_I$, and the matrix $A K_J A^{\mathsf T}$ keeps the rows and columns of $K_J$ indexed by $I$, so it is $K_I$. Hence $\mu_J \circ \pi_{JI}^{-1} = \mu_I$.
:::

::: lean prop:kext-gaussian-consistent
:::

The covariance $\min(s, t)$ of @eq:kext-min-cov is positive semidefinite on $[0, \infty)$. Indeed $\min(s, t) = \int_0^\infty \mathbf{1}_{[0, s]}(u) \mathbf{1}_{[0, t]}(u) \, du$, so
$$ \sum_{i, j} a_i a_j \min(t_i, t_j) = \int_0^\infty \Big( \sum_i a_i \mathbf{1}_{[0, t_i]}(u) \Big)^2 du \ge 0 . $$
@fig:kext-consistency checks the consistency for the times $1, 2, 3$ and $1, 3$. The Go test integrates the density of $\mu_{\{1, 2, 3\}}$ over the middle value at three points $(y_1, y_3)$, and it agrees with the density of $\mu_{\{1, 3\}}$ to $10^{-9}$. At $(0.5, 1)$ both are $0.093299$.

::: figure fig:kext-consistency {fig=p4-kext-consistency width=1.0 panels=2}
Two marginals of the Gaussian family with the covariance $\min(s, t)$ agree. (a) The pairs $(y_1, y_3)$ of $500$ simulated vectors from $\mu_{\{1, 2, 3\}}$, numpy seed $3$, with the level curves of the density of $\mu_{\{1, 3\}}$. (b) On the line $y_1 = 0.5$, the density of $\mu_{\{1, 2, 3\}}$ integrated over $y_2$ (points) and the density of $\mu_{\{1, 3\}}$ (curve).
:::

To sample $\mathcal{N}(0, K_J)$, factor $K_J = L L^{\mathsf T}$ with a lower triangular $L$, and take $LZ$ for independent standard normal $Z_i$. This is part 1 of @prop:lind-gaussian-linear.

::: algorithm alg:kext-gaussian-sample (Sampling a Gaussian family at finitely many times) {lean="none: this library has not stated the Cholesky factor and its correctness yet"}
```go file=examples/P4/projective/projective.go region=gaussian
// CovMatrix returns the matrix K with K[i][j] = k(t[i], t[j]).
func CovMatrix(t []float64, k func(s, u float64) float64) [][]float64 {
    K := make([][]float64, len(t))
    for i := range t {
        K[i] = make([]float64, len(t))
        for j := range t {
            K[i][j] = k(t[i], t[j])
        }
    }
    return K
}

// Cholesky returns the lower triangular matrix L with L L^T = K, for a
// symmetric positive definite matrix K.
func Cholesky(K [][]float64) ([][]float64, error) {
    n := len(K)
    L := make([][]float64, n)
    for i := range L {
        L[i] = make([]float64, i+1)
        for j := 0; j <= i; j++ {
            s := K[i][j]
            for k := 0; k < j; k++ {
                s -= L[i][k] * L[j][k]
            }
            if i == j {
                if s <= 0 {
                    return nil, errors.New("projective: matrix not positive definite")
                }
                L[i][i] = math.Sqrt(s)
            } else {
                L[i][j] = s / L[j][j]
            }
        }
    }
    return L, nil
}

// GaussianSample returns L Z for a vector Z of independent standard normal
// variables. If L L^T = K, the result has the law N(0, K).
func GaussianSample(rng *rand.Rand, L [][]float64) []float64 {
    z := make([]float64, len(L))
    for i := range z {
        z[i] = rng.NormFloat64()
    }
    x := make([]float64, len(L))
    for i, row := range L {
        for j, l := range row {
            x[i] += l * z[j]
        }
    }
    return x
}

```
:::

For $\min(s, t)$ at the times $1, 2, 3$ the factor $L$ has the rows $(1)$, $(1, 1)$ and $(1, 1, 1)$. So $LZ = (Z_1, Z_1 + Z_2, Z_1 + Z_2 + Z_3)$ is the Gaussian walk of the opening.

::: example ex:kext-markov-family (Markov families)
Let $P$ be a Markov kernel on $E$ (@def:mkv-kernel) and $\mu$ a law on $E$. For times $0 \le t_1 < \cdots < t_k$ in $\mathbb{N}$ put
$$ \nu_{t_1 \ldots t_k}(B_1 \times \cdots \times B_k) = \int_{B_1} \mu P^{t_1}(dx_1) \int_{B_2} P^{t_2 - t_1}(x_1, dx_2) \cdots \int_{B_k} P^{t_k - t_{k-1}}(x_{k-1}, dx_k) , $$ {#eq:kext-markov-fdd}
and define the other orders by @eq:kext-permute. The formula gives values on boxes. Step 1 of the proof in @sec:kext-ionescu, with $\mu P^{t_1}$ and the kernels $P^{t_{i+1} - t_i}$, gives one law with these values, and the boxes fix it. Removing the last time uses $P^{t_k - t_{k-1}}(x, E) = 1$. Removing an inner time $t_i$ uses the composition $P^{t_i - t_{i-1}} P^{t_{i+1} - t_i} = P^{t_{i+1} - t_{i-1}}$ of @prop:mkv-kernel-compose. Removing the first time uses $(\mu P^{t_1}) P^{t_2 - t_1} = \mu P^{t_2}$. So the family is projective. P3 checked the case of the times $1, \ldots, n$ (@ex:indep-markov-consistent).
:::

The Go function `MarkovFamily` computes these laws on a finite set, and `Inconsistency` tests the two conditions.

::: algorithm alg:kext-consistency (Testing a family on a finite set for consistency)
```go file=examples/P4/projective/projective.go region=consistency
// Drop returns the image of the law under the map that deletes the
// coordinate i: the masses are summed over the value at the time Times[i].
func (l Law) Drop(i int) Law {
    k := len(l.Times)
    times := slices.Delete(slices.Clone(l.Times), i, i+1)
    p := make([]float64, len(l.P)/l.M)
    for c, mass := range l.P {
        d := digits(c, l.M, k)
        p[index(slices.Delete(d, i, i+1), l.M)] += mass
    }
    return Law{times, l.M, p}
}

// Permute returns the image of the law under the map that puts the
// coordinates in the order perm: the new coordinate j is the old perm[j].
func (l Law) Permute(perm []int) Law {
    k := len(l.Times)
    times := make([]int, k)
    for j, q := range perm {
        times[j] = l.Times[q]
    }
    p := make([]float64, len(l.P))
    e := make([]int, k)
    for c, mass := range l.P {
        d := digits(c, l.M, k)
        for j, q := range perm {
            e[j] = d[q]
        }
        p[index(e, l.M)] += mass
    }
    return Law{times, l.M, p}
}

// Family gives a law on {0, ..., M-1}^J for each list J of distinct times.
type Family func(times []int) Law

// Inconsistency tests a family on the list of times J. It compares the law
// of J with deletions and swaps of the laws of shorter or reordered lists,
// for each coordinate and each pair of neighbours. It returns the largest
// difference of two masses, which is 0 for a consistent family.
func Inconsistency(f Family, times []int) float64 {
    l := f(times)
    worst := 0.0
    cmp := func(a, b Law) {
        for c := range a.P {
            worst = math.Max(worst, math.Abs(a.P[c]-b.P[c]))
        }
    }
    for i := range times {
        if len(times) > 1 {
            cmp(l.Drop(i), f(slices.Delete(slices.Clone(times), i, i+1)))
        }
        if i+1 < len(times) {
            perm := make([]int, len(times))
            for j := range perm {
                perm[j] = j
            }
            perm[i], perm[i+1] = i+1, i
            cmp(l.Permute(perm), f(l.Permute(perm).Times))
        }
    }
    return worst
}

```
:::

::: lean alg:kext-consistency
:::

Take the chain on $\{0, 1, 2\}$ with the rows $(0.9, 0.1, 0)$, $(0.2, 0.5, 0.3)$ and $(0, 0.4, 0.6)$, started at $0$. On the lists of times $(0, 2, 5)$, $(7, 1, 3, 4)$ and $(2, 0)$ the test returns at most $10^{-12}$. The law at the times $(1, 2)$ gives $(0, 0)$ the mass $0.81$, $(0, 1)$ the mass $0.09$ and $(1, 1)$ the mass $0.05$. A family that fails is the law of $\lvert J \rvert$ independent coins with $\mathbb{P}(1) = 1 / (\lvert J \rvert + 1)$. On the times $(4, 0, 9)$ the test returns $0.1181$.

::: check chk:kext-projective
1. Show that $K(s, t) = st$ is positive semidefinite on $\mathbb{R}$, and find a process with this covariance.
2. Check @eq:kext-remove for two independent coins with $\mathbb{P}(1) = p$ at each time.
3. For the chain above, add the masses of the law at $(1, 2)$ with the second value $0$, and compare with $(\mu P^2)(0)$.
:::
