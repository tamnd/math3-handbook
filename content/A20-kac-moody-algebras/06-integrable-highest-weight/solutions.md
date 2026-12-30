---
title: Solutions
---

## Check yourself

::: answer chk:ihwm-opening

1. The word has two letters $f_0$ and one letter $f_1$, so its weight is $\Lambda_0 - (2, 1) = \Lambda_0 - 2\alpha_0 - \alpha_1 = \Lambda_0 + \alpha_1 - 2\delta$. Put $y = f_1 f_0 v$, of weight $\Lambda_0 - \delta$, with $\langle \Lambda_0 - \delta, \alpha_0^\vee \rangle = 1$. Here $e_0 y = f_1 e_0 f_0 v = f_1 v = 0$. So $e_0 f_0 y = f_0 e_0 y + \alpha_0^\vee y = y = f_1 f_0 v$.
2. For $u = v$ the weight is $\Lambda_0$, so the argument that $U(\mathfrak{g})u$ is proper fails: $U(\mathfrak{g})v$ is all of $V$.
:::

::: answer chk:ihwm-verma

1. By @lem:sltw-commutation, $e_1 f_1^{m+1} v_\Lambda = (m + 1) f_1^m (\alpha_1^\vee - m) v_\Lambda = (m + 1)(m - m) f_1^m v_\Lambda = 0$. Since $\mathfrak{n}_+ = \mathbb{C}e_1$, the vector is killed by $\mathfrak{n}_+$, and it is not $0$ by part 1 of @prop:ihwm-verma.
2. $\mathbb{C} \oplus M(\Lambda)$ is in $\mathcal{O}$, with the two cones $D(0)$ and $D(\Lambda)$. $\bigoplus_{k \ge 0} M(\Lambda - k\alpha_1)$ is in $\mathcal{O}$: all weights lie in $D(\Lambda)$, and $\Lambda - n\alpha_1$ has multiplicity $n + 1$. $\bigoplus_{k \ge 0} M(\Lambda + k\alpha_1)$ is not: the weight $\Lambda$ has infinite multiplicity, and the weights $\Lambda + k\alpha_1$ lie in no finite union of cones.
:::

::: answer chk:ihwm-characters

1. The product is $\sum_{a, b \ge 0} e^{-a\alpha_0 - b\alpha_1}$, with all coefficients $1$. Up to height $2$ it is $1 + e^{-\alpha_0} + e^{-\alpha_1} + e^{-2\alpha_0} + e^{-\alpha_0 - \alpha_1} + e^{-2\alpha_1}$. The table has $K(1, 1) = 2$, since $\delta = \alpha_0 + \alpha_1$ is also a root.
2. The product is a well defined formal sum: a set $S$ of exponents $n$ with $\sum_{n \in S} (-\alpha_1 + n\delta) = \mu$ has $|S|$ elements fixed by $\mu$, and there are finitely many. The term $e^{\mu_n}$ with $\mu_n = n\alpha_0 + (n - 1)\alpha_1$ has coefficient $1$. If infinitely many $\mu_n$ were in one cone $D(\lambda_j)$, then $\operatorname{ht}(\lambda_j - \mu_1) \ge \operatorname{ht}(\mu_n - \mu_1) = 2n - 2$ for these $n$, which is impossible. A finite union of cones that contains all $\mu_n$ would contain infinitely many of them in one cone. So the support lies in no finite union of cones.
:::

::: answer chk:ihwm-integrable

1. The values on $(\alpha_0^\vee, \alpha_1^\vee)$ are $(1, 0)$ for $\Lambda_0$, $(3, -2)$ for $\Lambda_0 - \alpha_1$, $(-1, 1)$ for $\tfrac12\alpha_1$ and $(1, 0)$ for $\Lambda_0 + \tfrac12\delta$. All four lie in $P$. Only $\Lambda_0$ and $\Lambda_0 + \tfrac12\delta$ lie in $P_+$.
2. Part 3 gives $\lambda$, $\lambda - \alpha_i$, $\lambda - 2\alpha_i$ and $\lambda - 3\alpha_i$. The last one is $r_i\lambda = \lambda - 3\alpha_i$.
:::

::: answer chk:ihwm-dominant

