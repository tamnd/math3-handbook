---
title: Solutions
---

## Check yourself

::: answer chk:hwm-opening
1. The vector $e_i \otimes e_j^*$ has the weight $\varepsilon_i - \varepsilon_j$. So the weights are the six roots with multiplicity $1$ and $0$ with multiplicity $3$. The adjoint module has multiplicity $2$ at $0$. The other points agree.
2. The product $e_1^ie_2^je_3^k$ with $i + j + k = 3$ has the weight $i\varepsilon_1 + j\varepsilon_2 + k\varepsilon_3$. The ten weights are the corners $3\varepsilon_i$ of a triangle, two points on each side, and $0$ at the center, from $e_1e_2e_3$. All multiplicities are $1$. The vector is $e_1^3$.
3. Let $v = \sum_{i \leq j} c_{ij}e_ie_j$. Then $E_{12}v = c_{12}e_1^2 + 2c_{22}e_1e_2 + c_{23}e_1e_3$, so $c_{12} = c_{22} = c_{23} = 0$. Now $E_{23}v = c_{13}e_1e_2 + 2c_{33}e_2e_3$, so $c_{13} = c_{33} = 0$. This leaves $v = c_{11}e_1^2$.
:::

::: answer chk:hwm-highest
1. $E_{1n}$ is one: for $i < j$ the bracket $[E_{ij}, E_{1n}]$ is $0$, since $j \neq 1$ and $i \neq n$. Its weight is $\varepsilon_1 - \varepsilon_n = \alpha_1 + \dots + \alpha_{n-1}$.
2. No. Suppose that $(v, v')$ is a highest weight vector of weight $\nu$ that generates $V \oplus V'$. Then $v$ generates $V$ and $v'$ generates $V'$. So neither is $0$, and both are highest weight vectors of weight $\nu$. The highest weight of a module is unique, so both highest weights are $\nu$. But they are different.
3. The condition is $\alpha_1 - \mu \in Q^+$. It holds for $\alpha_1$, $0$, $-\alpha_1$, $-\alpha_2$ and $-\alpha_1 - \alpha_2$. It fails for $\alpha_2$ and $\alpha_1 + \alpha_2$, where the coefficient of $\alpha_2$ in $\alpha_1 - \mu$ is $-1$.
:::

::: answer chk:hwm-verma
1. For $u \in U(\mathfrak{g})$, $u \otimes 1 = uw^{-1}w \otimes 1 = uw^{-1} \otimes w \cdot 1 = 0$. These elements span the tensor product, so it would be $0$. But $v_\lambda \neq 0$ by @prop:hwm-verma-free. So there is no such $w$.
2. $\min(4, 2) + 1 = 3$. For $\gamma = \alpha_1 + \alpha_2$ the monomials are $E_{21}E_{32}v_\lambda$ and $E_{31}v_\lambda$.
3. The trivial module $\mathbb{C}$ is an irreducible highest weight module of highest weight $0$. So it is $L(0)$. The weights of $N(0)$ are all $-\gamma$ with $\gamma \in Q^+$ and $\gamma \neq 0$, with the multiplicities $p(\gamma)$.
:::

::: answer chk:hwm-sl2
1. By the scalar of $c$, $M(\lambda)$ can lie only in $M(\lambda)$ and in $M(-\lambda - 2)$. By @prop:hwm-sl2-verma the second case occurs when $m = -\lambda - 2$ is an integer $\geq 0$. So the answer is the integers $\lambda \leq -2$.
2. $e$ sends each $v_i$ to $(\lambda - i + 1)v_{i-1}$. So the kernel is spanned by $v_0$ and the $v_i$ with $i \geq 1$ and $i = \lambda + 1$. Its dimension is $2$ if $\lambda$ is an integer $\geq 0$, and $1$ otherwise.
3. $\lambda(h_{\alpha_1}) = 2$ and $\lambda(h_{\alpha_2}) = 0$. The vectors are $E_{21}^3v_\lambda$ with the weight $2\varepsilon_1 - 3\alpha_1 = -\varepsilon_1 + 3\varepsilon_2$, and $E_{32}v_\lambda$ with the weight $2\varepsilon_1 - \varepsilon_2 + \varepsilon_3$.
:::

::: answer chk:hwm-limits
1. The condition is that $(\lambda + \rho)(h) = \lambda + 1$ is an integer $\geq 1$. So $\lambda$ is an integer $m \geq 0$, and the step gives $-m - 2$. These are the reducible modules $M(m)$ and their submodules.
2. $(\lambda + \rho)(h_{\alpha_i}) = \tfrac12$ is not an integer for $i = 1, 2$. For $\beta = \alpha_1 + \alpha_2$ we have $h_\beta = h_{\alpha_1} + h_{\alpha_2}$ and $(\lambda + \rho)(h_\beta) = 1$. So the step for $\beta$ leads to $\lambda - \alpha_1 - \alpha_2$. No simple root gives a step here.
3. No. Let $h \in H$ with $h \neq 0$. If $hu = cu$ with a number $c$, then $(h - c)u = 0$, and $u = 0$ by @cor:pbw-domain. So $U(\mathfrak{g})$ has no weights, and it is not the sum of its weight spaces.
:::

## Exercises

::: solution exr:hwm-triangles
1. $\varepsilon_1$, $\varepsilon_2 = \varepsilon_1 - \alpha_1$ and $\varepsilon_3 = \varepsilon_1 - \alpha_1 - \alpha_2$. For the dual: $-\varepsilon_3$, $-\varepsilon_2 = -\varepsilon_3 - \alpha_2$ and $-\varepsilon_1 = -\varepsilon_3 - \alpha_1 - \alpha_2$.
2. $h_{\alpha_1} = \operatorname{diag}(1, -1, 0)$ and $h_{\alpha_2} = \operatorname{diag}(0, 1, -1)$. So $\varepsilon_1, \varepsilon_2, \varepsilon_3$ give $(1, 0)$, $(-1, 1)$ and $(0, -1)$. The weights $-\varepsilon_3, -\varepsilon_2, -\varepsilon_1$ give $(0, 1)$, $(1, -1)$ and $(-1, 0)$.
3. $(E_{ij}e_2^*)(v) = -e_2^*(v_je_i)$, which is $-v_j$ for $i = 2$ and $0$ otherwise. So $E_{12}$, $E_{13}$, $E_{31}$ and $E_{32}$ kill $e_2^*$. The other two give $E_{21}e_2^* = -e_1^*$ and $E_{23}e_2^* = -e_3^*$.
:::

::: solution exr:hwm-partition
1. The root $\alpha_1 + \alpha_2$ occurs $c$ times, and $\alpha_1$ and $\alpha_2$ occur $2 - c$ times each, for $c = 0, 1, 2$.
2. There are three: $\alpha_1 + 2\alpha_2$ once; $\alpha_1 + \alpha_2$ and $\alpha_2$ once each; $\alpha_1$ once and $\alpha_2$ twice.
3. The simple roots are positive roots. So the coefficients of $\gamma$ give a family for $\gamma$, and $p(\gamma) \geq 1$. In a family for $k\alpha_i$ no positive root can occur that has a positive coefficient at another simple root. The only positive root without such a coefficient is $\alpha_i$, because no other positive multiple of $\alpha_i$ is a root. So $\alpha_i$ occurs $k$ times, and this is the only family.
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
3. The module $M(0)$ of $\mathfrak{sl}_2$ has the submodule $N \cong M(-2)$ and is not irreducible.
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
1. Let $w \in N$ and $u' \in U(\mathfrak{g})$. Then $\xi(uu'w) = 0$ for all $u$, so $u'w \in N$. So $N$ is a submodule. Since $\xi(1 \cdot v) = 1$, $v \notin N$ and $N \neq V$. Let $W \neq V$ be a submodule and $w \in W$. If $\xi(w) \neq 0$, then the component of $w$ in $V_\lambda = \mathbb{C}v$ is a nonzero multiple of $v$. By @lem:hwm-weights it is in $W$, and then $W = V$, a contradiction. So $\xi = 0$ on $W$. For $w \in W$ and $u \in U(\mathfrak{g})$ we have $uw \in W$ and $\xi(uw) = 0$. So $W \subseteq N$.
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
