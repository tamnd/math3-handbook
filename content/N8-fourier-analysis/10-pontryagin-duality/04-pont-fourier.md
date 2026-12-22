---
title: The Fourier transform on a group
---

::: definition def:pont-fourier (Fourier transform on $G$)
Let $G$ be an LCA group with the Haar measure $dx$, and let $f \in L^1(G)$. The **Fourier transform on a locally compact abelian group** sends $f$ to the function
$$ \hat f(\chi) = \int_G f(x) \, \overline{\chi(x)} \, dx , \qquad \chi \in \hat G . $$ {#eq:pont-fourier}
:::

With the coordinates of @thm:pont-dual-examples this is the last column of the table in Section 10.1. We write $\hat f(\xi)$, $\hat f(n)$, $\hat f(\theta)$ and $\hat f(k)$ for the value at the character with that coordinate. By @prop:pont-gelfand, $\hat f(\chi) = \varphi_\chi(f)$. So $f \mapsto \hat f$ is the [[gelfand-transform|Gelfand transform]] of $L^1(G)$ (@def:gelf-transform), and its algebraic properties hold for every group:
$$ \widehat{f * g} = \hat f \, \hat g , \qquad \widehat{\tau_h f}(\chi) = \overline{\chi(h)} \, \hat f(\chi) , \qquad \widehat{\psi f}(\chi) = \hat f(\chi \overline{\psi}) , \qquad \widehat{f^*} = \overline{\hat f} , $$ {#eq:pont-rules}
where $\psi \in \hat G$ and $f^*(x) = \overline{f(-x)}$. The first is @eq:pont-multiplicative, and the others follow from the invariance of the measure.

::: proposition prop:pont-riemann-lebesgue (Riemann-Lebesgue lemma on $G$)
Let $f \in L^1(G)$. Then $\hat f$ is continuous on $\hat G$ with $|\hat f| \le \lVert f \rVert_1$, and it vanishes at infinity: for each $\varepsilon > 0$ the set $\{ \chi : |\hat f(\chi)| \ge \varepsilon \}$ is compact.
:::

::: proof
The bound holds since $|\chi| = 1$, and continuity is part 2 of @prop:pont-gelfand. Let $D = \hat G \cup \{0\}$ be the weak-star compact set in the proof of part 3. On it $\varphi \mapsto \varphi(f)$ is continuous, with the value $0$ at $\varphi = 0$. So $\{\varphi \in D : |\varphi(f)| \ge \varepsilon\}$ is closed in $D$, hence compact, and it lies in $\hat G$.
:::

On $\mathbb{R}^n$ and on $\mathbb{T}$ this is the lemma of Chapters 5 and 1, and it is proved here without an approximation by smooth functions. On $\mathbb{Z}$ it says only that $\hat f$ is continuous, since $\hat{\mathbb{Z}}$ is compact.

The transforms $\hat f$ form a subalgebra of the space $C_0(\hat G)$ of the continuous functions that vanish at infinity. By @eq:pont-rules it contains $\overline{\hat f}$ with $\hat f$. It separates the points of $\hat G$, and no $\chi$ is a common zero. So by the theorem of Stone and Weierstrass (@lem:gelf-complex-sw), applied on $D$, the transforms are dense in $C_0(\hat G)$.

## Compact and discrete groups

::: theorem thm:pont-compact-discrete (Compact and discrete groups)
Let $G$ be an LCA group.

1. If $G$ is compact, then $\hat G$ is discrete.
2. If $G$ is discrete, then $\hat G$ is compact.
:::

::: proof
1. Take $K = G$ and $\varepsilon = 1$ in @eq:pont-neighbourhood. For $\chi \in W(G, 1)$ the image $\chi(G)$ is a subgroup of the circle in the half plane $\operatorname{Re} z > \frac12$. If it contained some $e^{i\alpha} \ne 1$ with $0 < |\alpha| < \frac{\pi}{3}$, a power $e^{im\alpha}$ would have $\frac{\pi}{3} \le |m\alpha| \le \frac{2\pi}{3}$, outside this half plane. So $W(G, 1) = \{1\}$. Hence $1$ is an open point of $\hat G$, and by translation every point is open.
2. The compact subsets of a discrete group are finite, so $\hat G$ has the topology of pointwise convergence. It is the subspace of the maps $\chi$ in the product $\mathbb{T}^G$ with $\chi(x + y) = \chi(x) \chi(y)$ for all $x, y$. These conditions are closed, and $\mathbb{T}^G$ is compact by Tychonoff's theorem (@thm:tych-tychonoff).
:::

On a compact group the characters are orthogonal. Let the Haar measure have total mass $1$. If $\chi \ne 1$, choose $h$ with $\chi(h) \ne 1$. By invariance $\int \chi(x) \, dx = \chi(h) \int \chi(x) \, dx$, so
$$ \int_G \chi(x) \, \overline{\psi(x)} \, dx = \begin{cases} 1 , & \chi = \psi , \\ 0 , & \chi \ne \psi . \end{cases} $$ {#eq:pont-orthogonal}
This gives the orthonormal system $e_n$ on $\mathbb{T}$ and the orthogonality relations of Chapter 9 by one argument.

## Products

::: proposition prop:pont-dual-product (The dual of a product)
Let $G$ and $H$ be LCA groups. For $\chi \in \hat G$ and $\psi \in \hat H$ let $(\chi \otimes \psi)(x, y) = \chi(x) \psi(y)$. Then $(\chi, \psi) \mapsto \chi \otimes \psi$ is an isomorphism of topological groups $\hat G \times \hat H \cong \widehat{G \times H}$.
:::

::: proof
The map is a homomorphism. A character $\omega$ of $G \times H$ satisfies $\omega(x, y) = \omega(x, 0) \, \omega(0, y)$, so it comes from $\chi = \omega(\cdot, 0)$ and $\psi = \omega(0, \cdot)$ and from no other pair. A compact subset of $G \times H$ lies in a product $K \times L$ of compact sets, its projections, and we may assume $0 \in K$ and $0 \in L$. If $|\chi - 1| < \frac{\varepsilon}{2}$ on $K$ and $|\psi - 1| < \frac{\varepsilon}{2}$ on $L$, then $|\chi \otimes \psi - 1| < \varepsilon$ on $K \times L$. Conversely, if $|\chi \otimes \psi - 1| < \varepsilon$ on $K \times L$, the points $(x, 0)$ and $(0, y)$ give $|\chi - 1| < \varepsilon$ on $K$ and $|\psi - 1| < \varepsilon$ on $L$.
:::

So the dual of $\mathbb{R}^n$ is $\mathbb{R}^n$ with the characters $e^{2\pi i x \cdot \xi}$. The dual of the torus $\mathbb{T}^m$ is $\mathbb{Z}^m$, with the characters $e^{i(n_1 \theta_1 + \dots + n_m \theta_m)}$. @fig:pont-torus shows the case $m = 2$. For functions of the form $f(x) g(y)$ the transform is $\hat f(\chi) \hat g(\psi)$.

::: figure fig:pont-torus {fig=n8-pont-torus width=0.95}
Left: the torus $\mathbb{T}^2$, drawn as the square $[0, 2\pi)^2$ with opposite sides glued, and the lines on which the character $e^{i(2\theta_1 + \theta_2)}$ has the value $1$. Right: its dual $\mathbb{Z}^2$, with the point $(2, 1)$ of this character marked. The arrow has the direction $(2, 1)$, and it is perpendicular to the lines.
:::

A finite abelian group is a product of cyclic groups. If $G = \mathbb{Z}/n_1\mathbb{Z} \times \dots \times \mathbb{Z}/n_r\mathbb{Z}$, then $\hat G$ is isomorphic to $G$, as in Chapter 9. The proposition also gives a program that lists the characters.

::: algorithm alg:pont-characters (The characters of a finite product of cyclic groups)
1. input: the orders $n_1, \dots, n_r$ and an element $x = (x_1, \dots, x_r)$.
2. Let $M = n_1 \cdots n_r$. For each index $k = 0, \dots, M - 1$ write $k$ in mixed radix as $(k_1, \dots, k_r)$ with $0 \le k_i < n_i$.
3. Compute $t = \sum_i \frac{k_i x_i \bmod n_i}{n_i}$ and store $e^{2\pi i t}$.
4. output: the values at $x$ of the $M$ characters.
:::

```go file=examples/N8/lca/lca.go region=characters
for k := range vals {
    t, q := 0.0, k
    for i, n := range orders {
        t += float64(q%n*x[i]%n) / float64(n)
        q /= n
    }
    sin, cos := math.Sincos(2 * math.Pi * t)
    vals[k] = complex(cos, sin)
}
```

For $G = \mathbb{Z}/2\mathbb{Z} \times \mathbb{Z}/3\mathbb{Z}$ and $x = (1, 1)$ the program lists the $6$ sixth roots of unity, each once. So $x$ generates $G$, and $G \cong \mathbb{Z}/6\mathbb{Z}$. For $\mathbb{Z}/2\mathbb{Z} \times \mathbb{Z}/4\mathbb{Z}$ and $x = (1, 1)$ it finds only the $4$ fourth roots of unity, each twice.

::: check chk:pont-fourier
1. What is $\hat f(1)$, the value at the trivial character, for $f \in L^1(G)$?
2. Is the dual of the discrete group $\mathbb{Q}$ compact?
3. Which characters of $\mathbb{T}^2$ are constant on the diagonal $\{(\theta, \theta)\}$?
:::
