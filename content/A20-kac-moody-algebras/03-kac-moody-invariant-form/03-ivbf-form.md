---
title: The form on the algebra
---

Invariance forces the values of the form in each degree. We prove that these forced values fit together, and that the result is nondegenerate.

Let $A$ be symmetrizable as in @sec:ivbf-cartan, with $D$ and $\mathfrak{h}''$ chosen, and let $\mathfrak{g} = \mathfrak{g}(A)$. For $j \in \mathbb{Z}$ let $\mathfrak{g}_j$ be the sum of the $\mathfrak{g}_\alpha$ with $\operatorname{ht}(\alpha) = j$. So $\mathfrak{g}_0 = \mathfrak{h}$ and $[\mathfrak{g}_j, \mathfrak{g}_k] \subseteq \mathfrak{g}_{j+k}$. Since $\mathfrak{n}_+$ is spanned by the brackets $[e_{i_1}, [e_{i_2}, \dots, e_{i_k}]]$ (@sec:kmal-big), we have $\mathfrak{g}_j = [\mathfrak{g}_1, \mathfrak{g}_{j-1}]$ and $\mathfrak{g}_{-j} = [\mathfrak{g}_{-1}, \mathfrak{g}_{-j+1}]$ for $j \ge 2$. Put $\mathfrak{g}(N) = \bigoplus_{|j| \le N} \mathfrak{g}_j$.

::: theorem thm:ivbf-form (The invariant form) {lean="none: planned for Math3/A20/Ch03Form.lean, which is not written yet"}
There is a unique invariant bilinear form $(\cdot \mid \cdot)$ on $\mathfrak{g}(A)$ whose restriction to $\mathfrak{h}$ is the form of @prop:ivbf-cartan. It is symmetric, and:

1. $(\mathfrak{g}_\alpha \mid \mathfrak{g}_\beta) = 0$ unless $\alpha + \beta = 0$, and $(e_i \mid f_j) = \delta_{ij}\varepsilon_i$;
2. it is nondegenerate, and for each root $\alpha$ it puts $\mathfrak{g}_\alpha$ and $\mathfrak{g}_{-\alpha}$ in duality.
:::

::: definition def:ivbf-standard (Standard invariant form) {lean="none: planned for Math3/A20/Ch03Form.lean, which is not written yet"}
The form of @thm:ivbf-form is the **standard invariant form** of $\mathfrak{g}(A)$ for the choice of $D$ and $\mathfrak{h}''$.
:::

The uniqueness fixes the form on $\mathfrak{h}$ and asks nothing else, not even symmetry. The only freedom is in $D$ and $\mathfrak{h}''$.

::: proof
*Weights.* Let $\varphi$ be any invariant bilinear form, $x \in \mathfrak{g}_\alpha$, $y \in \mathfrak{g}_\beta$ and $h \in \mathfrak{h}$. Then $-\langle \alpha, h \rangle \varphi(x, y) = \varphi([x, h], y) = \varphi(x, [h, y]) = \langle \beta, h \rangle \varphi(x, y)$. So $\varphi(x, y) = 0$ unless $\alpha + \beta = 0$.

*Uniqueness.* Let $\psi$ be the difference of two such forms. It is invariant and $0$ on $\mathfrak{h} \times \mathfrak{h}$. Choose $h$ with $\langle \alpha_i, h \rangle \ne 0$. Then $\langle \alpha_i, h \rangle \psi(e_i, f_i) = \psi([h, e_i], f_i) = \psi(h, \alpha_i^\vee) = 0$, and in the same way $\psi(f_i, e_i) = 0$. For $\operatorname{ht}(\alpha) \ge 2$, an element of $\mathfrak{g}_\alpha$ is a sum of brackets $[e_i, x_i]$, and $\psi([e_i, x_i], y) = \psi(e_i, [x_i, y])$ with $[x_i, y] \in \mathbb{C}f_i$. So $\psi(\mathfrak{g}_\alpha, \mathfrak{g}_{-\alpha}) = 0$, and in the same way $\psi(\mathfrak{g}_{-\alpha}, \mathfrak{g}_\alpha) = 0$. With the weights, $\psi = 0$.