1. Here $\langle \Lambda, \alpha_0^\vee \rangle = 2$ and $\langle \Lambda, \alpha_1^\vee \rangle = 1$. By @thm:ihwm-integrable, $f_0^k v = 0$ exactly for $k \ge 3$, and $f_1^k v = 0$ exactly for $k \ge 2$.
2. In the coordinates $(m, n)$, $\Lambda_0 - 2\delta = (0, 2)$. Then $r_1(0, 2) = (0, 2)$ and $r_0(0, 2) = (1, 3)$, that is, $\Lambda_0 + \alpha_1 - 3\delta$. It is a weight, since $r_0 r_1 \in W$ and $\Lambda_0 - 2\delta$ is a weight.
:::

::: answer chk:ihwm-weights

1. For $m = 2$ the condition is $n \ge 4$. So $\Lambda_0 + 2\alpha_1 - 3\delta$ is not a weight, and $\Lambda_0 + 2\alpha_1 - 5\delta$ is a weight.
2. The dominant weights of level $3$ in $3\Lambda_0 + Q$ are, modulo $\delta$, $3\Lambda_0$ and $\Lambda_0 + 2\Lambda_1 = 3\Lambda_0 + \alpha_1$; the weights $2\Lambda_0 + \Lambda_1$ and $3\Lambda_1$ are not in $3\Lambda_0 + Q$. On the first string the top is $3\Lambda_0$. On the second, $3\Lambda_0 + \alpha_1 \not\le 3\Lambda_0$, and $3\Lambda_0 + \alpha_1 - \delta = 3\Lambda_0 - \alpha_0 \le 3\Lambda_0$. So the dominant maximal weights are $3\Lambda_0$ and $\Lambda_0 + 2\Lambda_1 - \delta$.
:::

::: answer chk:ihwm-reducibility

1. In Step 2, $\Phi$ maps the highest weight vectors of the copies $(\mu, s)$ to the basis $u_{\mu, 1}, \dots, u_{\mu, r_\mu}$ of $S_\mu$. So $S_\mu \subseteq V'$.
2. Take $u = v \otimes v'$. Then $e_i u = e_i v \otimes v' + v \otimes e_i v' = 0$, and $u$ has the weight $\Lambda + \Lambda'$.
:::

::: answer chk:ihwm-unitary

1. With $c_\alpha = 2m + 4n - 2m^2$: for $\alpha_1 + \delta$, $c_\alpha = 2 + 4 - 2 = 4$. For $2\delta$, $c_\alpha = 8$.
2. $H(f_1 f_0 v, f_1 f_0 v) = H(f_0 v, e_1 f_1 f_0 v) = 2H(f_0 v, f_0 v) = 2H(v, e_0 f_0 v) = 2H(v, v) = 2$.
:::

::: answer chk:ihwm-examples

1. Here $\langle 2\Lambda_0, \alpha_0^\vee \rangle = 2$ and $f_1 v = 0$. The degree $(1, 0)$ is spanned by $f_0 v$, and $e_0 f_0 v = 2v$, so its dimension is $1$. The degree $(2, 0)$ is spanned by $f_0^2 v$, with $e_0 f_0^2 v = 2 f_0 (2 - 1) v = 2 f_0 v \ne 0$, so its dimension is $1$. In the degree $(1, 1)$, $f_0 f_1 v = 0$ and $e_1 f_1 f_0 v = \langle 2\Lambda_0 - \alpha_0, \alpha_1^\vee \rangle f_0 v = 2 f_0 v$. So its dimension is $1$.
2. $\Lambda_0 + \Lambda_1 - \alpha_1 - \delta = \Lambda - \alpha_0 - 2\alpha_1$ is the degree $(1, 2)$. It is $r_1(\Lambda - \delta)$, since $\langle \Lambda - \delta, \alpha_1^\vee \rangle = 1$, and $\Lambda - \delta$ is a weight by @prop:ihwm-weights. So it is a weight, of multiplicity $2$.
:::

## Exercises

::: solution exr:ihwm-first-weights
By @eq:ihwm-weights-l0 the weights with $n \le 1$ are $\Lambda_0$ for $n = 0$, and $\Lambda_0 + \alpha_1 - \delta$, $\Lambda_0 - \delta$, $\Lambda_0 - \alpha_1 - \delta$ for $n = 1$. They are the degrees $(0, 0)$, $(1, 0)$, $(1, 1)$ and $(1, 2)$, and @sec:ihwm-opening shows that each has multiplicity $1$. Also $\Lambda_0 + \alpha_1 - \delta = r_0 \Lambda_0$ and $\Lambda_0 - \alpha_1 - \delta = r_1 r_0 \Lambda_0$, so @cor:ihwm-dominant-orbit gives the multiplicity $1$ for these two again.

