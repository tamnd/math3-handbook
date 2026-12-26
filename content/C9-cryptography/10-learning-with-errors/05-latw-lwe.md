---
title: Learning with errors
---

Solving a system of linear equations modulo a prime is easy: Gaussian elimination does it in polynomial time. Add a small random error to each right-hand side, and nobody knows how to solve the system any more. Regev defined this problem in 2005 and proved it hard under a lattice assumption [@regev2009]. It is the problem under almost all of the lattice cryptography in use, and this section defines it, proves that its search and decision forms are equivalent, and connects it to lattices.

## The problem

Fix a dimension $n$, a modulus $q$, the number $m$ of samples and a law $\chi$ on $\mathbb{Z}$ that gives small values with high probability. Vectors in this section are rows, as in the rest of the chapter, and $A$ is an $n \times m$ matrix whose columns are the samples.

::: definition def:latw-lwe (Learning with errors)
Let $s \in \mathbb{Z}_q^n$ be uniform, let $A \in \mathbb{Z}_q^{n \times m}$ be uniform, and let $e \in \mathbb{Z}^m$ have independent entries with the law $\chi$. Put
$$ b = sA + e \bmod q . $$ {#eq:latw-lwe}
In the search problem of **learning with errors**, $\mathrm{LWE}_{n, q, \chi, m}$, the input is $(A, b)$ and the task is to find $s$. In the decision problem the input is either $(A, b)$ or $(A, u)$ with $u \in \mathbb{Z}_q^m$ uniform, each with probability $\frac12$, and the task is to say which.
:::

Each column $a_j$ of $A$ and entry $b_j$ of $b$ form one sample $(a_j, b_j)$, an approximate linear equation $\langle s, a_j \rangle \approx b_j$ modulo $q$. In Regev's choice $\chi$ is a normal law of width about $\alpha q$ rounded to the integers (Section 10.8 gives it exactly), for a small $\alpha$ and $\alpha q > 2\sqrt n$. In our toy instances $\chi$ is uniform on $\{-1, 0, 1\}$. An algorithm for decision LWE is a distinguisher in the sense of @def:secd-distinguisher, and its advantage is $\lvert \Pr[\mathcal{D}(A, b) = 1] - \Pr[\mathcal{D}(A, u) = 1] \rvert$.

Without errors, $n$ samples with independent columns give $s$ by Gaussian elimination. With errors, elimination fails. To solve for $s$ it combines the samples with coefficients that are arbitrary elements of $\mathbb{Z}_q$, and the same combination of the errors is then spread over all of $\mathbb{Z}_q$.

::: example ex:latw-lwe-small (A tiny instance)
Take $n = 2$, $q = 11$, $m = 5$ and the secret $s = (4, 9)$. Let the columns of $A$ be $(5, 1)$, $(2, 8)$, $(6, 1)$, $(10, 5)$, $(0, 9)$, and let the errors be $e = (-1, 1, -1, -1, -1)$. Then $sA = (7, 3, 0, 8, 4)$ and $b = (6, 4, 10, 7, 3)$.

Gaussian elimination on the first two samples solves $5 s_1 + s_2 = 6$ and $2 s_1 + 8 s_2 = 4$ modulo $11$, and returns $(0, 6)$. This is wrong. For the third sample it predicts $6$, but $b_3 = 10$.

With only $q^n = 121$ candidates we can try them all. For each candidate $s'$ compute $b - s'A$, with entries taken in $\{-5, \ldots, 5\}$. Only $s' = (4, 9)$ makes all five entries lie in $\{-1, 0, 1\}$. A wrong candidate passes each sample with probability $\frac{3}{11}$, so about $120 \cdot (\frac{3}{11})^5 = 0.18$ wrong candidates pass all five. For $n = 500$ the search over $q^n$ candidates is hopeless.
:::

@fig:latw-lwe shows the case $n = 1$. The samples $(a, b)$ with $b = sa + e$ lie near the lines $b = sa - kq$, and the eye sees the secret. In dimension $n$ the samples lie near a hyperplane arrangement in $\mathbb{Z}_q^{n+1}$, and the eye sees nothing.

::: figure fig:latw-lwe {fig=c9-latw-lwe width=0.86}
Left: 300 samples $(a, b)$ of LWE with $n = 1$, $q = 97$, the secret $s = 3$ and rounded normal errors of standard deviation $3$. They lie in three bands near the lines $b = 3a - 97k$. Right: 300 uniform pairs. In dimension $1$ the two pictures differ at a glance, and for $n$ in the hundreds no known algorithm can tell them apart.
:::

## Search and decision

A cipher needs the decision problem: a ciphertext must look uniform, not only hide $s$. The two problems are equivalent when $q$ is a prime of polynomial size. One direction is easy: from $s$ we can test whether $b - sA$ is small. The other direction tests the guesses for $s$ one coordinate at a time.

We use a source of samples: the search algorithm may ask for fresh samples $(a, \langle s, a \rangle + e)$ with the same secret $s$, as many as it likes. A decision algorithm $\mathcal{D}$ reads $m$ samples, which we write as $(A, b)$.

::: theorem thm:latw-search-decision (Search reduces to decision)
Let $q$ be a prime, and let $\mathcal{D}$ distinguish $(A, sA + e)$ from $(A, u)$ with advantage $\varepsilon$, where $s$, $A$, $e$ and $u$ are as in @def:latw-lwe. Let $\delta > 0$. Then there is an algorithm that finds $s$ with probability at least $1 - \delta$, using $(nq + 1) N$ runs of $\mathcal{D}$ and $nqNm$ samples, where $N = \lceil 32 \ln(2(nq+1)/\delta) / \varepsilon^2 \rceil$, and further work polynomial in $n$, $q$, $m$ and $N$.
:::

::: proof
Fix a coordinate, say the first, and a guess $g \in \mathbb{Z}_q$ for $s_1$. Turn each fresh sample $(a, b)$ into
$$ (a', b') = \bigl( a + r e_1,\ b + rg + \langle t, a + r e_1 \rangle \bigr) , $$
where $r \in \mathbb{Z}_q$ is uniform and new for each sample, $e_1 = (1, 0, \ldots, 0)$, and $t \in \mathbb{Z}_q^n$ is uniform and new for each batch of $m$ samples. The vector $a'$ is uniform, because $a$ is.

If $g = s_1$, then $b + rg = \langle s, a \rangle + r s_1 + e = \langle s, a' \rangle + e$, so $b' = \langle s + t, a' \rangle + e$. A batch of $m$ such samples has exactly the law of $(A, s'A + e)$ with the uniform secret $s' = s + t$.