*Existence.* We build forms on $\mathfrak{g}(N)$, each extending the previous one, with the property $P(N)$:

- (a) the form is symmetric, it is the form of @prop:ivbf-cartan on $\mathfrak{h}$, and $(\mathfrak{g}_\alpha \mid \mathfrak{g}_\beta) = 0$ unless $\alpha + \beta = 0$;
- (b) $([x, y] \mid z) = (x \mid [y, z])$ for $x \in \mathfrak{g}_i$, $y \in \mathfrak{g}_j$, $z \in \mathfrak{g}_k$ with $|i|, |j|, |k|, |i + j|, |j + k| \le N$.

By (a), both sides of (b) vanish unless $i + j + k = 0$, and then $|i + j| = |k|$ and $|j + k| = |i|$.

For $N = 1$ put $(e_i \mid f_j) = (f_j \mid e_i) = \delta_{ij}\varepsilon_i$ and $0$ on pairs of homogeneous elements whose degrees do not add up to $0$. In (b) the three degrees are $1, -1, 0$ in some order, or all $0$, when both sides are $0$. So let $x, y, z$ be $e_i, f_j, h$ in some order. By @eq:ivbf-cartan both sides of (b) equal $\delta_{ij}\varepsilon_i\langle \alpha_i, h \rangle$ for the orders $(e_i, f_j, h)$, $(f_j, h, e_i)$, $(h, e_i, f_j)$, and its negative for the other three. For example $([e_i, f_j] \mid h) = \delta_{ij}(\alpha_i^\vee \mid h)$ and $(e_i \mid [f_j, h]) = \langle \alpha_j, h \rangle (e_i \mid f_j)$.