A weight $\lambda$ is maximal if $\lambda + \delta$ is not a weight. This holds for $\Lambda_0$ and for $\Lambda_0 \pm \alpha_1 - \delta$, since $\Lambda_0 \pm \alpha_1$ have $n = 0 < 1 = m^2$. It fails for $\Lambda_0 - \delta$.
:::

::: solution exr:ihwm-trivial
Let $v$ be the highest weight vector of $L(0)$. For all $i$ and $j$, $e_j f_i v = f_i e_j v + \delta_{ij} \alpha_i^\vee v = \delta_{ij} \langle 0, \alpha_i^\vee \rangle v = 0$. So $f_i v$ is killed by all $e_j$, and part 2 of @prop:ihwm-schur gives $f_i v \in \mathbb{C}v$. Its weight is $-\alpha_i \ne 0$, so $f_i v = 0$. By @lem:ivbf-generated, the words $f_{i_1} \cdots f_{i_k} v$ span $L(0)$, so $L(0) = \mathbb{C}v$. On it $\mathfrak{h}$ acts by $0$ and all $e_i$, $f_i$ act by $0$. Since these elements generate $\mathfrak{g}$, $L(0)$ is the trivial module.
:::

::: solution exr:ihwm-integrable-quotient
Let $V = \bigoplus_\lambda V_\lambda$. Since $\mathfrak{h}N \subseteq N$, part 2 of @lem:kmal-weight-parts gives $N = \bigoplus_\lambda (N \cap V_\lambda)$. Then $V/N = \bigoplus_\lambda V_\lambda / (N \cap V_\lambda)$ is also a sum of weight spaces. If $X$ is $e_i$ or $f_i$ and $X^k u = 0$, then $X^k(u + N) = 0$ in $V/N$. On $N$ the operator $X$ is the restriction, so it is locally nilpotent there too.
:::

::: solution exr:ihwm-tensor-character
The element $h \in \mathfrak{h}$ acts on $u \otimes w$ with $u \in V_\lambda$ and $w \in W_\mu$ by $\langle \lambda + \mu, h \rangle$. Since $V \otimes W = \bigoplus_{\lambda, \mu} V_\lambda \otimes W_\mu$, the weight space of $\nu$ is $\bigoplus_{\lambda + \mu = \nu} V_\lambda \otimes W_\mu$. Its dimension is $\sum_{\lambda + \mu = \nu} \dim V_\lambda \dim W_\mu$. This is the coefficient of $e^\nu$ in $\operatorname{ch} V \operatorname{ch} W$, by the rule of products in $\mathcal{E}$ (@sec:ihwm-characters).
:::

::: solution exr:ihwm-verma-not-integrable
The element $f_i^k$ is a nonzero monomial of $U(\mathfrak{n}_-)$ by @thm:pbw-theorem. So $f_i^k v_\Lambda \ne 0$ for all $k$ by part 1 of @prop:ihwm-verma, and $f_i$ is not locally nilpotent on $M(\Lambda)$.

Let $V$ be integrable. The step from 3 to 2 in the proof of @thm:ihwm-integrable used only $e_i v = 0$, the action of $\mathfrak{h}$ on $v$ and $f_i^N v = 0$. So it applies to $V$. It gives $m_i = \langle \Lambda, \alpha_i^\vee \rangle \in \mathbb{Z}_{\ge 0}$, and the least $k$ with $f_i^k v = 0$ is $m_i + 1$.

Conversely, assume that $\Lambda \in P_+$ and $f_i^{m_i + 1} v = 0$ for all $i$. By part 2 of @prop:ihwm-verma, $V$ is in $\mathcal{O}$ with weights in $D(\Lambda)$. So each $e_i$ is locally nilpotent. The argument for $f_i$ in the step from 2 to 1 of @thm:ihwm-integrable used only that $v \in L^{(i)}$ and that $v$ generates the module. So it gives $L^{(i)} = V$. For example $M(\Lambda_0)/U(\mathfrak{g})f_1 v_{\Lambda_0}$ is not integrable (@pit:ihwm-dominant-not-enough), since $f_0^2 v \ne 0$ there.
:::

