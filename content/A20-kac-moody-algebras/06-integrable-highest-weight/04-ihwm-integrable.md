---
title: Integrable modules
---

A module is integrable when each copy of $\mathfrak{sl}_2$ in $\mathfrak{g}(A)$ acts on it as on a sum of modules of finite dimension. Then its weights are integral, and the Weyl group permutes them.

For each index $i$, the elements $e_i, \alpha_i^\vee, f_i$ satisfy $[\alpha_i^\vee, e_i] = 2e_i$, $[\alpha_i^\vee, f_i] = -2f_i$ and $[e_i, f_i] = \alpha_i^\vee$. So they span a copy $\mathfrak{s}_i$ of $\mathfrak{sl}_2$, and each $\mathfrak{g}$-module is an $\mathfrak{s}_i$-module. Recall that an operator $X$ is [[locally-nilpotent-operator|locally nilpotent]] if for each vector $u$ some power $X^N$ kills $u$.

::: definition def:ihwm-integrable (Integrable module) {lean="none: planned for Math3/A20/Ch06Integrable.lean, which is not written yet"}
A $\mathfrak{g}(A)$-module $V$ is an **integrable module** if $V = \bigoplus_\lambda V_\lambda$ and each $e_i$ and each $f_i$ acts on $V$ locally nilpotently.
:::

The trivial module $\mathbb{C}$ is integrable. The adjoint module is integrable: $\mathfrak{g} = \bigoplus_\alpha \mathfrak{g}_\alpha$ with $\mathfrak{g}_0 = \mathfrak{h}$, and $\operatorname{ad} e_i$ and $\operatorname{ad} f_i$ are locally nilpotent by @prop:kmal-locally-nilpotent. A Verma module is never integrable: by part 1 of @prop:ihwm-verma, $f_i^k v_\Lambda \ne 0$ for all $k$ (@exr:ihwm-verma-not-integrable). The module $L(\Lambda_0)$ of @sec:ihwm-opening is integrable, as @sec:ihwm-dominant proves.

::: definition def:ihwm-dominant-integral (Integral and dominant integral weights) {lean="none: planned for Math3/A20/Ch06Integrable.lean, which is not written yet"}
Let
$$ P = \{\lambda \in \mathfrak{h}^* : \langle \lambda, \alpha_i^\vee \rangle \in \mathbb{Z} \text{ for all } i\}, \qquad P_+ = \{\lambda \in P : \langle \lambda, \alpha_i^\vee \rangle \ge 0 \text{ for all } i\} . $$
The elements of $P$ are the *integral weights*. The elements of $P_+$ are the **dominant integral weights** of $\mathfrak{g}(A)$.
:::

For a matrix of finite type, $\mathfrak{h}'' = 0$, and these are the weight lattice and the dominant weights of A9 (@def:hwm-weight-lattice, @def:hwm-dominant). In general a weight in $P$ can take any values on $\mathfrak{h}''$, so $P$ is not a lattice when $\det A = 0$. For each $i$, $r_i$ maps $P$ to itself, since $\langle r_i\lambda, \alpha_j^\vee \rangle = \langle \lambda, \alpha_j^\vee \rangle - \langle \lambda, \alpha_i^\vee \rangle a_{ji}$. So $W$ maps $P$ to itself (@def:rirt-weyl-group).

::: proposition prop:ihwm-weyl-invariance (Weights of an integrable module) {lean="none: planned for Math3/A20/Ch06Integrable.lean, which is not written yet"}
Let $V$ be an integrable $\mathfrak{g}(A)$-module.

1. For each weight vector $u$ and each $i$, the span of the $f_i^a e_i^b u$ with $a, b \ge 0$ is an $\mathfrak{s}_i$-module of finite dimension. Each weight of $V$ lies in $P$.
2. The set of weights is $W$-stable, and $V_{w\lambda} \cong V_\lambda$ as vector spaces for all $w \in W$.
3. If $\lambda$ is a weight and $m = \langle \lambda, \alpha_i^\vee \rangle \ge 0$, then $\lambda - k\alpha_i$ is a weight for $k = 0, 1, \dots, m$.
:::

