---
title: New connections from old ones
---

A connection on $E$ and one on $F$ give connections on all the bundles that linear algebra builds from $E$ and $F$. One principle finds them all: the product rule must hold for every natural pairing.

::: proposition prop:lcc-induced (Induced connections)
Let $E$ and $F$ be bundles over $M$ with connections, all written $\nabla$. There are unique connections on the following bundles with the given rules, for sections $s$ of $E$ and $u$ of $F$.

1. On $E \oplus F$: $\nabla_X(s, u) = (\nabla_X s, \nabla_X u)$.
2. On the dual $E^*$: $(\nabla_X \lambda)(s) = X(\lambda(s)) - \lambda(\nabla_X s)$.
3. On $E \otimes F$: $\nabla_X(s \otimes u) = \nabla_X s \otimes u + s \otimes \nabla_X u$.
4. On $\operatorname{Hom}(E, F)$: $(\nabla_X B)(s) = \nabla_X(Bs) - B(\nabla_X s)$.
5. On the pullback $f^*E \to N$ by a smooth map $f \colon N \to M$: $\nabla_v(s \circ f) = \nabla_{df(v)} s$ for $v \in TN$.
:::

::: proof
Rule 1 needs no proof. In rule 4 replace $s$ by $hs$ with a function $h$. The terms $(Xh) Bs$ cancel, so the right side is linear over functions in $s$. So it defines a section $\nabla_X B$ of $\operatorname{Hom}(E, F)$. The product rule for $B$ follows from the one on $F$. Rule 2 is the case $F = M \times \mathbb{R}$ with the trivial connection.

For rule 3, take frames $(s_j)$ and $(u_b)$, and define $\nabla_X$ on $s_j \otimes u_b$ by the rule and on combinations by the product rule. Then the rule holds for all products $s \otimes u$, since both sides change in the same way when $s$ or $u$ is multiplied by a function. So the definition does not depend on the frames.

For rule 5, a frame $(s_j)$ of $E$ over $U$ gives the frame $(s_j \circ f)$ of $f^*E$ over $f^{-1}(U)$. The rule forces the matrix of the connection to be $f^*\omega$. By @eq:lcc-change-of-frame the pullbacks of the matrices in two frames belong to the same connection, since pullback commutes with $d$ and with products.
:::

In frames with the matrices $\omega_E$ and $\omega_F$, a section of $\operatorname{Hom}(E, F)$ is a matrix $B$ of functions, and rule 4 reads
$$ \nabla B = dB + \omega_F B - B \, \omega_E . $$ {#eq:lcc-hom-matrix}
The matrix on $E^*$ is $-\omega_E^{\mathsf{T}}$. For a curve $c \colon I \to M$ and the field $d/dt$ on $I$, rule 5 gives a connection on $c^*E$, and it is the map $D_t$ of @thm:lcc-along-curve. So sections along a curve, and later along a surface $f \colon N \to M$, need no new theory.

A tensor field has a derivative by rules 2 and 3. For a bilinear form $h$ on $E$, that is, a section of $E^* \otimes E^*$,
$$ (\nabla_X h)(s, u) = X\big( h(s, u) \big) - h(\nabla_X s, u) - h(s, \nabla_X u) . $$ {#eq:lcc-bilinear}

## Connections that keep a metric

Let $E$ carry a metric, a smooth family of inner products $\langle \cdot, \cdot \rangle$ on the fibres. On a complex bundle we take Hermitian inner products, linear in the first slot.

::: definition def:lcc-metric (Metric connection)
A **metric connection** is a connection on $E$ with
$$ X \langle s, u \rangle = \langle \nabla_X s, u \rangle + \langle s, \nabla_X u \rangle $$ {#eq:lcc-metric}
for all vector fields $X$ and all sections $s$ and $u$.
:::

By @eq:lcc-bilinear this says $\nabla \langle \cdot, \cdot \rangle = 0$: the metric itself is parallel.

::: proposition prop:lcc-metric (Three ways to say metric)
For a connection $\nabla$ on a bundle $E$ with a metric the following are equivalent.

1. $\nabla$ is a metric connection.
2. For each curve $c$ from $p$ to $q$, the transport $P_c \colon E_p \to E_q$ keeps inner products.
3. In each orthonormal frame, $\omega^i_j = -\overline{\omega^j_i}$. For a real bundle this says that $\omega$ is skew-symmetric.
:::

For 1 implies 2, differentiate $\langle s, u \rangle$ for two parallel sections along $c$. For the converse use @prop:lcc-from-transport. For 3, put the sections of an orthonormal frame into @eq:lcc-metric. @exr:lcc-prove-metric asks for the details.

Each bundle with a metric has a metric connection. Over the domain of an orthonormal frame, the trivial connection is one. A sum $\sum_\alpha \chi_\alpha \nabla^\alpha$ as in the proof of @prop:lcc-affine keeps @eq:lcc-metric, since the equation is linear in $\nabla$ and $\sum_\alpha \chi_\alpha = 1$.

::: example ex:lcc-subbundle (Subbundles)
Let $E \subseteq M \times \mathbb{R}^N$ be a subbundle, with the inner product of $\mathbb{R}^N$ on its fibres. The connection by projection is metric: $X \langle s, u \rangle = \langle Xs, u \rangle + \langle s, Xu \rangle$, and $u$ is in the fibre, so only the projection of $Xs$ counts. The same holds in $M \times \mathbb{C}^N$. The matrix in @eq:lcc-sphere-forms is skew-symmetric for this reason.
:::

::: example ex:lcc-tautological (The tautological line bundle)
A point of $\mathbb{C}P^1$ is a line in $\mathbb{C}^2$ through $0$. The tautological bundle $L \subseteq \mathbb{C}P^1 \times \mathbb{C}^2$ has this line as its fibre, as in the real case (@def:vbd-tautological). Take the connection by projection. Over the lines $[1 : z]$ with $z \in \mathbb{C}$, the section $s = (1, z)$ is a frame. Its derivative is $ds = (0, dz)$. The projection of $(0, dz)$ to the line of $s$ is $\frac{\langle (0, dz), s \rangle}{\langle s, s \rangle} s$, so
$$ \omega = \frac{\bar{z} \, dz}{1 + |z|^2} . $$ {#eq:lcc-tautological-form}
The frame $s$ does not have constant length, so $\omega$ is not purely imaginary. The frame $s/|s|$ has the imaginary form $\omega - \tfrac{1}{2} d\log(1 + |z|^2)$, by @eq:lcc-change-of-frame.
:::

::: check chk:lcc-induced
1. Let $\nabla$ be a connection on $E$. Which section of $\operatorname{End} E$ is always parallel?
2. Compute $\nabla(dx^k)$ on $T^*M$ from the Christoffel symbols of a connection on $TM$.
3. Let $c$ be a closed curve in an oriented surface, and let $\nabla$ be a metric connection on the tangent bundle. Why is $P_c$ a rotation?
:::