::: solution exr:ihwm-adjoint
The weights of the adjoint module are $0$, with the weight space $\mathfrak{h}$, and the roots, with the weight spaces $\mathfrak{g}_\alpha$. All these spaces have finite dimension.

If $A$ is of finite type, then $\Delta$ is finite by @cor:rirt-finite-dimensional. Each weight $\lambda$ lies in its own cone $D(\lambda)$, so finitely many cones cover the weights, and $\mathfrak{g}$ is in $\mathcal{O}$.

Conversely, let the weights lie in $D(\lambda_1) \cup \dots \cup D(\lambda_s)$. If $\alpha \in \Delta_+$ lies in $D(\lambda_j)$, then $\lambda_j - \alpha \in Q_+$. So $\lambda_j \in Q$ and $\operatorname{ht}\alpha \le \operatorname{ht}\lambda_j$. Hence the heights of the positive roots are bounded, and only finitely many elements of $Q_+$ have a bounded height. So $\Delta_+$ and $\Delta = \Delta_+ \cup (-\Delta_+)$ are finite, and $\mathfrak{g} = \mathfrak{h} \oplus \bigoplus_\alpha \mathfrak{g}_\alpha$ has finite dimension. By @cor:rirt-finite-dimensional, $A$ is of finite type.
:::

::: solution exr:ihwm-primitive
The element $f_i^{m+1}$ is a nonzero monomial of $U(\mathfrak{n}_-)$, so $u \ne 0$ by part 1 of @prop:ihwm-verma. For $j \ne i$, $[e_j, f_i] = 0$, so $e_j u = f_i^{m+1} e_j v_\Lambda = 0$. For $j = i$, @lem:sltw-commutation gives $e_i u = (m + 1) f_i^m (\alpha_i^\vee - m) v_\Lambda = 0$.

The set of $x \in \mathfrak{g}$ with $xu = 0$ is a Lie subalgebra, since $[x, y]u = xyu - yxu$. It contains all $e_j$, which generate $\mathfrak{n}_+$, so $\mathfrak{n}_+ u = 0$. By @thm:pbw-theorem, $U(\mathfrak{g}) = U(\mathfrak{n}_-)U(\mathfrak{h})U(\mathfrak{n}_+)$, so $U(\mathfrak{g})u = U(\mathfrak{n}_-)u$. Its weights are $\le \Lambda - (m + 1)\alpha_i$, so it does not contain $v_\Lambda$. It is a nonzero proper submodule. For $\Lambda \in P_+$ every $\langle \Lambda, \alpha_i^\vee \rangle$ is in $\mathbb{Z}_{\ge 0}$, so $M(\Lambda)$ is reducible.
:::

::: solution exr:ihwm-finite-dimensional
Let $L(\Lambda)$ have finite dimension. Then it has finitely many weights. Each $e_i^k$ maps $L(\Lambda)_\lambda$ to $L(\Lambda)_{\lambda + k\alpha_i}$, and each $f_i^k$ maps it to $L(\Lambda)_{\lambda - k\alpha_i}$, so they are $0$ for large $k$. Hence $L(\Lambda)$ is integrable, and $\Lambda \in P_+$ by @thm:ihwm-integrable.

Each root has level $0$ (@sec:ihwm-weights), so $[K, e_j] = \langle \alpha_j, K \rangle e_j = 0$ and $[K, f_j] = 0$. Also $[K, \mathfrak{h}] = 0$. So $K$ is central. It acts on $v$ by the level $k = \langle \Lambda, K \rangle$, hence by $k$ on all of $L(\Lambda) = U(\mathfrak{g})v$.

The operator $\alpha_i^\vee = e_i f_i - f_i e_i$ on $L(\Lambda)$ has trace $0$, since the trace of a commutator is $0$. So $K = \sum_i a_i^\vee \alpha_i^\vee$ has trace $0$, and $k \dim L(\Lambda) = 0$. Hence $k = 0$, and $\dim L(\Lambda) = 1$ by the part on level $0$ in @sec:ihwm-weights.
:::

::: solution exr:ihwm-strings-infinite
By part 2 of @prop:ihwm-weights with $\lambda = \Lambda$, and by induction on $n$, each $\Lambda - n\delta$ is a weight. These weights are distinct, so $L(\Lambda)$ has infinite dimension.

