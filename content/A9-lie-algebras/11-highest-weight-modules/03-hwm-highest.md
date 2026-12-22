---
title: Highest weight vectors
---

In $\mathfrak{sl}_2$ the element $e$ raises the weights and $f$ lowers them. The base $\Delta$ splits every semisimple algebra in the same way.

## Three parts of the algebra

Two facts about the positive roots are enough. By @def:rsys-base each root is a combination of the simple roots with integer coefficients that are all $\geq 0$ or all $\leq 0$. So every positive root is a sum of simple roots, with repetitions allowed. If $\alpha, \beta \in \Phi^+$ and $\alpha + \beta$ is a root, then its coefficients are $\geq 0$, and it is positive.

::: definition def:hwm-borel (Borel subalgebra)
Let $\Phi^+$ be the set of the positive roots for $\Delta$. Put
$$ \mathfrak{n}^+ = \bigoplus_{\alpha \in \Phi^+} L_\alpha, \qquad \mathfrak{n}^- = \bigoplus_{\alpha \in \Phi^+} L_{-\alpha}, \qquad \mathfrak{b} = H \oplus \mathfrak{n}^+ . $$
The space $\mathfrak{b}$ is the Borel subalgebra of $\mathfrak{g}$ for $H$ and $\Delta$.
:::

