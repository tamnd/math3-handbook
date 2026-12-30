---
title: Is there an orthonormal basis?
---

By @cor:hinn-isometry the Hall inner product is symmetric and positive definite, and on $\Lambda$ it takes values in $\mathbb{Z}$. So we may ask for a $\mathbb{Z}$-basis $u_1, \dots, u_r$ of $\Lambda^n$ with $\langle u_i, u_j \rangle = 1$ for $i = j$ and $0$ for $i \ne j$. We call it an orthonormal $\mathbb{Z}$-basis. In degree $1$ we have $h_1 = e_1 = m_1 = p_1$, of norm $1$. For $n \ge 2$ none of our four bases is orthonormal. The $h_\lambda$ and the $m_\lambda$ are dual to each other, and the $p_\lambda$ are orthogonal with the norms $z_\lambda$, but they are not a $\mathbb{Z}$-basis.

Degree $2$ shows what can happen. Here $h_2 = \frac{1}{2}(p_{11} + p_2)$ and $e_2 = \frac{1}{2}(p_{11} - p_2)$, with $z_{11} = z_2 = 2$. So

$$ \langle h_2, h_2 \rangle = \tfrac{1}{4} (2 + 2) = 1 , \qquad \langle e_2, e_2 \rangle = 1 , \qquad \langle h_2, e_2 \rangle = \tfrac{1}{4} (2 - 2) = 0 . $$

Since $m_{11} = e_2$ and $m_2 = h_2 - e_2$, the pair $h_2, e_2$ is a $\mathbb{Z}$-basis of $\Lambda^2$, and it is orthonormal. So is the pair $h_2, -e_2$. @fig:hinn-lattice draws $\Lambda^2$ in the coordinates of this basis.

::: figure fig:hinn-lattice {fig=d6-hinn-lattice width=0.5}
The lattice $\Lambda^2$ in the orthonormal basis $h_2, e_2$. The dashed circle has the radius $1$. Only four lattice vectors lie on it: $\pm h_2$ and $\pm e_2$. The vectors $m_2 = p_2$ and $p_{11}$ have the norm $2$.
:::

The figure suggests that the orthonormal bases of $\Lambda^2$ differ only by order and signs. The next proposition proves this for all lattices of this kind.

::: proposition prop:hinn-orthonormal-unique (At most one orthonormal basis) {lean="none: Mathlib has no ring of symmetric functions in infinitely many variables"}
Let $n \ge 0$, and let $u_1, \dots, u_r$ and $v_1, \dots, v_r$ be two orthonormal $\mathbb{Z}$-bases of $\Lambda^n$. Then there are a permutation $\sigma$ of $\{1, \dots, r\}$ and signs $\varepsilon_i \in \{1, -1\}$ with $v_i = \varepsilon_i u_{\sigma(i)}$ for all $i$.
:::

::: proof
Since the $u_j$ form a $\mathbb{Z}$-basis, $v_i = \sum_j c_{ij} u_j$ with integers $c_{ij}$. Let $C = (c_{ij})$. By bilinearity and the orthonormality of the $u_j$, we get $\langle v_i, v_k \rangle = \sum_j c_{ij} c_{kj}$, the entry $(i, k)$ of $C C^{\mathsf{T}}$. The $v_i$ are orthonormal, so $C C^{\mathsf{T}} = I$.

For $k = i$ this says $\sum_j c_{ij}^2 = 1$. A sum of squares of integers is $1$ only if one square is $1$ and the others are $0$. So row $i$ of $C$ has one entry $\pm 1$, in the column $\sigma(i)$, and zeros elsewhere. Then $v_i = \varepsilon_i u_{\sigma(i)}$ with $\varepsilon_i = c_{i \sigma(i)}$. If $\sigma(i) = \sigma(k)$ for some $i \ne k$, the entry $(i, k)$ of $C C^{\mathsf{T}}$ is $\varepsilon_i \varepsilon_k \ne 0$, which is false. So $\sigma$ is injective, and it is a permutation.
:::

In the proof $C$ is an integer matrix with orthogonal rows of norm $1$, and so it is a signed permutation matrix. The proof uses only that the form is symmetric, takes values in $\mathbb{Z}$ and has a basis of this kind. So the result holds for each lattice with such a form.