Let $\mu$ be a dominant maximal weight, and $\beta = \Lambda - \mu = \sum_j b_j \alpha_j \in Q_+$. The values $\langle \mu, \alpha_j^\vee \rangle$ are integers $\ge 0$ with $\sum_j a_j^\vee \langle \mu, \alpha_j^\vee \rangle = k$. So they lie in a finite set. Since $\langle \delta, \alpha_j^\vee \rangle = 0$, also $\mu + \delta \in P_+$. As $\mu + \delta$ is not a weight, part 1 of @prop:ihwm-weights gives $\mu + \delta \not\le \Lambda$. So $\beta - \delta \notin Q_+$, that is, $b_j < a_j$ for some $j$.

Fix the values of $\mu$. Then the values $\langle \beta, \alpha_j^\vee \rangle = \sum_i a_{ji} b_i$ are fixed, so the vector $b$ is fixed up to the kernel of $A$. This kernel is the line of the marks $(a_j)$, since $A$ has corank $1$ (@def:gcmx-types, @def:gcmx-marks). Choose one solution $b^0$. Then $b = b^0 + t\,a$ with a rational $t$. The vector $t\,a = b - b^0$ has integer entries, and the marks have greatest common divisor $1$, so $t$ is an integer.

Put $s = \max_j(-b^0_j / a_j)$. The condition $b_j \ge 0$ for all $j$ gives $t \ge s$. The condition $b_j < a_j$ for some $j$ gives $t < 1 + s$. So $t$ is the one integer in $[s, s + 1)$. Hence each choice of the values gives at most one dominant maximal weight, and there are finitely many.
:::

::: solution exr:ihwm-form-unique
Let $p : M(\Lambda) \to L(\Lambda)$ be the quotient map, and let $H_L$ be the form of @prop:ihwm-contravariant. Put $H(u, w) = H_L(pu, pw)$. Since $p$ is a module map, $H$ is a contravariant hermitian form, and $H(v_\Lambda, v_\Lambda) = 1$.

Let $H'$ be any contravariant hermitian form on $M(\Lambda)$. Applying the rule $H'(xu, w) = -H'(u, \omega_0(x)w)$ $k$ times, with $-\omega_0(f_i) = e_i$, gives
$$ H'(f_{i_1} \cdots f_{i_k} v_\Lambda, w) = H'(v_\Lambda, e_{i_k} \cdots e_{i_1} w) . $$
Now let $z \in M(\Lambda)_\mu$ with $\mu \ne \Lambda$, and $h \in \mathfrak{h}_{\mathbb{R}}$. Both $\Lambda$ and $\mu$ lie in $\mathfrak{h}^*_{\mathbb{R}}$, so
$$ \langle \Lambda, h \rangle H'(v_\Lambda, z) = H'(hv_\Lambda, z) = H'(v_\Lambda, hz) = \langle \mu, h \rangle H'(v_\Lambda, z) . $$
Two elements of $\mathfrak{h}^*_{\mathbb{R}}$ that agree on $\mathfrak{h}_{\mathbb{R}}$ are equal, so some $h$ gives $\langle \Lambda, h \rangle \ne \langle \mu, h \rangle$, and $H'(v_\Lambda, z) = 0$.

Write $e_{i_k} \cdots e_{i_1} w = c\,v_\Lambda + z$ with $z$ in the other weight spaces. Then $H'(f_{i_1} \cdots f_{i_k} v_\Lambda, w) = c\,H'(v_\Lambda, v_\Lambda)$, and $c$ does not depend on $H'$. The words $f_{i_1} \cdots f_{i_k} v_\Lambda$ span $M(\Lambda)$. So $H' = H'(v_\Lambda, v_\Lambda) H$, and $H'(v_\Lambda, v_\Lambda)$ is real since $H'$ is hermitian.

The radical of $H$ is the set of $w$ with $H_L(pu, pw) = 0$ for all $u$. Since $p$ is onto and $H_L$ is nondegenerate, this means $pw = 0$. So the radical is $\ker p = M'(\Lambda)$.
:::

