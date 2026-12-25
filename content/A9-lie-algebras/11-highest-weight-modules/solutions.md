---
title: Solutions
---

## Check yourself

::: answer chk:hwm-opening
1. The vector $e_i \otimes e_j^*$ has the weight $\varepsilon_i - \varepsilon_j$. So the weights are the six roots with multiplicity $1$ and $0$ with multiplicity $3$. The adjoint module has multiplicity $2$ at $0$. The other points agree.
2. The product $e_1^ie_2^je_3^k$ with $i + j + k = 3$ has the weight $i\varepsilon_1 + j\varepsilon_2 + k\varepsilon_3$. The ten weights are the corners $3\varepsilon_i$ of a triangle, two points on each side, and $0$ at the center, from $e_1e_2e_3$. All multiplicities are $1$. The vector is $e_1^3$.
3. Let $v = \sum_{i \leq j} c_{ij}e_ie_j$. Then $E_{12}v = c_{12}e_1^2 + 2c_{22}e_1e_2 + c_{23}e_1e_3$, so $c_{12} = c_{22} = c_{23} = 0$. Now $E_{23}v = c_{13}e_1e_2 + 2c_{33}e_2e_3$, so $c_{13} = c_{33} = 0$. This leaves $v = c_{11}e_1^2$.
:::

::: answer chk:hwm-weights
1. $\varepsilon_1 = \omega_1$, $\varepsilon_2 = -\omega_1 + \omega_2$ and $\varepsilon_3 = -\omega_2$. Only $\varepsilon_1$ is dominant.
2. For $A_2$ we have $-\omega_1 = (-1, 0)$, then $s_1$ gives $(1, -1)$ and $s_2$ gives $(0, 1)$, so the answer is $\omega_2$. For $B_2$ and $G_2$ the element $-1 = w_0$ is in $W$, so the answer is $\omega_1$.
3. For $\mathfrak{sl}_2$ yes: $\langle\tfrac12\alpha_1, \alpha_1\rangle = 1$, and it is the highest weight of $V(1)$. For $\mathfrak{sl}_3$ no, because $\langle\tfrac12\alpha_1, \alpha_2\rangle = -\tfrac12$ is not an integer.
:::