If $g \ne s_1$, then $b' = \langle s + t, a' \rangle + e + r(g - s_1)$. Since $q$ is prime, $g - s_1$ is invertible, so $r(g - s_1)$ is uniform on $\mathbb{Z}_q$. Given $a'$, the number $r$ is still uniform, because $a$ is uniform and $a = a' - r e_1$. So $b'$ is uniform and independent of $a'$, and a batch has the law of $(A, u)$.

Let $p_1$ and $p_0$ be the probabilities that $\mathcal{D}$ answers $1$ on $(A, sA + e)$ and on $(A, u)$, so $\lvert p_1 - p_0 \rvert = \varepsilon$. For each guess $g$, run $\mathcal{D}$ on $N$ transformed batches and let $\hat p_g$ be the fraction of answers $1$. Also run $\mathcal{D}$ on $N$ uniform batches, which we make ourselves, and let $\hat p$ be the fraction of answers $1$. The true means are $p_1$ for the right guess, $p_0$ for a wrong guess, and $p_0$ for $\hat p$. By @thm:hoeffding each of these $q + 1$ fractions is within $\varepsilon/8$ of its mean except with probability $2 \exp(-2N \varepsilon^2/64) \le \delta/(nq + 1)$.

Choose the guess $g$ with $\lvert \hat p_g - \hat p \rvert > \varepsilon/2$. When all fractions are within $\varepsilon/8$ of their means, the right guess has $\lvert \hat p_g - \hat p \rvert \ge \varepsilon - \varepsilon/4$, and each wrong guess has $\lvert \hat p_g - \hat p \rvert \le \varepsilon/4$, so exactly one guess passes and it is right. Do the same for each of the $n$ coordinates, with $e_i$ in place of $e_1$. One estimate $\hat p$ serves all coordinates, so there are $nq + 1$ estimates, and by @thm:union-bound all of them are within $\varepsilon/8$ except with probability at most $\delta$.
:::

The proof needs a prime $q$ for the step $g \ne s_1$, and a small $q$ because it tries all $q$ guesses. Both conditions can be weakened [@peikert2016]. If $\varepsilon$ is non-negligible and $q$ is polynomial in $n$, the whole algorithm is efficient. @exr:latw-search-decision counts its cost in a concrete case.

## The secret can be short

In Regev's definition the secret is uniform. It may as well be drawn from the error law $\chi$, a form that makes many schemes smaller.