::: solution exr:ihwm-tensor-top
Let $V = L(\Lambda) \otimes L(\Lambda')$, with the highest weight vectors $v$ and $v'$. By @prop:ihwm-tensor and @thm:ihwm-complete-reducibility, $V$ contains $L(\mu)$ exactly $\dim S_\mu$ times. The weight space of $\Lambda + \Lambda'$ is $\mathbb{C}\,v \otimes v'$, since $\mu + \mu' = \Lambda + \Lambda'$ with $\mu \le \Lambda$ and $\mu' \le \Lambda'$ forces $\mu = \Lambda$ and $\mu' = \Lambda'$. This vector is killed by all $e_i$, so $\dim S_{\Lambda + \Lambda'} = 1$.

Let $m_i = \langle \Lambda, \alpha_i^\vee \rangle$ and $m'_i = \langle \Lambda', \alpha_i^\vee \rangle$. By @thm:ihwm-integrable, $f_i v \ne 0$ exactly when $m_i > 0$, and $L(\Lambda)_{\Lambda - \alpha_i}$ is spanned by $f_i v$. So the weight space of $\Lambda + \Lambda' - \alpha_i$ is spanned by $f_i v \otimes v'$ and $v \otimes f_i v'$. The $e_j$ with $j \ne i$ kill both, and
$$ e_i (a\, f_i v \otimes v' + b\, v \otimes f_i v') = (a m_i + b m'_i)\, v \otimes v' . $$
If $m_i, m'_i > 0$, the weight space has dimension $2$ and $e_i$ maps it onto $\mathbb{C}\,v \otimes v'$, so $\dim S = 1$. If exactly one of them is $0$, the weight space is a line on which $e_i$ is injective, so $\dim S = 0$. If both are $0$, the weight space is $0$. For $\Lambda = \Lambda' = \Lambda_0$ and $i = 0$ this is the copy of $L(2\Lambda_1 - \delta)$ in @ex:ihwm-tensor-square.
:::

::: solution exr:ihwm-gram-determinants
`TestGramDeterminants` in `examples/A20/hwmodule` builds these bases. It checks that the determinants are positive in all degrees with $a \le 5$ and $b \le 8$. The table gives the determinants for $|a - b| \le 1$; the dimensions are the multiplicities of @sec:ihwm-examples.

| $a$ | $(a, a - 1)$ | $(a, a)$ | $(a, a + 1)$ |
|---|---|---|---|
| 0 | | $1$ | |
| 1 | $1$ | $2$ | $2^2$ |
| 2 | $2$ | $2^5$ | $2^3$ |
| 3 | $2^7$ | $2^{12}$ | $2^{11}$ |
| 4 | $2^{14}$ | $2^{30}$ | $9 \cdot 2^{20}$ |
| 5 | $2^{34}$ | $9 \cdot 2^{52}$ | $9 \cdot 2^{44}$ |

In the degree $(2, 2)$ the basis is $u_1, u_2$ of @ex:ihwm-gram, with the determinant $32$. If $P$ is an invertible matrix and the new basis is $u'_s = \sum_r P_{rs} u_r$, then the new Gram matrix is $\bar P^T G P$. Its determinant is $|\det P|^2 \det G$. The factor $|\det P|^2$ depends on the basis, but it is positive, so the sign does not change. For example, replacing $u_1$ by $2u_1$ multiplies the determinant by $4$.
:::

::: solution exr:ihwm-no-composition
Put $\mu_0 = 0$, let $i_k = 1$ for even $k$ and $i_k = 0$ for odd $k$, and put $\mu_{k+1} = \mu_k - (2k + 1)\alpha_{i_k}$. We show by induction that $\langle \mu_k, \alpha_{i_k}^\vee \rangle = 2k$. The values of $\alpha_1$ on $(\alpha_0^\vee, \alpha_1^\vee)$ are $(-2, 2)$, and those of $\alpha_0$ are $(2, -2)$. So $\mu_k$ has the values $(2k, -2k)$ for odd $k$ and $(-2k, 2k)$ for even $k$. For example $\mu_1 = -\alpha_1$ has $(2, -2)$, and $\mu_2 = \mu_1 - 3\alpha_0$ has $(-4, 4)$. If $k$ is odd, then $\mu_{k+1} = \mu_k - (2k + 1)\alpha_0$ has the values $(2k - 4k - 2, -2k + 4k + 2) = (-2(k+1), 2(k+1))$. The case of even $k$ is the same with the indices exchanged.

By @exr:ihwm-primitive with $m = 2k$, the vector $u_k = f_{i_k}^{2k+1} v_{\mu_k}$ of $M(\mu_k)$ is not $0$, is killed by $\mathfrak{n}_+$, and has the weight $\mu_{k+1}$. By part 2 of @prop:ihwm-verma there is a module map $\varphi_k : M(\mu_{k+1}) \to M(\mu_k)$ with $v_{\mu_{k+1}} \mapsto u_k$. It maps $y v_{\mu_{k+1}}$ to $y f_{i_k}^{2k+1} v_{\mu_k}$ for $y \in U(\mathfrak{n}_-)$.

The algebra $U(\mathfrak{n}_-)$ has no zero divisors. Indeed, by @thm:pbw-theorem its graded algebra for the filtration by degree is the polynomial ring on a basis of $\mathfrak{n}_-$, and the top parts of $y \ne 0$ and $y' \ne 0$ have a nonzero product. So $y f_{i_k}^{2k+1} \ne 0$ for $y \ne 0$, and $\varphi_k$ is injective by part 1 of @prop:ihwm-verma.

Let $N_k$ be the image of $\varphi_0 \circ \dots \circ \varphi_{k-1}$ in $M(0)$, with $N_0 = M(0)$. Then $N_k \cong M(\mu_k)$ and $N_{k+1} \subseteq N_k$. The weights of $N_{k+1}$ are $\le \mu_{k+1} < \mu_k$, and $N_k$ has the weight $\mu_k$. So $N_0 \supsetneq N_1 \supsetneq N_2 \supsetneq \cdots$. If $M(0)$ had a composition series, it would have finite length, so it would be Artinian by @thm:flen-finite-length. The chain above shows that it is not, so $M(0)$ has no composition series. In each weight space the chain reaches $0$ after finitely many steps, since $\operatorname{ht}(-\mu_k) = k^2$. So the chain does not contradict @lem:ihwm-local-series.
:::

::: solution exr:ihwm-not-unitary
Here $\langle \Lambda, \alpha_0^\vee \rangle = -1$ and $\langle \Lambda, \alpha_1^\vee \rangle = 0$. Since $e_0 f_0 v = -v \ne 0$, the vector $f_0 v$ is not $0$, and
$$ H(f_0 v, f_0 v) = H(v, e_0 f_0 v) = -1 . $$
As in @sec:ihwm-opening, $f_1 v = 0$. Put $y = f_0 v$, $z = f_0^2 v$ and $x = f_1 f_0 v$. The weight of $y$ has the values $(-3, 2)$ on $(\alpha_0^\vee, \alpha_1^\vee)$, and @lem:sltw-commutation gives $e_0 z = 2 f_0(-1 - 1)v = -4y$. So $H(z, z) = -4H(y, y) = 4 > 0$, and $H(x, x) = H(y, e_1 x) = 2H(y, y) = -2$.

The degree $(2, 1)$ is spanned by $p_1 = f_1 z$ and $p_2 = f_0 x$, since $f_0^2 f_1 v = 0$. The weight of $z$ has the value $4$ on $\alpha_1^\vee$, and the weight of $x$ has the value $-1$ on $\alpha_0^\vee$. Also $e_0 x = f_1 e_0 f_0 v = -f_1 v = 0$. So
$$ e_1 p_1 = 4z, \quad e_0 p_1 = f_1 e_0 z = -4x, \quad e_0 p_2 = -x, \quad e_1 p_2 = f_0 e_1 x = 2z . $$
Hence $H(p_1, p_1) = 4H(z, z) = 16$, $H(p_2, p_2) = -H(x, x) = 2$ and $H(p_1, p_2) = H(z, e_1 p_2) = 8$. The Gram matrix $\begin{pmatrix} 16 & 8 \\ 8 & 2 \end{pmatrix}$ has the determinant $-32 < 0$. So it has one positive and one negative eigenvalue, and the form is indefinite there. `TestNotDominant` checks that $H(f_0 v, f_0 v) = -1$ and that some Gram matrix of $L(-\Lambda_0)$ is indefinite.

@eq:ihwm-unitary still holds, since its proof uses only $A$ symmetrizable and $\Lambda$ real. The step that fails is the sign of the factor: its proof used @cor:ihwm-dominant-orbit, which needs $\Lambda \in P_+$. With the normalized form, $(\alpha_0 \mid \alpha_0) = 2$ and $\langle \Lambda + \rho, \alpha_0^\vee \rangle = 0$, so for $u = f_0 v$ the factor is $2(\Lambda + \rho \mid \alpha_0) - (\alpha_0 \mid \alpha_0) = -2$. The identity reads $-2 \cdot (-1) = 2H(e_0 f_0 v, e_0 f_0 v) = 2$.
:::

::: solution exr:ihwm-category-closed
*Sums.* $(V \oplus W)_\lambda = V_\lambda \oplus W_\lambda$, and the cones of $V$ and of $W$ together cover the weights.

*Submodules and quotients.* For a submodule $N$ of $V$, $\mathfrak{h}N \subseteq N$, so $N = \bigoplus_\lambda (N \cap V_\lambda)$ by part 2 of @lem:kmal-weight-parts. Then $N_\lambda \subseteq V_\lambda$ and $(V/N)_\lambda = V_\lambda / N_\lambda$ have finite dimension, and their weights are weights of $V$.

*Tensor products.* Let the weights of $V$ lie in the cones $D(\lambda_j)$ and those of $W$ in the cones $D(\lambda'_l)$. As in @exr:ihwm-tensor-character, $(V \otimes W)_\nu = \bigoplus_{\mu + \mu' = \nu} V_\mu \otimes W_{\mu'}$. For a term with $\mu \le \lambda_j$ and $\mu' \le \lambda'_l$, the elements $\lambda_j - \mu$ and $\lambda'_l - \mu'$ of $Q_+$ have the fixed sum $\lambda_j + \lambda'_l - \nu$. So for each pair $(j, l)$ there are finitely many terms, and $(V \otimes W)_\nu$ has finite dimension. All weights lie in the cones $D(\lambda_j + \lambda'_l)$.

*Examples.* The sum of infinitely many copies of the trivial module $\mathbb{C}$ has a weight space of infinite dimension at $0$. For $A = (2)$, take $V = M(\Lambda)$ with the weights $\Lambda - k\alpha_1$, $k \ge 0$. In $\bigoplus_\lambda (V_\lambda)^*$ the space $(V_\lambda)^*$ has the weight $-\lambda$, since $(h\varphi)(u) = -\varphi(hu)$. So the weights are $-\Lambda + k\alpha_1$ for all $k \ge 0$. A cone $D(\lambda_j)$ contains only those with $k$ at most the coefficient of $\alpha_1$ in $\lambda_j + \Lambda$, so no finite union of cones contains them all.
:::

::: solution exr:ihwm-lean-primitive
The lemma is `IsSl2Triple.HasPrimitiveVectorWith.lie_e_pow_succ_toEnd_f`. For `P : t.HasPrimitiveVectorWith m μ` it states `⁅e, ψ (n + 1)⁆ = ((n + 1) * (μ - n)) • ψ n`, where `ψ n` is `((toEnd R L M f) ^ n) m`. One way to write the proof, which we did not compile, is the following.

```text
open LieModule in
example {R L M : Type*} [CommRing R] [LieRing L] [LieAlgebra R L]
    [AddCommGroup M] [Module R M] [LieRingModule L M] [LieModule R L M]
    {h e f : L} {t : IsSl2Triple h e f} {m : M} {n : ℕ}
    (P : t.HasPrimitiveVectorWith m (n : R)) :
    ⁅e, ((toEnd R L M f) ^ (n + 1)) m⁆ = 0 := by
  rw [P.lie_e_pow_succ_toEnd_f n, sub_self, mul_zero, zero_smul]
```

The lemma `pow_toEnd_f_eq_zero_of_eq_nat` needs `[IsNoetherian R M]`. For $R = \mathbb{C}$ this says that $M$ has finite dimension, which fails for $L(\Lambda)$ in most cases, for example at positive level (@exr:ihwm-strings-infinite). Its proof shows that $f^{n+1} m \ne 0$ would be a primitive vector with the eigenvalue $-n - 2$, and that finite dimension forbids this. In @thm:ihwm-integrable, part 2 of @prop:ihwm-schur takes its place: in $L(\Lambda)$ a vector of weight $\ne \Lambda$ that all $e_j$ kill is $0$. The $e_j$ with $j \ne i$ commute with $f_i$, so they need no lemma of this kind.
:::