Now let $N \ge 2$, and let the form on $\mathfrak{g}(N - 1)$ satisfy $P(N - 1)$. Take $s \in \mathfrak{g}_c$, $t \in \mathfrak{g}_d$, $u \in \mathfrak{g}_{-a}$, $v \in \mathfrak{g}_{-b}$ with $a, b, c, d \ge 1$ and $a + b = c + d = N$. Each of the four numbers
$$ \begin{aligned} V_1 &= ([[s, t], u] \mid v), & V_2 &= -([[s, t], v] \mid u), \\ V_3 &= (s \mid [t, [u, v]]), & V_4 &= -(t \mid [s, [u, v]]) \end{aligned} $$ {#eq:ivbf-four}
is defined, since each pairs two degrees of absolute value less than $N$. They are the four ways to compute "$([s, t] \mid [u, v])$" by one step of invariance. We show that they are equal. By the Jacobi identity,
$$ V_1 = ([s, [t, u]] \mid v) - ([t, [s, u]] \mid v) = (s \mid [[t, u], v]) - (t \mid [[s, u], v]), $$
by (b) for $N - 1$: the degrees are $c$, $d - a$, $-b$ and $d$, $c - a$, $-b$, and the sums $b$ and $c$, or $b$ and $d$, are at most $N - 1$. Also $V_3 = (s \mid [[t, u], v]) + (s \mid [u, [t, v]])$. With $w = [s, u]$, three uses of (b) for $N - 1$ and symmetry give
$$ (s \mid [u, [t, v]]) = (w \mid [t, v]) = -(w \mid [v, t]) = -([w, v] \mid t) = -(t \mid [[s, u], v]) . $$
So $V_1 = V_3$. The same identity for $(s, t, v, u)$ gives $V_2 = V_3$, and for $(t, s, u, v)$ it gives $V_1 = V_4$.

Now let $x \in \mathfrak{g}_N$ and $y \in \mathfrak{g}_{-N}$, and write $x = \sum_p [s_p, t_p]$ and $y = \sum_q [u_q, v_q]$ with factors as above. Define
$$ (x \mid y) = (y \mid x) = \sum_q ([x, u_q] \mid v_q) . $$
By $V_1 = V_3$ this equals $\sum_p (s_p \mid [t_p, y])$. The first sum does not depend on how $x$ is written, and the second does not depend on how $y$ is written, so $(x \mid y)$ depends only on $x$ and $y$. Put $(\mathfrak{g}_j \mid \mathfrak{g}_k) = 0$ for $j + k \ne 0$, and keep the old form on $\mathfrak{g}(N - 1)$. Then (a) holds. By @eq:ivbf-four, for $x \in \mathfrak{g}_{\pm N}$ and $u, v$ of degrees $\mp a$, $\mp b$ as above,
$$ ([x, u] \mid v) = (x \mid [u, v]), \qquad ([s, t] \mid y) = (s \mid [t, y]) = -(t \mid [s, y]) . $$ {#eq:ivbf-step}

It remains to prove (b) when $i + j + k = 0$ and one of $|i|, |j|, |k|$ is $N$. Let $x$, $y$, $z$ have weights $\alpha$, $\beta$, $\gamma$.

- $j = 0$: then $y = h \in \mathfrak{h}$, and $([x, h] \mid z) = -\langle \alpha, h \rangle (x \mid z)$, $(x \mid [h, z]) = \langle \gamma, h \rangle (x \mid z)$. Both are $0$ unless $\gamma = -\alpha$, and then they agree.
- $|i| = N$, $k = 0$: then $z = h$ and $j = -i$. If $\beta \ne -\alpha$, both sides are $0$ by (a). Let $\beta = -\alpha$, $i = N$, and $x = \sum_p [s_p, t_p]$ with $s_p \in \mathfrak{g}_{\gamma_p}$ and $t_p \in \mathfrak{g}_{\alpha - \gamma_p}$. By the Jacobi identity and (b) for $N - 1$,
$$ ([x, y] \mid h) = \sum_p \Big( \langle \gamma_p, h \rangle (s_p \mid [t_p, y]) - \langle \alpha - \gamma_p, h \rangle (t_p \mid [s_p, y]) \Big) . $$
By @eq:ivbf-step both terms carry the number $([s_p, t_p] \mid y)$, so the sum is $\langle \alpha, h \rangle (x \mid y) = (x \mid [y, h])$. The case $i = -N$ is the same.
- $|i| = N$, $j, k \ne 0$: then $j$ and $k$ have the sign of $-i$, and (b) is the first part of @eq:ivbf-step.
- $|k| = N$, $j \ne 0$: the two cases before give $([z, y] \mid x) = (z \mid [y, x])$, and symmetry turns this into (b).
- $|j| = N$, $i, k \ne 0$: let $j = N$, so $i, k < 0$, and write $y$ as a sum of brackets $[u, v]$ with $u \in \mathfrak{g}_a$, $v \in \mathfrak{g}_b$, $a + b = N$. Each use of (b) below is for $N - 1$:
$$ ([x, [u, v]] \mid z) = ([[x, u], v] \mid z) + ([u, [x, v]] \mid z) = ([x, u] \mid [v, z]) + (u \mid [[x, v], z]), $$
$$ (x \mid [[u, v], z]) = (x \mid [u, [v, z]]) - (x \mid [v, [u, z]]) = ([x, u] \mid [v, z]) - ([x, v] \mid [u, z]) . $$
Finally $-([x, v] \mid [u, z]) = ([x, v] \mid [z, u]) = ([[x, v], z] \mid u) = (u \mid [[x, v], z])$, so the two lines agree. The case $j = -N$ is the same with the signs changed.

So $P(N)$ holds. The union of these forms is a symmetric form on $\mathfrak{g}$, and it is invariant, since any three homogeneous elements lie in some $\mathfrak{g}(N)$ with room for their brackets.

*Nondegeneracy.* The radical $R$ is an ideal: for $x \in R$, $([y, x] \mid z) = -(x \mid [y, z]) = 0$. If $x \in R \cap \mathfrak{h}$, then $(x \mid \mathfrak{h}) = 0$, so $x = 0$ by @prop:ivbf-cartan. No nonzero ideal of $\mathfrak{g}(A)$ meets $\mathfrak{h}$ in $0$ (@sec:kmal-algebra), so $R = 0$. If $x \in \mathfrak{g}_\alpha$ and $(x \mid \mathfrak{g}_{-\alpha}) = 0$, then $(x \mid \mathfrak{g}) = 0$ by part 1, so $x = 0$. Hence $\mathfrak{g}_\alpha \to (\mathfrak{g}_{-\alpha})^*$ is injective, and so is the map the other way. The dimensions are finite, so both maps are isomorphisms.
:::

@fig:ivbf-induction shows one step of the induction.

::: figure fig:ivbf-induction {fig=a20-ivbf-induction width=0.9}
The step from $N - 1 = 2$ to $N = 3$ for $(2, -3; -3, 2)$. The bar over $j$ has height $\dim \mathfrak{g}_j$, for $|j| \le 4$. The degrees $\pm 1$ and $\pm 2$ are already paired (grey arcs). The new pair $\pm 3$ (dark arc) gets its values from brackets into lower degrees (arrows).
:::

::: example ex:ivbf-sl (The form on $\mathfrak{sl}_n$ and the Killing form)
Let $A$ be the Cartan matrix of type $A_{n-1}$, which is symmetric, and $\varepsilon_i = 1$. By @thm:kmal-finite and its proof, $\mathfrak{g}(A) \cong \mathfrak{sl}_n$ with $e_i = E_{i,i+1}$, $f_i = E_{i+1,i}$ and $\alpha_i^\vee = E_{ii} - E_{i+1,i+1}$. The trace form $\operatorname{tr}(xy)$ is invariant (@prop:kill-invariant), and $\operatorname{tr}(\alpha_i^\vee \alpha_j^\vee) = a_{ij}$. Since $\det A = n \ne 0$, we have $\mathfrak{h}'' = 0$, and by uniqueness the standard form is $\operatorname{tr}(xy)$. The Killing form is $2n \operatorname{tr}(xy)$ (@prop:kill-sl-n).
:::

The program `examples/A20/invform` builds bases of the $\mathfrak{g}_{-\beta}$ as in @sec:kmal-examples, and computes the form from the rule $(e_i \mid f_i) = \varepsilon_i$ and invariance. Its tests check symmetry and invariance on all triples of basis elements of height at most $3$. They also check, up to height $6$ and for six matrices, that the matrix of $-(\omega(x) \mid y)$ on each $\mathfrak{g}_{-\beta}$ is symmetric and invertible.

```go file=examples/A20/invform/invform.go region=form
// Form returns (x | y): the form of h on the parts in h, and -P on the parts in g_beta and g_{-beta}.
func (alg *Algebra) Form(x, y Elem) *big.Rat {
    s := pair(x.H, y.H, alg.g)
    cross := func(pos, neg map[string]Vec) {
        for k, u := range pos {
            if v, ok := neg[k]; ok {
                s.Sub(s, pair(u, v, alg.Gram(alg.spaces[k].deg)))
            }
        }
    }
    cross(x.Pos, y.Neg)
    cross(y.Pos, x.Neg)
    return s
}
```

::: check chk:ivbf-form

1. Use invariance to compute $([e_1, e_2] \mid [f_2, f_1])$ in $\mathfrak{g}(A)$, in terms of the $a_{ij}$ and $\varepsilon_i$.
2. Which of the four values in @eq:ivbf-four did the definition of $(x \mid y)$ use?
:::