::: proof
*Part 1.* Let $u \in V_\lambda$. Some $e_i^B$ kills $u$, and for each $b < B$ some $f_i^{A_b}$ kills $e_i^b u$. So the span $X$ of the $f_i^a e_i^b u$ has finite dimension. It is stable under $f_i$, and under $\alpha_i^\vee$, which acts on $f_i^a e_i^b u$ by $\langle \lambda, \alpha_i^\vee \rangle + 2b - 2a$. By @lem:sltw-commutation, for $w = e_i^b u$,
$$ e_i f_i^a w = f_i^a e_i w + a f_i^{a-1} (\alpha_i^\vee - a + 1) w , $$
and $e_i w = e_i^{b+1} u$. So $X$ is stable under $e_i$ too. On a module of finite dimension over $\mathfrak{sl}_2$, $\alpha_i^\vee$ has only integer eigenvalues, by @prop:sltw-complete-reducibility and @thm:sltw-classification. So $\langle \lambda, \alpha_i^\vee \rangle \in \mathbb{Z}$ for all $i$.

*Part 2.* For each $i$ take $E = e_i$ and $F = f_i$. They are locally nilpotent, and in $\mathfrak{g}$ we have $[e_i, f_i] = \alpha_i^\vee$, $[h, e_i] = \langle \alpha_i, h \rangle e_i$ and $[h, f_i] = -\langle \alpha_i, h \rangle f_i$. These are the relations of @lem:rirt-integrable-invariant, and $V = \bigoplus_\lambda V_\lambda$. That lemma gives part 2.

*Part 3.* Let $u \in V_\lambda$ be nonzero, and let $X$ be as in part 1. By @prop:sltw-complete-reducibility, $X = X_1 \oplus \dots \oplus X_r$ with irreducible $\mathfrak{s}_i$-modules $X_j$. Each $X_j$ is stable under $\alpha_i^\vee$, so the components $u_j \in X_j$ of $u$ are eigenvectors with the eigenvalue $m$. Choose $j$ with $u_j \ne 0$, and let $X_j$ have dimension $N + 1$. By @thm:sltw-classification, the eigenvalues on $X_j$ are $N, N - 2, \dots, -N$, each once, and $f_i$ maps the eigenspace of $p$ onto the one of $p - 2$ when $p > -N$. Here $m \le N$. For $k \le m$, the eigenvalues $m, m - 2, \dots, m - 2k + 2$ are all $\ge -m + 2 > -N$, so $f_i^k u_j \ne 0$. Hence $f_i^k u \ne 0$, and it lies in $V_{\lambda - k\alpha_i}$.
:::

Applied to the adjoint module, part 2 gives @thm:rirt-weyl-roots again: $W$ permutes the roots and keeps their multiplicities. With $e_i$ in place of $f_i$, part 3 also shows: if $m \le 0$, then $\lambda + k\alpha_i$ is a weight for $k = 0, \dots, -m$.

::: pitfall pit:ihwm-integrable-not-o (Integrable is not the same as being in $\mathcal{O}$)
The two conditions are independent. The adjoint module of an affine algebra is integrable, but it is not in $\mathcal{O}$ (@sec:ihwm-verma). The Verma module $M(\Lambda)$ is in $\mathcal{O}$, but it is not integrable. @sec:ihwm-reducibility needs both conditions.
:::

::: check chk:ihwm-integrable

1. For $\widehat{\mathfrak{sl}}_2$, which of $\Lambda_0$, $\Lambda_0 - \alpha_1$, $\tfrac12\alpha_1$ and $\Lambda_0 + \tfrac12\delta$ lie in $P$, and which in $P_+$?
2. Let $V$ be integrable with the weight $\lambda$, and $\langle \lambda, \alpha_i^\vee \rangle = 3$. Which weights of the form $\lambda - k\alpha_i$ does part 3 give? Which of them is $r_i\lambda$?
:::