The proposition proves uniqueness, not existence. Is there an orthonormal $\mathbb{Z}$-basis of $\Lambda^n$ for every $n$? The vectors of norm $1$ would be the $\pm u_i$. In degree $n$ we know two of them: $\langle h_n, h_n \rangle = N_{(n),(n)} = 1$, and $\langle e_n, e_n \rangle = \langle \omega h_n, \omega h_n \rangle = 1$. Chapter 4 finds the full basis for each $n$, the Schur functions.

## The forgotten functions

The fifth family of the chapter comes from $\omega$. By @thm:symf-omega the map $\omega$ is a ring automorphism of $\Lambda$ that maps $h_k$ to $e_k$, so it maps $h_\lambda$ to $e_\lambda$. It maps the dual partner $m_\lambda$ of $h_\lambda$ to a new function.

::: definition def:hinn-forgotten (Forgotten symmetric function) {lean="none: Mathlib has no ring of symmetric functions in infinitely many variables"}
For a partition $\lambda$, the **forgotten symmetric function** is $f_\lambda = \omega(m_\lambda)$.
:::

For example, $m_2 = p_2$ and $\omega(p_2) = -p_2$, so $f_2 = -m_2$. Also $m_{11} = e_2$, so $f_{11} = h_2 = m_2 + m_{11}$. Some books use the opposite sign convention: they set $f_\lambda = \varepsilon_\lambda \, \omega(m_\lambda)$. Before you use a formula from another book, check which convention it follows.

::: proposition prop:hinn-forgotten (The dual basis of the e) {lean="none: Mathlib has no ring of symmetric functions in infinitely many variables"}
For each $n$, the $f_\lambda$ with $\lambda \vdash n$ form a $\mathbb{Z}$-basis of $\Lambda^n$, and $\langle e_\lambda, f_\mu \rangle = 1$ for $\lambda = \mu$ and $0$ for $\lambda \ne \mu$. So

$$ \prod_{i, j \ge 1} \frac{1}{1 - x_i y_j} = \sum_\lambda e_\lambda(x) \, f_\lambda(y) . $$
:::

::: proof
The map $\omega$ maps $\Lambda^n$ onto itself, and $\omega^2 = 1$, so it is a bijection of $\Lambda^n$. It maps the $\mathbb{Z}$-basis $m_\lambda$ to the $f_\lambda$, so these form a $\mathbb{Z}$-basis. By part 4 of @cor:hinn-isometry, $\langle e_\lambda, f_\mu \rangle = \langle \omega h_\lambda, \omega m_\mu \rangle = \langle h_\lambda, m_\mu \rangle$, and this is $1$ for $\lambda = \mu$ and $0$ otherwise. So $(e_\lambda)$ and $(f_\lambda)$ are dual bases, and @thm:hinn-dual-bases gives the identity.
:::

@fig:hinn-bases collects the three pairs of dual bases. The involution $\omega$ exchanges the top row with the bottom row, and it fixes the middle row up to the signs $\varepsilon_\lambda$.

::: figure fig:hinn-bases {fig=d6-hinn-bases width=0.7}
Three pairs of dual bases of $\Lambda_{\mathbb{Q}}$: $h_\lambda$ and $m_\lambda$, $p_\lambda$ and $p_\lambda / z_\lambda$, $e_\lambda$ and $f_\lambda$. The involution $\omega$ maps $h_\lambda$ to $e_\lambda$ and $m_\lambda$ to $f_\lambda$. All the bases except $p_\lambda$ and $p_\lambda / z_\lambda$ are $\mathbb{Z}$-bases of $\Lambda$.
:::

::: check chk:hinn-orthonormal
1. Find all ordered orthonormal $\mathbb{Z}$-bases of $\Lambda^2$. How many are there?
2. Show that $\langle h_n, e_n \rangle = 0$ for $n \ge 2$. Hint: $\langle h_n, g \rangle$ is the coefficient of $m_{(n)}$ in $g$.
3. Write $f_{21}$ in the basis $m_\mu$ of $\Lambda^3$.
:::