Every root is positive or negative, so the root space decomposition @eq:rtsp-decomposition becomes
$$ \mathfrak{g} = \mathfrak{n}^- \oplus H \oplus \mathfrak{n}^+ = \mathfrak{n}^- \oplus \mathfrak{b} . $$ {#eq:hwm-triangular}

::: lemma lem:hwm-triangular (The parts are subalgebras)
The spaces $\mathfrak{n}^+$, $\mathfrak{n}^-$ and $\mathfrak{b}$ are subalgebras of $\mathfrak{g}$, and $[\mathfrak{b}, \mathfrak{b}] \subseteq \mathfrak{n}^+$.
:::

::: proof
Let $\alpha, \beta \in \Phi^+$. Then $\alpha + \beta \neq 0$, because its coefficients are $\geq 0$ and not all $0$. By @prop:rtsp-decomposition, $[L_\alpha, L_\beta]$ is $0$ or lies in $L_{\alpha + \beta}$ with $\alpha + \beta$ a root. This root is positive, so $[\mathfrak{n}^+, \mathfrak{n}^+] \subseteq \mathfrak{n}^+$. With the signs changed, the same argument holds for $\mathfrak{n}^-$. Also $[H, H] = 0$ and $[H, L_\alpha] \subseteq L_\alpha$. So $[\mathfrak{b}, \mathfrak{b}] \subseteq \mathfrak{n}^+ \subseteq \mathfrak{b}$.
:::

In $\mathfrak{sl}_n$ the algebra $\mathfrak{n}^+$ consists of the strictly upper triangular matrices, $\mathfrak{n}^-$ of the strictly lower triangular ones, and $\mathfrak{b}$ of the upper triangular matrices of trace $0$.

## Weights in modules of any dimension

In a module of infinite dimension $H$ need not have an eigenvector. For example, take $\mathfrak{sl}_2$ and the module $U(\mathfrak{sl}_2)$. If $hu = cu$ for a number $c$, then $(h - c)u = 0$, and $u = 0$ by @cor:pbw-domain. But when the weight spaces are large enough to generate the module, they behave as in finite dimension.

::: lemma lem:hwm-weights (Weight spaces and submodules)
Let $V$ be a $\mathfrak{g}$-module of any dimension.

1. $L_\alpha V_\mu \subseteq V_{\mu + \alpha}$ for $\alpha \in \Phi$ and $\mu \in H^*$.
2. The sum of the weight spaces of $V$ is direct.
3. If $V$ is the sum of its weight spaces, then every submodule $W$ is the direct sum of the spaces $W \cap V_\mu$.
:::

::: proof
1. For $x \in L_\alpha$, $v \in V_\mu$ and $h \in H$ we have $hxv = [h, x]v + xhv = (\alpha(h) + \mu(h))xv$.

2 and 3. Let $W$ be a submodule, and let $w = v_1 + \dots + v_r \in W$, where $v_i \in V_{\mu_i}$ and $\mu_1, \dots, \mu_r$ are different. We show that each $v_i$ is in $W$. This gives statement 3. For $W = 0$ it says that $v_1 + \dots + v_r = 0$ implies $v_i = 0$ for all $i$, which is statement 2.

Each difference $\mu_i - \mu_j$ with $i \neq j$ is $0$ on a subspace of $H$ smaller than $H$. A complex vector space is not a finite union of such subspaces. So there is $h \in H$ for which the numbers $c_i = \mu_i(h)$ are different. Take the polynomial
$$ P_i(t) = \prod_{j \neq i} \frac{t - c_j}{c_i - c_j} . $$
It is $1$ at $c_i$ and $0$ at the other $c_j$. The operator $P_i(h)$ multiplies $v_j$ by $P_i(c_j)$. So $P_i(h)w = v_i$. This vector is in $W$, because $W$ is a submodule.
:::

## The vectors that the positive root spaces kill

::: definition def:hwm-maximal-vector (Highest weight vector)
Let $V$ be a $\mathfrak{g}$-module and $\lambda \in H^*$. A **highest weight vector** of weight $\lambda$ in $V$ is a nonzero vector $v \in V_\lambda$ with $xv = 0$ for all $x \in \mathfrak{n}^+$. It is also called a maximal vector.
:::

For $\mathfrak{sl}_2$ with $\Delta = \{\alpha\}$ and $\mathfrak{n}^+ = \mathbb{C}e$ these are the primitive vectors of @def:sltw-primitive. The table in @sec:hwm-opening lists one highest weight vector in each of four modules of $\mathfrak{sl}_3$.

::: definition def:hwm-highest-weight-module (Highest weight module)
A $\mathfrak{g}$-module $V$ is a **highest weight module** of highest weight $\lambda$ if it contains a highest weight vector $v$ of weight $\lambda$ with $V = U(\mathfrak{g})v$.
:::

By @exr:pbw-modules, $U(\mathfrak{g})v$ is the smallest submodule that contains $v$. So $v$ generates $V$. A highest weight module is not $0$, because $v \neq 0$.

::: pitfall pit:hwm-generates (One such vector need not generate)
A highest weight vector generates a submodule, which can be smaller than the module. In $\mathbb{C}^3 \otimes \mathbb{C}^3$ the vectors $e_1 \otimes e_1$ and $e_1 \otimes e_2 - e_2 \otimes e_1$ are both highest weight vectors, with the weights $2\varepsilon_1$ and $\varepsilon_1 + \varepsilon_2$. The first generates a submodule of symmetric tensors, and the second one of skew-symmetric tensors.
:::

## The structure of a highest weight module

Let $Q^+$ be the set of the sums $\gamma = k_1\alpha_1 + \dots + k_\ell\alpha_\ell$ with integers $k_i \geq 0$. For $\lambda, \mu \in H^*$ we write
$$ \mu \leq \lambda \quad \text{if} \quad \lambda - \mu \in Q^+ . $$ {#eq:hwm-order}
The simple roots are linearly independent. So if $\gamma$ and $-\gamma$ are both in $Q^+$, then $\gamma = 0$, and @eq:hwm-order is a partial order on $H^*$. The independence over $\mathbb{C}$ holds because $\Delta$ has $\ell = \dim H$ elements and spans $H^*$ (@thm:rtsp-euclidean, @thm:rsys-from-lie).

Number the positive roots $\beta_1, \dots, \beta_N$. Choose nonzero vectors $x_j \in L_{\beta_j}$ and $y_j \in L_{-\beta_j}$. The root spaces are lines (@thm:rtsp-dim-one), so the $y_j$ are a basis of $\mathfrak{n}^-$, and the $x_j$ are a basis of $\mathfrak{n}^+$.

::: theorem thm:hwm-structure (Highest weight modules)
Let $V$ be a highest weight module of highest weight $\lambda$, generated by the highest weight vector $v$.

1. The vectors $y_1^{a_1} \cdots y_N^{a_N}v$ with integers $a_j \geq 0$ span $V$. So $V = U(\mathfrak{n}^-)v$.
2. $V$ is the direct sum of its weight spaces. They have finite dimension, and every weight $\mu$ of $V$ satisfies $\mu \leq \lambda$.
3. $V_\lambda = \mathbb{C}v$.
4. $V$ has exactly one maximal submodule $N$, and $N$ contains every submodule of $V$ other than $V$. So $V/N$ is the only irreducible quotient of $V$.
:::

::: proof
The plan is to order the PBW basis with $\mathfrak{n}^-$ first, and to count the monomials of each weight. The submodules then split into weight spaces.

1. Let $h_1, \dots, h_\ell$ be a basis of $H$. By @eq:hwm-triangular and @thm:pbw-theorem the products
$$ y_1^{a_1} \cdots y_N^{a_N}\, h_1^{b_1} \cdots h_\ell^{b_\ell}\, x_1^{c_1} \cdots x_N^{c_N} $$ {#eq:hwm-pbw-order}
are a basis of $U(\mathfrak{g})$. Apply one of them to $v$. If some $c_j > 0$, the result is $0$. If all $c_j$ are $0$, the factors $h_i$ multiply $v$ by numbers. So $U(\mathfrak{g})v$ is spanned by the vectors $y_1^{a_1} \cdots y_N^{a_N}v$.

2. By @lem:hwm-weights the vector $y_1^{a_1} \cdots y_N^{a_N}v$ lies in $V_{\lambda - \gamma}$ with
$$ \gamma = a_1\beta_1 + \dots + a_N\beta_N \in Q^+ . $$ {#eq:hwm-gamma}
So $V$ is the sum of the spaces $V_{\lambda - \gamma}$ with $\gamma \in Q^+$. The sum of all weight spaces is direct, so $V$ has no other weights, and $V_{\lambda - \gamma}$ is spanned by the monomials with @eq:hwm-gamma. The sum of the coefficients of $\gamma$ is at least $a_1 + \dots + a_N$. So there are finitely many such monomials, and $\dim V_{\lambda - \gamma}$ is finite.

3. For $\gamma = 0$ all $a_j$ are $0$, and the one monomial is $v$ itself.

4. Let $W \neq V$ be a submodule. By @lem:hwm-weights it is the direct sum of the spaces $W \cap V_\mu$. If $W \cap V_\lambda \neq 0$, then $v \in W$ by statement 3, and $W = V$. So
$$ W \subseteq \bigoplus_{\mu \neq \lambda} V_\mu . $$
Let $N$ be the sum of all submodules $W \neq V$. It lies in the same direct sum, so $v \notin N$ and $N \neq V$. So $N$ is a submodule other than $V$ that contains all the others. It is maximal, and no other submodule is maximal. The irreducible quotients of $V$ are the quotients by maximal submodules, so $V/N$ is the only one.
:::

By statements 2 and 3 the highest weight of $V$ is the largest weight for the order @eq:hwm-order. So $V$ determines $\lambda$, and it determines $v$ up to a factor.

The proof of statement 4 did not need finite dimension. In finite dimension Weyl's theorem gives more.

::: corollary cor:hwm-irreducible (Finite dimension)
A highest weight module of finite dimension is irreducible.
:::

::: proof
Let $N$ be the maximal submodule of $V$. By @thm:ssla-weyl there is a submodule $W$ with $V = N \oplus W$. Since $N \neq V$, we have $W \neq 0$, and so $W$ is not contained in $N$. By @thm:hwm-structure, $W = V$. So $N = 0$.
:::

::: example ex:hwm-sym2 (The symmetric square)
In $S^2\mathbb{C}^3$ the vector $e_1^2$ is a highest weight vector of weight $2\varepsilon_1$. It generates the module:
$$ E_{21}e_1^2 = 2e_1e_2, \quad E_{31}e_1^2 = 2e_1e_3, \quad E_{21}^2e_1^2 = 2e_2^2, \quad E_{21}E_{31}e_1^2 = 2e_2e_3, \quad E_{31}^2e_1^2 = 2e_3^2 . $$
By @cor:hwm-irreducible, $S^2\mathbb{C}^3$ is irreducible. With $\lambda = 2\varepsilon_1$ the six weights are $\lambda - a\alpha_1 - b\alpha_2$ for $(a, b) = (0, 0), (1, 0), (1, 1), (2, 0), (2, 1), (2, 2)$.
:::

::: check chk:hwm-highest
1. Let $V$ be the adjoint module of $\mathfrak{sl}_n$ with $n \geq 2$. Find a highest weight vector, and write its weight in terms of the simple roots.
2. Let $V$ and $V'$ be highest weight modules with different highest weights. Can $V \oplus V'$ be a highest weight module?
3. Which weights $\mu$ of the adjoint module of $\mathfrak{sl}_3$ satisfy $\mu \leq \alpha_1$?
:::
