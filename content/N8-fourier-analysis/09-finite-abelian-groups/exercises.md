---
title: Exercises
---

::: exercise exr:fagr-z4 {level=1}
Write the table of the characters of $\mathbb{Z}/4\mathbb{Z}$, and check the orthogonality of $\chi_1$ and $\chi_3$ by adding four numbers.
:::

::: exercise exr:fagr-indicator {level=1}
Let $f$ be $1$ at the class $0$ of $\mathbb{Z}/N\mathbb{Z}$ and $0$ at the others. Find $\hat f$, and check Plancherel's identity for it.
:::

::: exercise exr:fagr-count-64 {level=1}
How many complex multiplications does the radix-2 transform take on $64$ points, by the rule of Section 9.6? Compare with the direct sum.
:::

::: exercise exr:fagr-bits {level=2}
Find all characters of $(\mathbb{Z}/2\mathbb{Z})^3$. How many of them have the value $1$ at both $(1, 1, 0)$ and $(0, 1, 1)$?
:::

::: exercise exr:fagr-mod-eight {level=2}
Show that every element of $(\mathbb{Z}/8\mathbb{Z})^\times$ has the square $1$. Find the Dirichlet characters modulo $8$, and write the indicator of the class $3$ as a linear combination of them.
:::

::: exercise exr:fagr-circulant-row {level=2}
Find the eigenvalues of the circulant matrix with the first row $(2, -1, 0, -1)$, and an orthonormal basis of eigenvectors of it.
:::

::: exercise exr:fagr-walsh-square {level=2}
Prove by induction from @eq:fagr-walsh-blocks, without characters, that $W_n$ is symmetric and $W_n^2 = 2^n I$.
:::

::: exercise exr:fagr-six {level=2}
Compute the plain sums of $a = (1, 2, 3, 4, 5, 6)$ by @eq:fagr-coprime-step with $p = 2$ and $q = 3$. How many multiplications does the method count, and how many the direct sum?
:::

::: exercise exr:fagr-cube-walk {level=2}
A walker on $(\mathbb{Z}/2\mathbb{Z})^n$ starts at $0$. In each step it stays with probability $\frac12$. Otherwise it changes one of the $n$ bits, each with the same probability.

1. Show that the step multiplies the coefficient of $\chi_a$ by $1 - \frac{|a|}{n}$, where $|a|$ is the number of ones in $a$.
2. For $n = 3$ find the probability $p_t(0)$ of being at $0$ after $t$ steps. Check the case $t = 2$ by listing the paths.
:::

::: exercise exr:fagr-poisson {level=3}
Let $H$ be a subgroup of $G$. Prove the Poisson summation formula
$$ \frac{1}{|H|} \sum_{x \in H} f(x) = \sum_{\chi = 1 \text{ on } H} \hat f(\chi) , $$
and deduce for $G = \mathbb{Z}/N\mathbb{Z}$ with $N = mn$ that
$$ \frac1n \sum_{j=0}^{n-1} f(mj) = \sum_{l=0}^{m-1} \hat f(ln) . $$
Which formula of Section 9.3 is the case $H = G$?
:::

::: exercise exr:fagr-orthogonality-again {level=3}
Prove @thm:fagr-orthogonality in a second way. Show that the values of a character $\chi \ne \chi_0$ are all the $m$-th roots of unity for some $m \ge 2$, and that each value is taken equally often. Then use @thm:uni-sum-zero.
:::

::: exercise exr:fagr-inversion-again {level=3}
Prove @thm:fagr-inversion without using that the characters form a basis. First show that $\sum_\chi \chi(x) = 0$ for $x \ne 0$, with a character $\psi$ such that $\psi(x) \ne 1$. Then insert the definition of $\hat f(\chi)$ into the right side of @eq:fagr-inversion.
:::

::: exercise exr:fagr-radix-three {level=3}
Let $N = 3m$. Find three formulas like @eq:fagr-step for $A_k$, $A_{k+m}$ and $A_{k+2m}$ with $0 \le k < m$. Prove that for $N = 3^n$ the method takes $\frac{2N}{3} \log_3 N$ multiplications by the factors $\omega_N^{-sk}$ with $s = 1, 2$, if products with the fixed cube roots of unity are not counted.
:::

::: exercise exr:fagr-double-dual-again {level=3}
Prove @thm:fagr-double-dual by hand for $G = \mathbb{Z}/N\mathbb{Z}$: list the characters of $\hat G$. Then show that if the theorem holds for $G$ and for $H$, it holds for $G \times H$.
:::

::: exercise exr:fagr-cooley-tukey {level=4 source=cooley1965}
Cooley and Tukey count one operation for each product followed by an addition.

1. For $N = r_1 r_2$ compute @eq:fagr-general-step with $p = r_1$ and $m = r_2$ by direct sums. Show that $N(r_1 + r_2)$ operations are enough.
2. Show that $N(r_1 + \dots + r_n)$ operations are enough for $N = r_1 \cdots r_n$.
3. Let all $r_i$ be equal to $r$. Show that the number is $N \log_2 N \cdot \frac{r}{\log_2 r}$, and find the integer $r \ge 2$ for which it is least. How much is gained against $r = 2$?
:::

::: exercise exr:fagr-dirichlet-four {level=4 source=dirichlet1837}
Follow Dirichlet's proof for $q = 4$. Let $\chi$ be the character modulo $4$ with $\chi(3) = -1$.

1. Show that $\frac23 \le L(s, \chi) \le 1$ for $s \ge 1$, and that $L(1, \chi) = \frac{\pi}{4}$.
2. Show that $L(s, \chi) = \prod_p \big( 1 - \chi(p) p^{-s} \big)^{-1}$ for $s > 1$. Deduce that $\sum_p \chi(p) p^{-s}$ stays bounded as $s \to 1$.
3. Conclude that there are infinitely many primes $p \equiv 1$ and infinitely many primes $p \equiv 3 \pmod 4$.
:::

::: exercise exr:fagr-compute {level=2 compute=true}
Write the direct transform and the radix-2 transform in place. For $N = 2^4, 2^6, \dots, 2^{16}$ and random real numbers $a_j$ in $[-1, 1]$, print the two numbers of multiplications, the two times, and the largest difference between the two results. The direct sum at $2^{16}$ takes $4.3 \cdot 10^9$ multiplications, which can be several minutes, so start with smaller $N$. By which factor does each time grow when $N$ becomes four times as large?
:::

::: exercise exr:fagr-lean {level=2 lean=true}
Mathlib's `ZMod.dft` is the plain sum on `ZMod N`. State and prove in Lean that the transform of the transform of `Φ : ZMod N → ℂ` is $j \mapsto N \, \Phi(-j)$. Why is the factor here $N$, while it is $\frac{1}{|G|}$ in @eq:fagr-twice?
:::

## Talk about it

- A wave on a clock with eight hours cannot turn faster than $\chi_4$. Explain to a classmate why $\chi_7$ is a slow wave, and how this is related to wheels that seem to turn backward in a film.
- The transform on $G$ needs no integral and no limit. Discuss which steps of Chapter 3 become shorter for a finite group.
- Project: record a second of a musical tone, compute its fast transform, and find the notes from the largest coefficients. Explain how the length of the recording limits the precision of the frequencies.
