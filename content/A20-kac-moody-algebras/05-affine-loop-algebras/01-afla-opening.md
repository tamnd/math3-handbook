---
title: Two coroots that coincide
---

Loops with values in $\mathfrak{sl}_2$ carry the generators of $A_1^{(1)}$, but its two coroots become $h$ and $-h$. One central element separates them.

Take $\mathfrak{sl}_2$ with the basis $e, f, h$, so that $[h, e] = 2e$, $[h, f] = -2f$ and $[e, f] = h$. Let $\mathbb{C}[t, t^{-1}]$ be the algebra of Laurent polynomials. A loop in $\mathfrak{sl}_2$ is a finite sum $\sum_n t^n x_n$ with $x_n \in \mathfrak{sl}_2$. Here $t^n x$ is short for $t^n \otimes x$. The loops form a Lie algebra $L\mathfrak{sl}_2$ with the bracket
$$ [t^m x, t^n y] = t^{m+n} [x, y] . $$
It is the Lie algebra $\mathfrak{sl}_2$ with its scalars extended from $\mathbb{C}$ to $\mathbb{C}[t, t^{-1}]$, so the Jacobi identity holds. A loop $t^n x$ has the degree $n$.

Now put
$$ e_1 = e, \qquad f_1 = f, \qquad e_0 = tf, \qquad f_0 = t^{-1}e . $$
@fig:afla-opening shows these four elements among the basis vectors. Then $[e_1, f_1] = h$ and $[e_0, f_0] = t^0 [f, e] = -h$. Also $[e_0, f_1] = t[f, f] = 0$ and $[e_1, f_0] = t^{-1}[e, e] = 0$. So the candidates for the coroots are $\alpha_1^\vee = h$ and $\alpha_0^\vee = -h$. They act on the generators as follows:
$$ [\alpha_0^\vee, e_0] = [-h, tf] = 2e_0, \qquad [\alpha_0^\vee, e_1] = -2e_1, \qquad [\alpha_1^\vee, e_0] = -2e_0, \qquad [\alpha_1^\vee, e_1] = 2e_1 . $$
The numbers $2, -2, -2, 2$ are the entries of $A = \left(\begin{smallmatrix} 2 & -2 \\ -2 & 2 \end{smallmatrix}\right)$, the matrix of $A_1^{(1)}$. So all relations of @eq:kmal-relations hold, but with $\alpha_0^\vee + \alpha_1^\vee = 0$.

This is not allowed. A realization of $A$ needs independent coroots (@def:kmal-realization), and $A$ has rank $1$, so $\mathfrak{h}$ needs the dimension $2 \cdot 2 - 1 = 3$. In $\mathfrak{g}(A)$ the element $K = \alpha_0^\vee + \alpha_1^\vee$ is not $0$; it spans the centre (@prop:kmal-centre, @def:ivbf-normalized). The algebra $L\mathfrak{sl}_2$ has lost it.

The repair adds a new basis vector $K$ that commutes with everything, and changes the bracket of loops to
$$ [t^m x, t^n y] = t^{m+n} [x, y] + m \delta_{m, -n} \operatorname{tr}(xy) K . $$ {#eq:afla-sl2-bracket}
Section 5.3 proves that this is a Lie bracket. Now
$$ [e_0, f_0] = [tf, t^{-1}e] = -h + \operatorname{tr}(fe) K = -h + K . $$
So $\alpha_0^\vee = K - h$ and $\alpha_1^\vee = h$ are independent, and their sum is $K$. The third basis vector of $\mathfrak{h}$ is the derivation $d$ with $[d, t^n x] = n t^n x$, which counts the degree.

In the basis $e_n = t^n e$, $f_n = t^n f$, $h_n = t^n h$ the bracket @eq:afla-sl2-bracket reads
$$ \begin{aligned} [e_m, f_n] &= h_{m+n} + m \delta_{m, -n} K, & [h_m, e_n] &= 2e_{m+n}, \\ [h_m, f_n] &= -2f_{m+n}, & [h_m, h_n] &= 2m \delta_{m, -n} K , \end{aligned} $$
since $\operatorname{tr}(ef) = 1$ and $\operatorname{tr}(h^2) = 2$, and $[e_m, e_n] = [f_m, f_n] = 0$. For example $[e_1, f_{-1}] = h_0 + K$, while $[f_1, e_{-1}] = -h_0 + K$ is the bracket $[e_0, f_0]$ above.

The same repair works for every simple Lie algebra $\dot{\mathfrak{g}}$ of finite dimension, and it is the only one: up to scale and equivalence, the loops have exactly one central term (@thm:afla-cohomology).

::: check chk:afla-opening

1. In $L\mathfrak{sl}_2$, compute $[e_0, e_1]$, $[e_0, [e_0, e_1]]$ and $[e_0, [e_0, [e_0, e_1]]]$. Which relation of @thm:kmal-serre does the last one show?
2. With @eq:afla-sl2-bracket, compute $[h_2, h_{-2}]$ and $[e_{-1}, f_1]$.
:::