::: answer chk:hwm-highest
1. $E_{1n}$ is one: for $i < j$ the bracket $[E_{ij}, E_{1n}]$ is $0$, since $j \neq 1$ and $i \neq n$. Its weight is $\varepsilon_1 - \varepsilon_n = \alpha_1 + \dots + \alpha_{n-1}$.
2. No. Suppose that $(v, v')$ is a highest weight vector of weight $\nu$ that generates $V \oplus V'$. Then $v$ generates $V$ and $v'$ generates $V'$. So neither is $0$, and both are highest weight vectors of weight $\nu$. The highest weight of a module is unique, so both highest weights are $\nu$. But they are different.
:::

::: answer chk:hwm-verma
1. $\min(4, 2) + 1 = 3$. For $\gamma = \alpha_1 + \alpha_2$ the monomials are $E_{21}E_{32}v_\lambda$ and $E_{31}v_\lambda$.
2. The trivial module $\mathbb{C}$ is an irreducible highest weight module of highest weight $0$. So it is $L(0)$. The weights of $N(0)$ are all $-\gamma$ with $\gamma \in Q^+$ and $\gamma \neq 0$, with the multiplicities $p(\gamma)$.
:::

::: answer chk:hwm-sl2
1. By the scalar of $c$, $M(\lambda)$ can lie only in $M(\lambda)$ and in $M(-\lambda - 2)$. By @prop:hwm-sl2-verma the second case occurs when $m = -\lambda - 2$ is an integer $\geq 0$. So the answer is the integers $\lambda \leq -2$.
2. $e$ sends each $v_i$ to $(\lambda - i + 1)v_{i-1}$. So the kernel is spanned by $v_0$ and the $v_i$ with $i \geq 1$ and $i = \lambda + 1$. Its dimension is $2$ if $\lambda$ is an integer $\geq 0$, and $1$ otherwise.
3. $\lambda(h_{\alpha_1}) = 2$ and $\lambda(h_{\alpha_2}) = 0$. The vectors are $E_{21}^3v_\lambda$ with the weight $2\varepsilon_1 - 3\alpha_1 = -\varepsilon_1 + 3\varepsilon_2$, and $E_{32}v_\lambda$ with the weight $2\varepsilon_1 - \varepsilon_2 + \varepsilon_3$.
:::

::: answer chk:hwm-finite
1. Only for $\lambda = 0$. A module of dimension $1$ is one weight space, so $W$ fixes $\lambda$, and $s_i\lambda = \lambda$ gives $\langle\lambda, \alpha_i\rangle = 0$ for all $i$. The module $L(0)$ is the trivial module.
2. Only $f_2$. Here $\langle\lambda, \alpha_2\rangle = 0$, so $f_2v = 0$ as in the proof of @thm:hwm-dominant-finite. If a power of $f_1$ killed $v$, then $U(S_1)v$ would have finite dimension, and $\tfrac12$ would be an integer by @thm:sltw-classification.
3. The dominant weights $\leq (2, 0)$ are $(2, 0)$ and $(0, 1)$. The orbits are $(2, 0), (-2, 2), (0, -2)$ and $(0, 1), (1, -1), (-1, 0)$. These are the six points of the symmetric square.
:::

::: answer chk:hwm-examples
1. It is $L(\omega_2)$, with $\omega_2 = \varepsilon_1 + \varepsilon_2$. Its dual is $L(\omega_{4-2})$, so it is isomorphic to its dual.
2. It is $L(0, 2)$, with the weights $-2\varepsilon_i$ and $-\varepsilon_i - \varepsilon_j$ for $i < j$.
3. The adjoint module is an irreducible $L(\theta)$. The Killing form gives an isomorphism of $\mathfrak{g}$ with $\mathfrak{g}^*$. So $L(\theta) \cong L(-w_0\theta)$, and $-w_0\theta = \theta$.
:::

::: answer chk:hwm-limits
1. The condition is that $(\lambda + \rho)(h) = \lambda + 1$ is an integer $\geq 1$. So $\lambda$ is an integer $m \geq 0$, and the step gives $-m - 2$. These are the reducible modules $M(m)$ and their submodules.
2. $(\lambda + \rho)(h_{\alpha_i}) = \tfrac12$ is not an integer for $i = 1, 2$. For $\beta = \alpha_1 + \alpha_2$ we have $h_\beta = h_{\alpha_1} + h_{\alpha_2}$ and $(\lambda + \rho)(h_\beta) = 1$. So the step for $\beta$ leads to $\lambda - \alpha_1 - \alpha_2$. No simple root gives a step here.
:::

## Exercises

::: solution exr:hwm-fundamental-a2
1. For $\omega_1 = x\alpha_1 + y\alpha_2$ the equations are $2x - y = 1$ and $-x + 2y = 0$. So $x = 2y$, $3y = 1$ and $\omega_1 = \tfrac13(2\alpha_1 + \alpha_2)$. Exchanging the two roots gives $\omega_2$.
2. When $(\alpha_i, \alpha_i) = 2$ we have $\langle\lambda, \alpha_i\rangle = (\lambda, \alpha_i)$. So $(\omega_1, \omega_1) = \tfrac13(2 \cdot 1 + 0) = \tfrac23$, and also $(\omega_2, \omega_2) = \tfrac23$, while $(\omega_1, \omega_2) = \tfrac13(2 \cdot 0 + 1) = \tfrac13$. The length is $\sqrt{2/3}$. The cosine of the angle is $\tfrac12$, so the angle is $60^\circ$.
:::

::: solution exr:hwm-index-a2
1. By @exr:hwm-fundamental-a2, $a\omega_1 + b\omega_2 = \tfrac13(2a + b)\alpha_1 + \tfrac13(a + 2b)\alpha_2$. Since $2a + b = 3a - (a - b)$ and $a + 2b = 3b + (a - b)$, both coefficients are integers exactly when $3$ divides $a - b$.
2. The map $\Lambda \to \mathbb{Z}/3$, $a\omega_1 + b\omega_2 \mapsto a - b$ is a surjective homomorphism with the kernel $Q$. It sends $0$, $\omega_1$, $\omega_2$ to $0$, $1$, $-1$.
:::

::: solution exr:hwm-triangles
1. $\varepsilon_1$, $\varepsilon_2 = \varepsilon_1 - \alpha_1$ and $\varepsilon_3 = \varepsilon_1 - \alpha_1 - \alpha_2$. For the dual: $-\varepsilon_3$, $-\varepsilon_2 = -\varepsilon_3 - \alpha_2$ and $-\varepsilon_1 = -\varepsilon_3 - \alpha_1 - \alpha_2$.
2. $h_{\alpha_1} = \operatorname{diag}(1, -1, 0)$ and $h_{\alpha_2} = \operatorname{diag}(0, 1, -1)$. So $\varepsilon_1, \varepsilon_2, \varepsilon_3$ give $(1, 0)$, $(-1, 1)$ and $(0, -1)$. The weights $-\varepsilon_3, -\varepsilon_2, -\varepsilon_1$ give $(0, 1)$, $(1, -1)$ and $(-1, 0)$.
:::

::: solution exr:hwm-partition
1. The root $\alpha_1 + \alpha_2$ occurs $c$ times, and $\alpha_1$ and $\alpha_2$ occur $2 - c$ times each, for $c = 0, 1, 2$.
2. There are three: $\alpha_1 + 2\alpha_2$ once; $\alpha_1 + \alpha_2$ and $\alpha_2$ once each; $\alpha_1$ once and $\alpha_2$ twice.
3. The simple roots are positive roots. So the coefficients of $\gamma$ give a family for $\gamma$, and $p(\gamma) \geq 1$. In a family for $k\alpha_i$ no positive root can occur that has a positive coefficient at another simple root. The only positive root without such a coefficient is $\alpha_i$, because no other positive multiple of $\alpha_i$ is a root. So $\alpha_i$ occurs $k$ times, and this is the only family.
:::

::: solution exr:hwm-index-rank-two
1. For $B_2$ we have $\omega_1 = \alpha_1 + \alpha_2$ and $\omega_2 = \tfrac12(\alpha_1 + 2\alpha_2)$. So $a\omega_1 + b\omega_2 = (a + \tfrac b2)\alpha_1 + (a + b)\alpha_2$, which is in $Q$ exactly for even $b$. The quotient has order $2$. For $G_2$ put $\omega = 2\alpha_1 + \alpha_2$. Then $\langle\omega, \alpha_1\rangle = 4 - 3 = 1$ and $\langle\omega, \alpha_2\rangle = -2 + 2 = 0$, so $\omega = \omega_1$. In the same way $\langle 3\alpha_1 + 2\alpha_2, \alpha_1\rangle = 6 - 6 = 0$ and $\langle 3\alpha_1 + 2\alpha_2, \alpha_2\rangle = -3 + 4 = 1$. So $\Lambda = Q$.
2. Every element of $\Lambda$ is the restriction to $H$ of some $\sum c_i\varepsilon_i$ with integers $c_i$, because $\omega_k = \varepsilon_1 + \dots + \varepsilon_k$. The integers are unique up to adding one integer to all of them. So $\sum c_i$ is well defined modulo $n$, and we get a homomorphism $\Lambda \to \mathbb{Z}/n$ with $\omega_1 \mapsto 1$. It is surjective. If $\sum c_i = nc$, then we subtract $c$ from each $c_i$ and may suppose that $\sum c_i = 0$. Then $\sum c_i\varepsilon_i = \sum_k (c_1 + \dots + c_k)\alpha_k \in Q$. Conversely the roots go to $0$. So the kernel is $Q$, and $\Lambda/Q \cong \mathbb{Z}/n$ is generated by the class of $\omega_1$.
:::

::: solution exr:hwm-finite-dominant
1. For $\beta = \sum k_i\alpha_i \in \Phi^+$ we have $(\lambda + \beta)(h) = \lambda(h) + \sum k_i$ with $\sum k_i \geq 1$. So $\lambda + \beta$ is not a weight, and $L_\beta v \subseteq V_{\lambda + \beta} = 0$.
2. The vector $v$ generates $V$, so $V$ is a highest weight module of highest weight $\lambda$. By @thm:hwm-structure each other weight is $\mu = \lambda - \sum k_i\alpha_i$ with integers $k_i \geq 0$, not all $0$. So $\lambda(h) - \mu(h) = \sum k_i \geq 1$.
3. By @prop:hwm-weights-integral, $\lambda \in \Lambda$, and $s_i\lambda = \lambda - \langle\lambda, \alpha_i\rangle\alpha_i$ is a weight. So $\lambda(h) - (s_i\lambda)(h) = \langle\lambda, \alpha_i\rangle$ is $0$ or at least $1$ by part 2. Hence $\lambda$ is dominant, and $V \cong L(\lambda)$ by @thm:hwm-classification. The uniqueness of $\lambda$ is in part 2: the number $\lambda(h)$ is the largest one for only one weight.
:::

::: solution exr:hwm-sl-n-fundamental
1. Let $w = \sum c_Se_S$ be killed by all $E_{i,i+1}$, and let $S \neq \{1, \dots, k\}$. Then there is $i$ with $i + 1 \in S$ and $i \notin S$. The vector $E_{i,i+1}w$ is the sum of the $\pm c_Te_{T'}$ over all $T$ with $i + 1 \in T$, $i \notin T$, where $T'$ is $T$ with $i$ in place of $i + 1$. The sets $T'$ are different, so $c_S = 0$. Hence $w$ is a multiple of $e_1 \wedge \dots \wedge e_k$. By Weyl's theorem the module is a direct sum of irreducible modules. Each of them has a highest weight vector (@prop:hwm-finite-dominant), and these are linearly independent. So there is one summand.
2. Let $u_k = e_1 \wedge \dots \wedge e_k$, and take $p_k$ factors $\Lambda^k\mathbb{C}^n$ for each $k$. Let $u$ be the tensor product of the vectors $u_k$, each $p_k$ times. It is not $0$. An element $x \in \mathfrak{g}$ acts on a tensor product as the sum of its actions on the factors. So $\mathfrak{n}^+u = 0$, and $u$ has the weight $\sum p_k\omega_k$. When all $p_k$ are $0$, take the trivial module.
3. The submodule $U(\mathfrak{g})u$ is a highest weight module of finite dimension with the highest weight $\lambda = \sum p_k\omega_k$. By @cor:hwm-irreducible it is irreducible, so it is $L(\lambda)$. By @prop:hwm-lattice-basis every dominant weight has this form.
:::

::: solution exr:hwm-verma-free
1. Let $h_i' = h_i - \lambda(h_i)$. For fixed exponents $a$ and $c$, the products $y^ah_1^{b_1} \cdots h_\ell^{b_\ell}x^c$ and $y^a(h_1')^{b_1} \cdots (h_\ell')^{b_\ell}x^c$ span the same space, because the $h_i$ commute. An expansion of the second product has the first as its term of highest degree. So by the PBW theorem the products $y^a(h')^bx^c$ are also a basis of $U(\mathfrak{g})$. Let $J$ be the span of those with $(b, c) \neq (0, 0)$. The others are the $y^a$, a basis of $U(\mathfrak{n}^-)$. So $U(\mathfrak{g}) = U(\mathfrak{n}^-) \oplus J$, and we have to show that $J = I_\lambda$.

If $(b, c) \neq (0, 0)$, then the last factor of $y^a(h')^bx^c$ is some $x_j$ or $h_i'$. So $J \subseteq I_\lambda$. For the converse, let $\chi : U(\mathfrak{b}) \to \mathbb{C}$ be the algebra homomorphism with $\chi(h) = \lambda(h)$ and $\chi(\mathfrak{n}^+) = 0$. It exists because $[\mathfrak{b}, \mathfrak{b}] \subseteq \mathfrak{n}^+$. It is $0$ on the basis elements $(h')^bx^c$ with $(b, c) \neq (0, 0)$ and $1$ on $1$. So the span $K$ of these elements is the kernel of $\chi$, and $K$ is an ideal of $U(\mathfrak{b})$. Now $U(\mathfrak{g}) = U(\mathfrak{n}^-)U(\mathfrak{b})$ and $J = U(\mathfrak{n}^-)K$. The generators of $I_\lambda$ lie in $K$, so
$$ I_\lambda \subseteq U(\mathfrak{g})K = U(\mathfrak{n}^-)U(\mathfrak{b})K = U(\mathfrak{n}^-)K = J . $$

2. By part 1 the classes of the $y^a$ are a basis. Let $\overline{1}$ be the class of $1$. It is not $0$, and it generates the quotient. For $h \in H$, $h\overline{1} = \lambda(h)\overline{1}$, since $h - \lambda(h) \in I_\lambda$. Also $x\overline{1} = 0$ for $x \in \mathfrak{n}^+$.

3. By the universal property there is a homomorphism $\varphi : M(\lambda) \to U(\mathfrak{g})/I_\lambda$ with $\varphi(v_\lambda) = \overline{1}$. The elements $u \otimes 1$ span $M(\lambda)$, and each $u$ is a sum of products $y^aw$ with $w \in U(\mathfrak{b})$. Since $y^aw \otimes 1 = \chi(w)y^a \otimes 1$, the vectors $y^av_\lambda$ span $M(\lambda)$. Now $\varphi$ takes them to the basis of part 2. So they are linearly independent, and $\varphi$ is bijective.
:::

::: solution exr:hwm-sl2-verma
1. The numbers $\lambda - 2i$ are different, so every weight space is a line $\mathbb{C}v_i$. By @lem:hwm-weights, $W$ is the sum of some of these lines, and $i$ exists. If $i \geq 1$, then $ev_i \in W$ is a multiple of $v_{i-1}$, which is not in $W$. So $ev_i = 0$. For $i = 0$ this holds too.
2. The vector $v_i$ is a highest weight vector of weight $\mu = \lambda - 2i$. As for $v_0$, $cv_i = \tfrac12\mu(\mu + 2)v_i$. So
$$ 0 = (\lambda - \mu)(\lambda + \mu + 2) = 4i(\lambda - i + 1) . $$
So $i = 0$ or $i = \lambda + 1$. In the second case $\lambda = i - 1$ is an integer $\geq 0$. The vectors $f^kv_i$ are nonzero multiples of $v_{i+k}$, so $W$ contains all $v_j$ with $j \geq i$, and no others. So the submodules are $0$ and $M(\lambda)$, and for an integer $\lambda \geq 0$ also the span of $v_{\lambda+1}, v_{\lambda+2}, \dots$. This span is a submodule, because $ev_{\lambda+1} = 0$.
3. The homomorphisms $M(\mu) \to M(\lambda)$ correspond to the vectors $w$ of weight $\mu$ in $M(\lambda)$ with $ew = 0$. The weight space is a line or $0$. So the dimension is $1$ if $\mu = \lambda$, or if $\lambda$ is an integer $\geq 0$ and $\mu = -\lambda - 2$. It is $0$ in all other cases.
:::

::: solution exr:hwm-endomorphisms
1. Let $v$ generate $V$ and let $\varphi : V \to V$ be a homomorphism. Then $\varphi(v)$ has the weight $\lambda$, and $V_\lambda = \mathbb{C}v$. So $\varphi(v) = sv$ with a number $s$. For $u \in U(\mathfrak{g})$, $\varphi(uv) = u\varphi(v) = suv$. So $\varphi = s$ on $V = U(\mathfrak{g})v$.
2. Let $z$ be in the center. The map $w \mapsto zw$ commutes with $U(\mathfrak{g})$, so it is a homomorphism $V \to V$. By part 1 it is a number. Let $z$ act on $M(\lambda)$ as the number $s$. Then it acts as $s$ on every quotient of $M(\lambda)$, and $V$ is one of them.
:::

::: solution exr:hwm-depth
1. At depth $k$ the values for $(a, b) = (k, 0), (k - 1, 1), \dots, (0, k)$ are $1$; $1, 1$; $1, 2, 1$; $1, 2, 2, 1$; $1, 2, 3, 2, 1$. So $d_0, \dots, d_4 = 1, 2, 4, 6, 9$. The value at $(1, 1)$ is $2$ and the value at $(2, 2)$ is $3$.
2. In the same order the values are $1$; $1, 1$; $1, 2, 1$; $1, 2, 3, 1$; $1, 2, 4, 3, 1$. The sums are $1, 2, 4, 7, 11$.
3. A family that uses $\alpha_1 + \alpha_2$ exactly $c$ times has the depth $k$ if $\alpha_1$ and $\alpha_2$ occur $k - 2c$ times together. This gives $k - 2c + 1$ families. So $d_k = \sum_{0 \leq c \leq k/2} (k - 2c + 1)$. For $k = 2r$ this is the sum of the odd numbers from $1$ to $2r + 1$, which is $(r + 1)^2 = (k + 2)^2/4$. For $k = 2r + 1$ it is the sum of the even numbers from $2$ to $2r + 2$, which is $(r + 1)(r + 2) = ((k + 2)^2 - 1)/4$. In both cases this is $\lfloor (k + 2)^2/4 \rfloor$.
:::

::: solution exr:hwm-lean
```lean
import Mathlib

example (L M : Type*) [LieRing L] [LieAlgebra ℂ L] [LieRing.IsNilpotent L]
    [AddCommGroup M] [Module ℂ M] [LieRingModule L M] [LieModule ℂ L M]
    (χ ψ : L → ℂ) (h : χ ≠ ψ) :
    Disjoint (LieModule.genWeightSpace M χ) (LieModule.genWeightSpace M ψ) := by
  exact (LieModule.iSupIndep_genWeightSpace ℂ L M).pairwiseDisjoint h
```

The theorem says that each space has intersection $0$ with the sum of all the others. The lemma `iSupIndep.pairwiseDisjoint` takes one of the others.
:::

::: solution exr:hwm-structure
1. Let $w \in V'$ and $u' \in U(\mathfrak{g})$. Then $\xi(uu'w) = 0$ for all $u$, so $u'w \in V'$. So $V'$ is a submodule. Since $\xi(1 \cdot v) = 1$, $v \notin V'$ and $V' \neq V$. Let $W \neq V$ be a submodule and $w \in W$. If $\xi(w) \neq 0$, then the component of $w$ in $V_\lambda = \mathbb{C}v$ is a nonzero multiple of $v$. By @lem:hwm-weights it is in $W$, and then $W = V$, a contradiction. So $\xi = 0$ on $W$. For $w \in W$ and $u \in U(\mathfrak{g})$ we have $uw \in W$ and $\xi(uw) = 0$. So $W \subseteq V'$.
2. Let $w \in V$ with $\xi(uw) = 0$ for all $u \in U(\mathfrak{n}^+)$. By the PBW theorem $U(\mathfrak{g})$ is spanned by products $y^ah^bx^c$, where $h^b$ is a monomial in $h_1, \dots, h_\ell$. If $a \neq 0$, then $y^ah^bx^cw$ is in the sum of the spaces $L_{-\beta}V_\mu \subseteq V_{\mu - \beta}$. All $\mu$ are $\leq \lambda$, so $\mu - \beta \neq \lambda$, and $\xi$ is $0$ on it. If $a = 0$, then $h^b$ multiplies the component of weight $\lambda$ by a number $s$, and $\xi(h^bx^cw) = s\xi(x^cw) = 0$.
3. Write $e_1 = E_{12}$, $e_2 = E_{23}$, $f_1 = E_{21}$, $f_2 = E_{32}$. We use $[e_i, f_i] = h_{\alpha_i}$ and $[e_1, f_2] = [e_2, f_1] = 0$. The vector $f_2v$ has the value $b - 2$ for $h_{\alpha_2}$ and $a + 1$ for $h_{\alpha_1}$. So $e_1f_1f_2v = (a + 1)f_2v$ and $e_2f_1f_2v = bf_1v$. In the same way $e_1f_2f_1v = af_2v$ and $e_2f_2f_1v = (b + 1)f_1v$. This gives the table.

| | $f_1f_2v$ | $f_2f_1v$ |
|---|---|---|
| $e_2e_1$ | $(a + 1)b\,v$ | $ab\,v$ |
| $e_1e_2$ | $ab\,v$ | $a(b + 1)\,v$ |

The vectors $f_1f_2v$ and $f_2f_1v$ are a basis of the weight space of $\lambda - \alpha_1 - \alpha_2$, since $[f_1, f_2] = -E_{31}$. The products $e_2e_1$ and $e_1e_2$ span the part of $U(\mathfrak{n}^+)$ that raises this weight to $\lambda$. So by part 2 the space $N(\lambda)$ at this weight is the kernel of the matrix, and $\dim L(\lambda)_{\lambda - \alpha_1 - \alpha_2}$ is its rank. The determinant is
$$ ab\bigl((a + 1)(b + 1) - ab\bigr) = ab(a + b + 1) . $$
The rank is $2$ if $ab(a + b + 1) \neq 0$. It is $0$ if $a = b = 0$. In all other cases some entry is not $0$, and the rank is $1$.

The adjoint module has $a = b = 1$. The rank is $2$, the multiplicity at the center of the hexagon. For $\mathbb{C}^3$ with $(1, 0)$, its dual with $(0, 1)$ and $S^2\mathbb{C}^3$ with $(2, 0)$ the rank is $1$, as in the pictures.
:::

::: solution exr:hwm-dominant-finite
1. By @lem:hwm-simple-step each $f_i^{m_i+1}v$ is a highest weight vector of weight $\lambda - (m_i + 1)\alpha_i$. The weights of the submodule that it generates are $\leq \lambda - (m_i + 1)\alpha_i < \lambda$. So $N'_\lambda = 0$, and the image $\bar v$ of $v$ in $V = M(\lambda)/N'$ is not $0$.
2. In $V$ we have $f_i^{m_i+1}\bar v = 0$ by the definition of $N'$. The irreducibility of $L(\lambda)$ was used only for this first step. The set of the vectors that a power of $f_i$ kills is a submodule by @eq:hwm-leibniz, and it contains $\bar v$, which generates $V$. The weights of $V$ are $\leq \lambda$, so powers of $e_i$ kill each vector. The two last steps use only this, @thm:hwm-structure and @prop:sltw-symmetric. So $W$ permutes the weights of $V$, there are finitely many, and $\dim V$ is finite.
3. $V$ is a highest weight module of finite dimension, so it is irreducible (@cor:hwm-irreducible). Hence $N'$ is a maximal submodule, and it is $N(\lambda)$, the only one (@thm:hwm-structure).
4. Here $m_1 = 1$ and $m_2 = 0$, so the relations are $f_1^2v = 0$ and $f_2v = 0$. The space of weight $\lambda - \alpha_1 - \alpha_2$ is spanned by $f_1f_2v = 0$ and $f_2f_1v$. The weights of $N'$ generated by $f_1^2v$ are $\leq \lambda - 2\alpha_1$, so they do not contain this weight. In the submodule generated by $f_2v$ only the multiples of $f_1f_2v$ have this weight. The space has dimension $2$ in $M(\lambda)$, so the dimension is $2 - 1 = 1$. It is the weight $\varepsilon_3$ of $\mathbb{C}^3$.
:::

::: solution exr:hwm-dual
1. By @thm:hwm-dominant-finite, $\dim V_{w_0\lambda} = \dim V_\lambda = 1$. If $w_0\lambda - \alpha_i$ were a weight, then so would be $w_0^{-1}(w_0\lambda - \alpha_i) = \lambda - w_0^{-1}\alpha_i$. Since $w_0^{-1}\alpha_i$ is a negative root, this weight is $> \lambda$, a contradiction. So $f_iu = 0$.
2. For $h \in H$, $(h\xi)(x) = -\xi(hx)$ is $-(w_0\lambda)(h)\xi(x)$ for $x$ in each weight space. So $\xi$ has the weight $-w_0\lambda$. The vector $e_i\xi$ is $x \mapsto -\xi(e_ix)$. It can be nonzero only on $V_{w_0\lambda - \alpha_i} = 0$, so $e_i\xi = 0$. By @lem:hwm-generators, $\xi$ is a highest weight vector. The submodule $N = U(\mathfrak{g})\xi$ has finite dimension, so $N \cong L(-w_0\lambda)$ by @cor:hwm-irreducible. The vectors of $V$ on which all of $N$ is $0$ form a submodule that does not contain $u$, so it is $0$. Hence $N = V^*$.
3. The map $v \otimes w \mapsto v \wedge w$ commutes with $\mathfrak{g}$, because $x$ acts on a wedge as the sum of its actions on the factors. An $x \in \mathfrak{sl}_n$ acts on $e_1 \wedge \dots \wedge e_n$ as its trace, which is $0$. So $v \mapsto (w \mapsto v \wedge w)$ is a homomorphism $\Lambda^k\mathbb{C}^n \to (\Lambda^{n-k}\mathbb{C}^n)^*$. It is not $0$, since $e_S \wedge e_{S'} \neq 0$ for the complement $S'$ of $S$. Both modules are irreducible, so it is an isomorphism. Exchange $k$ and $n - k$.
4. $L(a, b)^* \cong L(b, a)$, so the condition is $a = b$.
:::

::: solution exr:hwm-small-modules
1. The weights in coordinates $(p_1, p_2)$ are $(0, 1)$, then $(0, 1) - (-1, 2) = (1, -1)$, then $(1, -1) - (2, -2) = (-1, 1)$, and $(-1, 1) - (-1, 2) = (0, -1)$. These are different. Let $v_1 = v$, $v_2 = f_2v_1$, $v_3 = f_1v_2$ and $v_4 = f_2v_3$. By @ex:hwm-b2 all weights have multiplicity $1$. So every $f_i$ or $e_i$ that is not listed leads to a weight that does not occur, and is $0$. For $S_2$ the vector $v_1$ is primitive of weight $1$, so $v_2 \neq 0$ and $e_2v_2 = v_1$. For $S_1$ the vector $v_2$ is primitive of weight $1$, so $v_3 \neq 0$ and $e_1v_3 = v_2$. For $S_2$ the vector $v_3$ is primitive of weight $1$, so $v_4 \neq 0$ and $e_2v_4 = v_3$. So the nonzero values are $f_2v_1 = v_2$, $f_1v_2 = v_3$, $f_2v_3 = v_4$, $e_2v_2 = v_1$, $e_1v_3 = v_2$ and $e_2v_4 = v_3$.
2. The weights are the sums of two of the four points $\tfrac12(\pm\varepsilon_1 \pm \varepsilon_2)$. We get $\pm\varepsilon_1 \pm \varepsilon_2$ once each, $\pm\varepsilon_1$ and $\pm\varepsilon_2$ twice each, and $0$ four times: $4 + 8 + 4 = 16$. The highest weight is $2\omega_2$, and $L(0, 2)$ is a summand. It is the adjoint module, with the eight roots once and $0$ twice. There remain $\pm\varepsilon_1$, $\pm\varepsilon_2$ once and $0$ twice. The highest of them is $\omega_1$, which gives $L(1, 0)$ with $0$ once. The last weight $0$ gives $L(0, 0)$. So the module is $L(0, 2) \oplus L(1, 0) \oplus L(0, 0)$, with the dimensions $10 + 5 + 1$.
3. If $x \neq 0$ has weight $\mu$ with $e_ix = 0$ and $m = \langle\mu, \alpha_i\rangle > 0$, then $f_i^kx \neq 0$ for $k \leq m$ (@thm:sltw-classification). Start with $\omega_1 = 2\alpha_1 + \alpha_2$, where $\langle\omega_1, \alpha_1\rangle = 1$. The weights on the way are $2\alpha_1 + \alpha_2$, $\alpha_1 + \alpha_2$, $\alpha_1$, $0$, $-\alpha_1$, $-\alpha_1 - \alpha_2$, $-2\alpha_1 - \alpha_2$. The numbers that we need are $\langle\alpha_1 + \alpha_2, \alpha_2\rangle = 1$, $\langle\alpha_1, \alpha_1\rangle = 2$, $\langle-\alpha_1, \alpha_2\rangle = 1$ and $\langle-\alpha_1 - \alpha_2, \alpha_1\rangle = 1$. At the start of each of these strings $e_i$ gives $0$. For $\alpha_1 + 2\alpha_2$, $2\alpha_1$, $-\alpha_1 + \alpha_2$ and $-\alpha_2$ are not short roots or $0$, so they are not weights. Hence all seven vectors are nonzero.
4. The weights are the sums of two different elements of the list of the six short roots and $0$. A long root is the sum of two short roots with the angle $60^\circ$, in one way. A short root $\beta$ is $\beta + 0$ and also the sum of its two neighbors in the hexagon, so it has the multiplicity $2$. The weight $0$ is $\beta + (-\beta)$ in $3$ ways. The sum is $6 + 12 + 3 = 21$. The highest weight is $\omega_2$, so $L(0, 1)$ is a summand, with all roots once and $0$ twice. There remain the short roots once and $0$ once, which are the weights of $L(1, 0)$. By @cor:hwm-finite-classification the rest is a direct sum of modules $L(\mu)$, and its highest weight $\omega_1$ gives the summand $L(1, 0)$ of dimension $7$.
:::

::: solution exr:hwm-verma-maps
Write $e_1 = E_{12}$ and $e_2 = E_{23}$. Since $E_{13} = [e_1, e_2]$, a weight vector that $e_1$ and $e_2$ kill is a highest weight vector or $0$. We have $\lambda(h_{\alpha_1}) = A - 1$ and $\lambda(h_{\alpha_2}) = B - 1$. In $U(\mathfrak{n}^-)$ let $f_3 = [f_1, f_2] = -E_{31}$. It commutes with $f_1$ and $f_2$, because $2\alpha_1 + \alpha_2$ and $\alpha_1 + 2\alpha_2$ are not roots.

1. Let $w = (c_1f_1f_2 + c_2f_2f_1)v_\lambda$. The commutation rules give
$$ e_1w = (c_1A + c_2(A - 1))f_2v_\lambda, \qquad e_2w = (c_1(B - 1) + c_2B)f_1v_\lambda . $$
With $B = 1 - A$ the second coefficient is $-(c_1A + c_2(A - 1))$. So $c_1 = A - 1$, $c_2 = -A$ is a solution, and the two numbers are not both $0$. The vectors $f_1f_2v_\lambda$ and $f_2f_1v_\lambda$ are linearly independent, so $w \neq 0$.

2. The operator $\operatorname{ad} f_1$ is a derivation of $U(\mathfrak{n}^-)$ with $f_2 \mapsto f_3 \mapsto 0$. So
$$ (\operatorname{ad} f_1)^k(f_2^n) = n(n - 1) \cdots (n - k + 1)\, f_2^{n-k}f_3^k , $$
and this is $0$ for $k > n$. In the PBW basis $f_1^if_2^jf_3^k$ the element $F(A)$ is a combination of the different monomials $f_1^{n-k}f_2^{n-k}f_3^k$. The coefficient for $k = 0$ is $1$. So $F(A) \neq 0$.

Let $l$ and $r$ be the left and the right multiplication by $f_1$. They commute, and $r = l - \operatorname{ad} f_1$. So for an integer $A \geq n$
$$ f_2^nf_1^A = r^A(f_2^n) = \sum_{k=0}^{A} (-1)^k \binom{A}{k} f_1^{A-k}(\operatorname{ad} f_1)^k(f_2^n) = f_1^{A-n}F(A) , $$
because the terms with $k > n$ are $0$.

3. Since $\lambda(h_{\alpha_1}) = A - 1 \geq 0$ is an integer, $f_1^Av_\lambda$ is a highest weight vector of weight $\lambda - A\alpha_1$ (@lem:hwm-simple-step). The value of this weight at $h_{\alpha_2}$ is $B - 1 + A = n - 1 \geq 0$. So by the same lemma $f_2^nf_1^Av_\lambda$ is $0$ or a highest weight vector. Let $z = F(A)v_\lambda$ and $q = A - n \geq 0$. By part 2, $e_1$ and $e_2$ kill $f_1^qz$.

By @cor:pbw-domain and @prop:hwm-verma-free, $f_1$ is injective on $M(\lambda)$. Since $e_2$ commutes with $f_1$, $f_1^qe_2z = e_2f_1^qz = 0$. So $e_2z = 0$. The weight of $z$ is $\lambda - n\beta$, and its value at $h_{\alpha_1}$ is $A - 1 - n = q - 1$. If $q = 0$, then $e_1z = 0$ already. If $q \geq 1$, then by @eq:sltw-commutation
$$ 0 = e_1f_1^qz = f_1^qe_1z + qf_1^{q-1}(h_{\alpha_1} - q + 1)z = f_1^qe_1z , $$
and $e_1z = 0$. By part 2, $z \neq 0$. So $z$ is a highest weight vector.

4. Fix $n$ and let $A$ vary, with $B = n - A$. The coefficients of $F(A)$ in the PBW basis are polynomials in $A$. For $u$ in this basis, $e_iuv_\lambda$ is a combination of basis vectors whose coefficients are polynomials in $\lambda(h_{\alpha_1}) = A - 1$ and $\lambda(h_{\alpha_2}) = n - A - 1$. So the coefficients of $e_iF(A)v_\lambda$ are polynomials in $A$. By part 3 they are $0$ for all integers $A \geq n$. A polynomial with infinitely many zeros is $0$. So $e_1$ and $e_2$ kill $F(A)v_\lambda$ for every $A \in \mathbb{C}$, and this vector is not $0$ by part 2.

So one step for the root $\beta$ gives a nonzero homomorphism $M(\lambda - n\beta) \to M(\lambda)$. For the simple roots @lem:hwm-simple-step gives one. All these maps are injective (@prop:hwm-verma-injective). So the composition of the maps along a chain is not $0$.
:::

::: solution exr:hwm-harish-chandra
1. By the PBW theorem the products $y^ah^bx^c$ are a basis of $U(\mathfrak{g})$, where $h^b$ is a monomial in $h_1, \dots, h_\ell$. Those with $a = 0$ and $c = 0$ are a basis of $U(H)$. We show that the others span $R = \mathfrak{n}^-U(\mathfrak{g}) + U(\mathfrak{g})\mathfrak{n}^+$. Each of them begins with some $y_j$ or ends with some $x_j$, so it is in $R$. Conversely, let $y \in \mathfrak{n}^-$. The product $y\,y^ah^bx^c$ is a sum of terms $y^{a'}h^bx^c$. Here $yy^a$ is in $\mathfrak{n}^-U(\mathfrak{n}^-)$, so only $a' \neq 0$ occur: the algebra homomorphism $U(\mathfrak{n}^-) \to \mathbb{C}$ with $\mathfrak{n}^- \mapsto 0$ takes $yy^a$ to $0$ and picks out the coefficient of $1$. In the same way $y^ah^bx^cx$ with $x \in \mathfrak{n}^+$ is a sum of terms with $c' \neq 0$.

2. If $u \in U(H)$, then $\pi(uh) = uh$, and $\psi(uh) = \psi(u)\lambda(h)$. If $u \in \mathfrak{n}^-U(\mathfrak{g})$, then $uh$ is there too, and both sides are $0$. If $u = u'x$ with $x \in \mathfrak{n}^+$, then $uh = u'hx + u'[x, h]$. This is in $U(\mathfrak{g})\mathfrak{n}^+$, and both sides are $0$. By part 1 these three cases are enough. The second equation holds because $ux \in U(\mathfrak{g})\mathfrak{n}^+$ and $\pi(ux) = 0$.

3. Let $u \in J_\lambda$ and $u'' \in U(\mathfrak{g})$. Then $\psi(u'u''u) = 0$ for all $u'$, so $u''u \in J_\lambda$. So $J_\lambda$ is a left ideal. Since $\psi(1 \cdot 1) = 1$, $1 \notin J_\lambda$. By part 2, $\psi(u'x) = 0$ and $\psi(u'(h - \lambda(h))) = 0$ for all $u'$. So $J_\lambda$ contains these elements.

4. Let $K \neq U(\mathfrak{g})$ be a left ideal that contains $\mathfrak{n}^+$ and all $h - \lambda(h)$. The module $V = U(\mathfrak{g})/K$ is generated by the class $\overline{1} \neq 0$. This class has the weight $\lambda$, and $\mathfrak{n}^+$ kills it. So $V$ is a highest weight module, and $V_\lambda = \mathbb{C}\overline{1}$ (@thm:hwm-structure).

Let $u \in U(\mathfrak{g})$. By part 1 we can write $u = \pi(u) + u_1 + u_2$ with $u_1 \in \mathfrak{n}^-U(\mathfrak{g})$ and $u_2 \in U(\mathfrak{g})\mathfrak{n}^+$. Then $\pi(u)\overline{1} = \psi(u)\overline{1}$ and $u_2\overline{1} = 0$. The vector $u_1\overline{1}$ lies in the sum of the spaces $V_\mu$ with $\mu \neq \lambda$, because $\mathfrak{n}^-$ lowers the weights. So $\psi(u)$ is the coefficient of $\overline{1}$ in $u\overline{1}$. If $u \in K$, then $u\overline{1} = 0$, so $\psi(u) = 0$. For $u \in K$ and $u' \in U(\mathfrak{g})$ we have $u'u \in K$, and $\psi(u'u) = 0$. So $K \subseteq J_\lambda$.

So $J_\lambda$ contains every such $K$. A left ideal other than $U(\mathfrak{g})$ that contains $J_\lambda$ is such a $K$, so $J_\lambda$ is maximal. It is the only maximal one that contains these elements. The quotient $U(\mathfrak{g})/J_\lambda$ is irreducible, and it is a highest weight module of highest weight $\lambda$. By @thm:hwm-classification it is isomorphic to $L(\lambda)$.
:::
