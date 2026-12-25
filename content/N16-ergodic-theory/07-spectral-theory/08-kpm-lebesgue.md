---
title: Lebesgue spectrum
---

At the other end are systems whose operator moves each function of a suitable basis to a function that is orthogonal to it. Let $L^2_0(\mu) = \{ f \in L^2(\mu) : \int f \, d\mu = 0 \}$.

::: definition def:kpm-lebesgue (Countable Lebesgue spectrum)
An invertible system has **countable Lebesgue spectrum** if there are functions $f_1, f_2, \dots$ in $L^2_0(\mu)$, infinitely many, such that the functions $U^n f_j$ with $n \in \mathbb{Z}$ and $j \ge 1$ form an orthonormal basis of $L^2_0(\mu)$.
:::

Then $\sigma_{f_j} = m$ and $L^2_0(\mu) = Z(f_1) \oplus Z(f_2) \oplus \cdots$. So on $L^2_0(\mu)$ the operator $U$ is the multiplication by $e_1$ on countably many copies of $L^2(\mathbb{T}, m)$.

::: theorem thm:kpm-lebesgue (Systems with countable Lebesgue spectrum)
1. Any two systems with countable Lebesgue spectrum are spectrally isomorphic. They are mixing.
2. Each two-sided Bernoulli shift with at least two symbols of positive probability has countable Lebesgue spectrum. The symbols may come from any standard probability space, if no symbol has the probability $1$.
3. Each ergodic toral automorphism has countable Lebesgue spectrum.
:::

::: proof
1. Let $f_j$ and $f_j'$ be the functions for the two systems. The unitary map with $U^n f_j \mapsto (U')^n f_j'$ and $1 \mapsto 1$ is a spectral isomorphism. For $n \to \infty$ the product $\langle U^n h, h' \rangle$ is $0$ from some $n$ on if $h$ and $h'$ are elements of the basis of $L^2_0(\mu)$. So the system is mixing by @prop:wmx-dense-family.
2. Let $p$ be the measure on the set $S$ of the symbols. The space $L^2(S, p)$ is separable. Let $u_0 = 1, u_1, u_2, \dots$ be an orthonormal basis of it, finite or infinite. It has at least the element $u_1$. For a function $\kappa$ from $\mathbb{Z}$ to the indices that is $0$ outside a finite set let
$$ u_\kappa(x) = \prod_{i \in \mathbb{Z}} u_{\kappa(i)}(x_i) . $$ {#eq:kpm-products}
The coordinates are independent, so the inner product of $u_\kappa$ and $u_\iota$ is $\prod_i \langle u_{\kappa(i)}, u_{\iota(i)} \rangle$. So the $u_\kappa$ are orthonormal. The indicator of a cylinder is a product of functions of single coordinates, and each of them is a limit in $L^2(S, p)$ of combinations of the $u_j$. So the $u_\kappa$ span a dense subspace. They are an orthonormal basis of $L^2(\mu)$, and those with $\kappa \ne 0$ are one of $L^2_0(\mu)$.

   The operator $U$ maps $u_\kappa$ to $u_{\kappa'}$ with $\kappa'(i) = \kappa(i - 1)$. So it permutes the basis, and for $\kappa \ne 0$ all $U^n u_\kappa$ are different. We take one $f_j$ from each orbit. There are infinitely many orbits, because the $\kappa$ that are $1$ at $0$ and at $s$ and $0$ elsewhere lie in different orbits for $s = 1, 2, 3, \dots$
3. Let $A$ be the matrix and $B = A^{\mathsf T}$. By @eq:mps-wave-toral $U e_k = e_{Bk}$ for $k \in \mathbb{Z}^d$, and $B$ is a bijection of $\mathbb{Z}^d$. By the proof of @thm:wmx-toral the vectors $B^n k$ with $n \in \mathbb{Z}$ are all different if $k \ne 0$. So the waves $e_k$ with $k \ne 0$ split into infinite orbits, and we take one wave from each. The matrices $B$ and $B^{-1}$ have integer entries, so $k$ and $Bk$ have the same greatest common divisor of their coordinates. So the vectors $(j, 0, \dots, 0)$ with $j = 1, 2, 3, \dots$ lie in different orbits, and there are infinitely many.
:::

@fig:kpm-orbits shows some orbits of part 3 for the cat map.

::: figure fig:kpm-orbits {fig=n16-kpm-orbits width=0.8}
The nonzero integer vectors $k$ with $\lvert k_1 \rvert, \lvert k_2 \rvert \le 8$ under the transpose of the cat matrix. The curves join the points of five orbits. A ring marks the point of each orbit that is closest to the origin.
:::

So all these Bernoulli shifts and toral automorphisms have the same operator. A number that separates them cannot come from $U$ only. Chapter 8 finds one, the entropy.

::: example ex:kpm-doubling (The doubling map)
Here $U e_k = e_{2k}$. The waves $e_j$ with odd $j$ and their images $U^i e_j = e_{2^i j}$ with $i \ge 0$ are the orthonormal basis of $L^2_0(m)$. The orbits begin at $e_j$ and have no past, so $U$ is not unitary. For $f = \sum_{j,i} c_{j,i} \, U^i e_j$ the measure $\sigma_f$ has the density $\sum_j \big\lvert \sum_i c_{j,i} e_i \big\rvert^2$. For $f = e_1 + e_2$ this is $\lvert 1 + e_1 \rvert^2 = 2 + 2 \cos 2\pi x$.
:::

The space $H_c$ of the skew product in @ex:kpm-skew has such a basis too. So a system can have a part with discrete spectrum and a part with Lebesgue spectrum.

::: check chk:kpm-lebesgue
1. Which measures are the $\sigma_{f_n}$ of @thm:kpm-spectral-theorem for the cat map on $L^2_0(m)$?
2. Let $T$ have countable Lebesgue spectrum. Does $T^2$ have it?
3. Let $d \ge 1$. Show that the set of the $k \in \mathbb{Z}^2$ whose coordinates have the greatest common divisor $d$ is a union of orbits of the cat matrix.
:::
