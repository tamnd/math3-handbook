---
title: Stone's theorem
---

@prop:ston-exp makes a strongly continuous unitary group out of every self-adjoint operator. The converse is the second half of the milestone of this volume, after the spectral theorem of Chapter 4: every such group comes from a self-adjoint operator, as the translations come from the momentum and the time evolution from the energy.

The proof finds the resolvent of the generator as a Laplace transform. For real $\lambda$,
$$ \int_0^\infty e^{-t} e^{it\lambda} \, dt = \frac{1}{1 - i\lambda} , $$ {#eq:ston-laplace}
and $1/(1 - i\lambda) = i/(\lambda + i)$. So if $U(t) = e^{itA}$, the operator $\int_0^\infty e^{-t} U(t) \, dt$ should be $i (A + i)^{-1}$. @fig:ston-laplace shows the weight and the spiral of the partial integrals.

::: figure fig:ston-laplace {fig=n12-ston-laplace width=0.95}
(a) The weight $e^{-t}$ and $e^{-t} \cos 3t$. (b) The partial integrals of @eq:ston-laplace for $\lambda = 3$, $0 \le T \le 8$, which spiral into $1/(1 - 3i)$.
:::

::: theorem thm:ston-stone (Stone's theorem)
Let $U$ be a strongly continuous unitary group on $\mathcal{H}$, with generator $A$. Then $A$ is densely defined and self-adjoint, and $U(t) = e^{itA}$ for every real $t$. It is the only self-adjoint operator with this property.
:::

This is **Stone's theorem** [@stone1932b].

::: proof
The generator is linear, since limits are. *Step 1: invariance.* For $x \in D(A)$ and real $s$, $(U(t) U(s) x - U(s) x)/t = U(s) (U(t) x - x)/t \to i U(s) A x$, so $U(s) x \in D(A)$ and $A U(s) x = U(s) A x$; as in part 3 of @prop:ston-exp, $s \mapsto U(s) x$ has derivative $i A U(s) x$.

*Step 2: the domain is dense.* For $\varphi \in C_c^\infty(\mathbb{R})$ and $x \in \mathcal{H}$ let $x_\varphi = \int \varphi(t) U(t) x \, dt$. The substitution $t \mapsto t - s$ gives $(U(s) x_\varphi - x_\varphi)/s = \int (\varphi(t - s) - \varphi(t)) s^{-1} U(t) x \, dt$, and as $s \to 0$ the quotient tends to $-\varphi'(t)$ uniformly, with supports in a fixed compact set. So $x_\varphi \in D(A)$ and $i A x_\varphi = -x_{\varphi'}$. Now let $\varphi_n \ge 0$ have integral $1$ and support in $[-\frac1n, \frac1n]$. Then $\lVert x_{\varphi_n} - x \rVert = \lVert \int \varphi_n(t) (U(t) x - x) \, dt \rVert \le \sup_{|t| \le 1/n} \lVert U(t) x - x \rVert \to 0$, so $D(A)$ is dense.

*Step 3: $A$ is symmetric.* The second paragraph of the proof of part 2 of @prop:ston-exp used only $U(t)^* = U(-t)$, and so it applies here: $\langle A x, z \rangle = \langle x, A z \rangle$ for $x, z \in D(A)$.

*Step 4: $\operatorname{ran}(A \pm i) = \mathcal{H}$.* For $y \in \mathcal{H}$ let $R_+ y = \int_0^\infty e^{-t} U(t) y \, dt$, which converges since $\lVert e^{-t} U(t) y \rVert = e^{-t} \lVert y \rVert$. For real $s \ne 0$ the substitution $t \mapsto t - s$ gives, with $\int_0^s = -\int_s^0$ for $s < 0$,
$$ \frac{U(s) R_+ y - R_+ y}{s} = \frac{e^s - 1}{s} R_+ y - \frac{e^s}{s} \int_0^s e^{-t} U(t) y \, dt \to R_+ y - y . $$
So $R_+ y \in D(A)$ and $i A R_+ y = R_+ y - y$, that is, $(I - iA) R_+ y = y$. Since $I - iA = -i(A + i)$, every $y$ lies in $\operatorname{ran}(A + i)$. The group $V(t) = U(-t)$ has generator $-A$, straight from @def:ston-generator, so the same argument gives $(I + iA) R_- = I$ for $R_- y = \int_0^\infty e^{-t} U(-t) y \, dt$, and $I + iA = i(A - i)$. So $\operatorname{ran}(A - i) = \mathcal{H}$. By @thm:sadj-basic-criterion, $A$ is self-adjoint.

*Step 5: $U(t) = e^{itA}$.* Let $V(t) = e^{itA}$, and let $x \in D(A)$. By step 1 and part 3 of @prop:ston-exp, $w(t) = U(t) x - V(t) x$ lies in $D(A)$ and is differentiable with $w'(t) = i A w(t)$. Then $\frac{d}{dt} \lVert w \rVert^2 = 2 \operatorname{Re} \langle w, i A w \rangle = 0$, since $\langle w, A w \rangle$ is real. As $w(0) = 0$, $w = 0$. So the bounded operators $U(t)$ and $V(t)$ agree on the dense set $D(A)$, and hence everywhere.

*Step 6: uniqueness.* If $U(t) = e^{itB}$ with $B$ self-adjoint, then $B$ is the generator of $U$ by part 2 of @prop:ston-exp, so $B = A$.
:::

Step 4 found the resolvent: $(A + i)^{-1} = -i R_+$, so with $R(z) = (z - A)^{-1}$,
$$ R(-i) = i \int_0^\infty e^{-t} U(t) \, dt , $$ {#eq:ston-resolvent-laplace}
the operator form of @eq:ston-laplace.

So $A \mapsto e^{itA}$ is a one to one correspondence between the self-adjoint operators and the strongly continuous unitary groups on $\mathcal{H}$. Weak continuity is enough (@exr:ston-weak-continuity), and on a separable space so is measurability of $t \mapsto \langle y, U(t) x \rangle$, by a theorem of von Neumann [@vonneumann1932c] that we do not prove.

::: check chk:ston-stone
1. Let $U$ be a strongly continuous unitary group with generator $A$, and let $V(t) = U(ct)$ for a real $c \ne 0$. Show from @def:ston-generator that $V$ has the generator $cA$.
2. Let $\lambda \in \mathbb{R}$. Compute $\int_0^T e^{-t} e^{it\lambda} \, dt$, and show that its distance to $1/(1 - i\lambda)$ is $e^{-T} / \sqrt{1 + \lambda^2}$.
:::
