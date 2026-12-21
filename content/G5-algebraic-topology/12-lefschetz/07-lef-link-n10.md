---
title: "Link: periodic points and zeta functions"
---

N10 studies the cat map as a dynamical system, and counts its periodic points by a determinant. This section reads that count as a Lefschetz number, and turns the counts into a zeta function. Nothing later in G5 depends on it.

## Periodic points of the cat map {#sec:lef-link-periodic link=N10}

N10 calls $f_A$ a hyperbolic toral automorphism when $\det A = \pm 1$ and no eigenvalue of $A$ has modulus $1$, and the cat map is the case of @eq:sst-cat-matrix (@def:sst-cat-map). A point is periodic of period dividing $n$ when it is fixed by $f_A^n = f_{A^n}$. By @thm:lef-torus their number is $|L(f_A^n)|$, with
$$ L(f_A^n) = \det(I - A^n) = 1 - \operatorname{tr} A^n + \det A^n = 2 - (\lambda^n + \lambda^{-n}) , $$
where $\lambda = \frac{3 + \sqrt{5}}{2}$ and $\lambda^{-1}$ are the eigenvalues of $A$. Since $\lambda^n + \lambda^{-n} > 2$ for $n \ge 1$, the number of points fixed by $f_A^n$ is
$$ N_n = \lambda^n + \lambda^{-n} - 2 , $$
which is @eq:sst-cat-count of @prop:sst-cat-periodic. N10 proves it with the lattice count of @lem:sst-lattice-count, part 2 of @thm:lef-torus for $2 \times 2$ matrices. Here the Lefschetz number also gives a sign: $L(f_A^n) = -N_n$, so each periodic point has the index $-1$.

The numbers $\lambda^n + \lambda^{-n}$ are integers, the traces of $A^n$. With the golden ratio $\phi = \frac{1 + \sqrt{5}}{2}$ we have $\lambda = \phi^2$. So $\operatorname{tr} A^n = \phi^{2n} + \phi^{-2n}$ is the Lucas number $\ell_{2n}$, where $\ell_0 = 2$, $\ell_1 = 1$ and $\ell_{m+1} = \ell_m + \ell_{m-1}$. The values $\ell_2, \ell_4, \ldots, \ell_{10}$ are $3, 7, 18, 47, 123$, and $N_n = \ell_{2n} - 2$ gives $1, 5, 16, 45, 121$. The counts grow like $\lambda^n$, so $\frac{1}{n} \log N_n \to \log \lambda = 2 \log \phi$ (@fig:lef-counts).

::: figure fig:lef-counts {fig=g5-lef-counts width=0.8}
The counts $N_n = |\det(I - A^n)|$ of the cat map for $n = 1, \ldots, 20$, on a logarithmic scale. The dots lie close to the line of $\lambda^n$, of slope $\log \lambda$ with $\lambda = \phi^2$, and $N_{20} = \ell_{40} - 2 = 228826125$.
:::

## The zeta function {#sec:lef-link-zeta link=N10}

Artin and Mazur collected the counts of a map in one function [@artin1965], the zeta function $\zeta_f(t) = \exp \big( \sum_{n \ge 1} N_n t^n / n \big)$ of @def:symb-zeta. For the cat map, $\sum_n \lambda^n t^n / n = - \log(1 - \lambda t)$, so
$$ \zeta_{f_A}(t) = \frac{(1 - t)^2}{(1 - \lambda t)(1 - \lambda^{-1} t)} = \frac{(1 - t)^2}{1 - 3 t + t^2} . $$
It is a rational function, like the zeta function of a shift of finite type in @thm:symb-zeta.

The Lefschetz numbers explain the rationality. For any map $f$ of a finite CW complex, put $\zeta^L_f(t) = \exp \big( \sum_n L(f^n) t^n / n \big)$. Let $f_{*k}$ be the map on $H_k(X; \mathbb{Q})$. Then $L(f^n) = \sum_k (-1)^k \operatorname{tr} f_{*k}^n$, and $\sum_n \operatorname{tr}(B^n) t^n / n = - \log \det(I - t B)$ for a square matrix $B$. So
$$ \zeta^L_f(t) = \prod_k \det(I - t f_{*k})^{(-1)^{k+1}} , $$
which is always rational. For the cat map $L(f^n) = - N_n$, and $\zeta^L_{f_A} = 1 / \zeta_{f_A}$, which is $\det(I - t A) / (1 - t)^2$. Smale asked whether the zeta function of each diffeomorphism of his Axiom A is rational [@smale1967], and Manning proved that it is [@manning1971]. There the periodic points can have both signs, and the proof needs more than the Lefschetz numbers.