::: proposition prop:latw-normal-form (Short secrets)
Let $(A, b)$ be $n + m$ samples of LWE, split as $A = (A_1 \mid A_2)$ and $b = (b_1, b_2)$ with $A_1$ of size $n \times n$ and invertible modulo $q$. Put $A' = -A_1^{-1} A_2$ and $b' = b_1 A' + b_2$. Then $b' = e_1 A' + e_2 \bmod q$, where $e = (e_1, e_2)$ are the errors. So $(A', b')$ is an instance of LWE with the secret $e_1$, whose entries have the law $\chi$, and $A'$ is uniform. If $b$ is uniform, then $b'$ is uniform.
:::

The proof is @exr:latw-normal-form. A random $n \times n$ matrix modulo a prime $q$ is invertible with probability $\prod_{i=1}^{n} (1 - q^{-i}) > 1 - 1/(q-1)$, so a few extra samples always give a suitable $A_1$.

## LWE as a lattice problem

Where is the lattice? Put
$$ \Lambda_q(A) = \{ y \in \mathbb{Z}^m : y \equiv sA \pmod q \text{ for some } s \in \mathbb{Z}^n \} . $$ {#eq:latw-primal}
It contains $q\mathbb{Z}^m$, so it is a lattice of full rank, and it is generated by the rows of $A$ together with $q\mathbb{Z}^m$.

::: proposition prop:latw-primal (The lattice of LWE)
Let $q$ be a prime and let $A \in \mathbb{Z}_q^{n \times m}$ have rank $n$, with $m \ge n$.

(a) $\det \Lambda_q(A) = q^{m-n}$.

(b) $\Lambda_q(A)^* = \frac{1}{q} \Lambda_q^{\perp}(A)$.

(c) Let $b = sA + e \bmod q$, read as a vector of $\mathbb{Z}^m$. Then $\operatorname{dist}(b, \Lambda_q(A)) \le \lvert e \rvert$. If $\lvert e \rvert < \lambda_1(\Lambda_q(A))/2$, the closest point of $\Lambda_q(A)$ to $b$ is $y = b - e$, and $s$ follows from $y \equiv sA$ by Gaussian elimination.
:::

The proof is @exr:latw-primal. Part (c) says that search LWE is an instance of $\mathrm{BDD}$ on a random lattice of the form $\Lambda_q(A)$. Minkowski's bound @cor:latw-shortest gives $\lambda_1(\Lambda_q(A)) \le \sqrt m \, q^{1 - n/m}$, and for a random $A$ the value is near $\sqrt{m/(2\pi e)}\, q^{1 - n/m}$, as the volume of a ball predicts, and the error has length about $\sqrt m$ times its standard deviation. So for the right parameters the error is well below $\lambda_1/2$, and the closest point is unique. The running lattice is an example: it is $\Lambda_{11}^{\perp}((3, -1))$, and by (b) its dual is $\frac{1}{11} \Lambda_{11}((3, -1))$, which is the description of $L^*$ in @ex:latw-dual.

Part (b) gives a second attack, on the decision problem. Let $z \ne 0$ be a short vector of $\Lambda_q^{\perp}(A)$. Then
$$ \langle b, z \rangle = s A z^{T} + \langle e, z \rangle \equiv \langle e, z \rangle \pmod q , $$
which is small when $\lvert z \rvert \lvert e \rvert$ is small compared with $q$. For uniform $u$ the number $\langle u, z \rangle \bmod q$ is uniform. So a short vector of $\Lambda_q^{\perp}(A)$, a solution of SIS, distinguishes LWE from uniform. Both attacks reduce to finding short vectors in a lattice of dimension about $m$, and the best known algorithms for that take time exponential in $n$.

::: pitfall pit:latw-lwe-errors (The errors must not be too small, or too regular)
If the errors take only the values $-1$, $0$ and $1$, each sample gives the cubic equation $(b_j - \langle s, a_j \rangle + 1)(b_j - \langle s, a_j \rangle)(b_j - \langle s, a_j \rangle - 1) \equiv 0$ in the unknown $s$. Treat each monomial of degree at most $3$ in the entries of $s$ as a new unknown. With more samples than monomials, about $n^3/6$, the system is linear, and Gaussian elimination solves it in general. Our toy instances use such errors and few samples, which is fine for examples but not for a cipher. Regev's proof asks for Gaussian errors of width $\alpha q > 2\sqrt n$, and the schemes in use follow it.
:::

::: check chk:latw-lwe
1. With $q = 11$ and $s = (4, 9)$, which value of $b$ does the sample with the column $(3, 3)$ and the error $1$ give?
2. Why does the proof of @thm:latw-search-decision add the random shift $t$ to the secret?
3. Show that every $y \in \Lambda_q(A)$ is orthogonal modulo $q$ to every $z \in \Lambda_q^{\perp}(A)$.
:::
