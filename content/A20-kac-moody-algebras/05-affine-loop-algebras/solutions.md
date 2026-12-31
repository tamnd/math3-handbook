---
title: Solutions
---

## Check yourself

::: answer chk:afla-opening

1. With $e_0 = tf$ and $e_1 = e$: $[e_0, e_1] = t[f, e] = -th$. Then $[e_0, -th] = -t^2[f, h] = -2t^2 f$, and $[e_0, -2t^2 f] = -2t^3[f, f] = 0$. The last bracket is the relation $(\operatorname{ad} e_0)^{1 - a_{01}} e_1 = 0$ with $a_{01} = -2$.
2. $[h_2, h_{-2}] = 2 \cdot 2\,K = 4K$, and $[e_{-1}, f_1] = h_0 + (-1)K = h_0 - K$.
:::

::: answer chk:afla-extensions

1. The cyclic sum of $\mu([[x, y], z])$ is $\mu$ of the cyclic sum of $[[x, y], z]$, and that is $0$ by the Jacobi identity. Also $\mu([x, x]) = 0$.
2. All brackets are $0$. So every alternating bilinear map is a 2-cocycle, and the only coboundary is $0$. The alternating maps on $\mathbb{C}^3$ form a space of dimension $\binom{3}{2} = 3$, so $\dim H^2(L, \mathbb{C}) = 3$.
:::

::: answer chk:afla-loop

1. By @eq:afla-psi only the pairs $(th, t^{-1}h)$ and $(t^{-2}e, t^2 f)$ count. The value is $1 \cdot \operatorname{tr}(h^2) + (-2)\operatorname{tr}(ef) = 2 - 2 = 0$.
2. For each $x$, $[tx, t^{-1}x] = [x, x] = 0$, and $\psi(tx, t^{-1}x) = (x \mid x) = \operatorname{tr}(x^2)$. The argument works exactly when $\operatorname{tr}(x^2) \ne 0$. For $x \in \mathfrak{sl}_2$ we have $x^2 = -\det(x)\,1$, so $\operatorname{tr}(x^2) = -2\det x$. So the argument works exactly when $\det x \ne 0$. For $x = e$ it fails, since $\operatorname{tr}(e^2) = 0$.
:::

::: answer chk:afla-realization

1. Take $F_0 = E_{13}$, since $\operatorname{tr}(E_{31}E_{13}) = \operatorname{tr}(E_{33}) = 1$. Then $[e_0, f_0] = [E_{31}, E_{13}] + K = E_{33} - E_{11} + K = K - \theta^\vee$, with $\theta^\vee = E_{11} - E_{33}$.
2. If $tx \in \mathfrak{g}'$ and $y \in \dot{\mathfrak{g}}$, then $t^0 y \in \mathfrak{g}'$ and $[t^0 y, tx] = t[y, x]$ has no term in $K$. So $[y, x] \in V_1$, and $V_1$ is an ideal. This uses that $\mathfrak{g}'$ is a subalgebra that contains $t^0\dot{\mathfrak{g}}$. A subspace $I$ need not be stable under brackets. For example $I = \mathbb{C}\,tx$ with $x \ne 0$ gives $\mathbb{C}x$, which is not an ideal of the simple algebra $\dot{\mathfrak{g}}$.
:::

::: answer chk:afla-roots

1. Here $\delta = \alpha_0 + \alpha_1 + \alpha_2$, so $-\alpha_1 + 2\delta = 2\alpha_0 + \alpha_1 + 2\alpha_2$. All coefficients are positive, so it is a positive root. It is a root by @prop:afla-roots.
2. For $A_1^{(1)}$ the normalized form has $(\alpha_0 \mid \alpha_0) = (\alpha_1 \mid \alpha_1) = 2$ and $(\alpha_0 \mid \alpha_1) = -2$. So the value is $2 + 2 - 4 = 0$. Indeed $\alpha_0 + \alpha_1 = \delta$ is a root, and by @prop:afla-roots its multiplicity is $\ell = 1$.
:::

::: answer chk:afla-weights

1. The comarks are $(1, 1, 2)$, so $\sum m_i\Lambda_i$ has the level $m_0 + m_1 + 2m_2$. Level $3$ gives the six weights $3\Lambda_0$, $2\Lambda_0 + \Lambda_1$, $\Lambda_0 + 2\Lambda_1$, $3\Lambda_1$, $\Lambda_0 + \Lambda_2$ and $\Lambda_1 + \Lambda_2$.
2. The comarks of $C_2^{(1)}$ are $(1, 1, 1)$, so $h^\vee = 3$. By @prop:afla-weights, $\rho = \dot\rho + 3\Lambda_0$, of level $3$.
:::

::: answer chk:afla-twisted

1. $\sigma(E_{12} + E_{23}) = -E_{23} - E_{12}$ and $\sigma(E_{11} - 2E_{22} + E_{33}) = -E_{33} + 2E_{22} - E_{11}$. Both vectors go to their negatives, so they lie in $\mathfrak{g}_1$.
2. Since $\alpha_1 = \delta - 2\alpha_0$, we get $\alpha_0 + \alpha_1 = -\alpha_0 + \delta$, so $w = -1$ and $n = 1$. The vector $t(E_{21} + E_{32})$ has this weight.
:::

::: answer chk:afla-heisenberg

1. $[h_3, h_{-3}] = 2 \cdot 3\,K = 6K$ and $[h_3, h_{-2}] = 0$.
2. The element $p(t)f$ acts by $p(a)\,f \otimes 1 + p(b)\,1 \otimes f$. Take $p(t) = (t - b)/(a - b)$.
:::

::: answer chk:afla-next

1. Suppose that $V \ne 0$ has finite dimension. Then $2K = [h_1, h_{-1}]$ is a commutator, so its trace on $V$ is $0$. If $K$ acts by $1$, this trace is $2\dim V \ne 0$.
:::

## Exercises

::: solution exr:afla-bracket-sl2
In the basis $e_n, f_n, h_n$ of @sec:afla-opening, $[e_2, f_{-2}] = h_0 + 2K$, $[h_1, e_{-1}] = 2t^0 e$ and $[e_1, e_{-1}] = t^0[e, e] = 0$.
:::

::: solution exr:afla-psi-alternating
On basis vectors, $\psi(t^n y, t^m x) = n\,\delta_{n, -m}(y \mid x) = -m\,\delta_{m, -n}(x \mid y) = -\psi(t^m x, t^n y)$. Both sides are bilinear, so $\psi(b, a) = -\psi(a, b)$ for all $a, b$. For $a = \sum_m t^m x_m$,
$$ \psi(a, a) = \sum_m m\,(x_m \mid x_{-m}) . $$
The terms for $m$ and $-m$ cancel, since the form is symmetric. So $\psi(a, a) = 0$.
:::

::: solution exr:afla-loop-centre
Let $z = \sum_n t^n z_n$ be central in $L\dot{\mathfrak{g}}$. For $x \in \dot{\mathfrak{g}}$, $0 = [x, z] = \sum_n t^n[x, z_n]$. So each $z_n$ is central in $\dot{\mathfrak{g}}$, and $z_n = 0$ because $\dot{\mathfrak{g}}$ is simple. In $\hat L$, $\psi(t^0 x, b) = 0$ for all $b$, since the factor $m$ is $0$. So the same computation shows that a central $z + cK$ has $z = 0$. The element $K$ is central by @eq:afla-hat-bracket. So the centre of $\hat L$ is $\mathbb{C}K$.
:::

::: solution exr:afla-marks-sln
In $\mathfrak{sl}_n$ the highest root is $\theta = \varepsilon_1 - \varepsilon_n = \alpha_1 + \dots + \alpha_{n-1}$. By @prop:gcmx-highest-root the marks are $a_0 = 1$ and $a_i = 1$. The matrix of $A_{n-1}^{(1)}$ is symmetric, so the comarks are the marks, and $h^\vee = \sum_{i=0}^{n-1} a_i^\vee = n$. The coroot of $\varepsilon_1 - \varepsilon_n$ is $\theta^\vee = E_{11} - E_{nn}$, and $\alpha_0^\vee = K - \theta^\vee$ by @thm:afla-realization.
:::

::: solution exr:afla-residue
For $a = t^m x$ and $b = t^n y$, $(\tfrac{da}{dt} \mid b)_t = m\,t^{m+n-1}(x \mid y)$. Its residue is $m\,\delta_{m, -n}(x \mid y)$, which is @eq:afla-psi. Both sides are bilinear, so they agree everywhere.

The form $(\cdot \mid \cdot)_t$ is symmetric. It is invariant, $([a, b] \mid c)_t = (a \mid [b, c])_t$, because the form on $\dot{\mathfrak{g}}$ is invariant. Write $a'$ for $\tfrac{da}{dt}$. The rule $(pq)' = p'q + pq'$ gives $(a \mid b)_t' = (a' \mid b)_t + (a \mid b')_t$ and $[a, b]' = [a', b] + [a, b']$.

*Alternating.* $\psi(a, b) + \psi(b, a) = \operatorname{Res}\,((a \mid b)_t)' = 0$. So $\psi(a, a) = 0$.

*The cocycle identity.* By invariance,
$$ ([a', b] \mid c)_t = (a' \mid [b, c])_t, \qquad ([a, b'] \mid c)_t = (b' \mid [c, a])_t . $$
So $\psi([a, b], c) = \psi(a, [b, c]) + \psi(b, [c, a]) = -\psi([b, c], a) - \psi([c, a], b)$. This is @eq:afla-cocycle.
:::

::: solution exr:afla-derived
Let $\mathfrak{n}$ be the subalgebra generated by the $e_i$ and $f_i$. It contains $\alpha_i^\vee = [e_i, f_i]$. For $i \ge 1$ these span $t^0\dot{\mathfrak{h}}$, and $\alpha_0^\vee = K - \theta^\vee$ then gives $K \in \mathfrak{n}$. So $\mathfrak{n}$ contains $\dot{\mathfrak{h}}$ and the $e_i$, $f_i$ with $i \ge 1$, and by @prop:dynk-serre-hold it contains $t^0\dot{\mathfrak{g}}$.

Now repeat the generation step of the proof of @thm:afla-realization with $\mathfrak{n}$ in place of $\mathfrak{g}'$. That step uses only $t^0\dot{\mathfrak{g}}$, $e_0 = tE_0$ and $f_0 = t^{-1}F_0$, and not $d$. It gives $t^n\dot{\mathfrak{g}} \subseteq \mathfrak{n}$ for all $n$. With $K \in \mathfrak{n}$ we get $\mathfrak{n} = \hat L$.
:::

::: solution exr:afla-witt
*Derivation.* Both sides of the rule vanish when $K$ is involved. For $a = t^p x$ and $b = t^q y$,
$$ D_n[a, b] = (p + q)\,t^{p+q+n}[x, y] , $$
since $D_n(K) = 0$. On the other side,
$$ [D_n a, b] + [a, D_n b] = (p + q)\,t^{p+q+n}[x, y] + \big(p(p + n) + qp\big)\,\delta_{p+q+n, 0}\,(x \mid y)\,K . $$
The coefficient of $K$ is $p(p + q + n)\,\delta_{p+q+n, 0} = 0$. So $D_n$ is a derivation.

*Brackets.* On $t^p x$,
$$ [D_m, D_n](t^p x) = p(p + n)\,t^{p+m+n}x - p(p + m)\,t^{p+m+n}x = (n - m)\,p\,t^{p+m+n}x , $$
which is $(n - m)D_{m+n}(t^p x)$. Both sides vanish on $K$. `TestWitt` checks both claims on $\mathfrak{sl}_2$ for $|m|, |n|, |p| \le 3$. Note that $D_0$ is the derivation $d$.
:::

::: solution exr:afla-level-count
By @prop:afla-weights, $P_+$ modulo $\mathbb{C}\delta$ consists of the $\sum_i m_i\Lambda_i$ with all $m_i \in \mathbb{Z}_{\ge 0}$. All comarks of $A_{n-1}^{(1)}$ are $1$ (@exr:afla-marks-sln), so the level is $m_0 + \dots + m_{n-1}$. The tuples of $n$ numbers in $\mathbb{Z}_{\ge 0}$ with the sum $k$ correspond to the ways of placing $n - 1$ bars among $k + n - 1$ places. So there are $\binom{k + n - 1}{n - 1}$ of them. For $n = 3$ and $k = 2$ we get the $\binom{4}{2} = 6$ weights $2\Lambda_0$, $2\Lambda_1$, $2\Lambda_2$, $\Lambda_0 + \Lambda_1$, $\Lambda_0 + \Lambda_2$ and $\Lambda_1 + \Lambda_2$. `TestCountLevel` checks the formula.
:::

::: solution exr:afla-scale
In $\hat L_r$ the bracket is $[t^m x, t^n y] = t^{m+n}[x, y] + r\,m\,\delta_{m, -n}(x \mid y)K_r$. The linear map $\varphi$ with $\varphi(t^n x) = t^n x$ and $\varphi(K_r) = K/r$ is bijective. It sends this bracket to $t^{m+n}[x, y] + m\,\delta_{m, -n}(x \mid y)K$, which is the bracket of $\hat L$. Since $K$ is central, $\varphi$ is an isomorphism.

By @eq:afla-finite-form, $[E_0, F_0] = (E_0 \mid F_0)\,\nu^{-1}(-\theta) = -(E_0 \mid F_0)\,\theta^\vee$. So in $\hat L_r$,
$$ [e_0, f_0] = (E_0 \mid F_0)\,(rK_r - \theta^\vee) . $$
The value $(E_0 \mid F_0) = 1$ gives $rK_r - \theta^\vee$. So the canonical central element of $\hat L_r$ is $rK_r$, and $\varphi$ sends it to $K$.
:::

::: solution exr:afla-heisenberg-centre
The bracket of $\mathfrak{s}$ is $[t^m h, t^n h'] = m\,\delta_{m, -n}(h \mid h')K$. So $t^0\dot{\mathfrak{h}}$ and $K$ are central. Let $z = \sum_n t^n z_n + cK$ be central, with $z_n \in \dot{\mathfrak{h}}$. For $n \ne 0$ and $h \in \dot{\mathfrak{h}}$, $0 = [z, t^{-n}h] = n(z_n \mid h)K$. The form is nondegenerate on $\dot{\mathfrak{h}}$ (@cor:rtsp-form-on-h), so $z_n = 0$. Hence the centre is $t^0\dot{\mathfrak{h}} \oplus \mathbb{C}K$.
:::

::: solution exr:afla-highest-dim-one
*$K$ acts by $0$.* The element $K$ is central and $Kv = \lambda(K)v$. Since $v$ generates $V$, $K$ acts on $V$ by $\lambda(K)$. Also $K = \tfrac12[t\theta^\vee, t^{-1}\theta^\vee]$ is a commutator, so its trace on $V$ is $0$. So $\lambda(K)\dim V = 0$, and $\lambda(K) = 0$.

*Each $\lambda(\alpha_i^\vee)$ is $0$.* Fix $i$, and put $\lambda_i = \lambda(\alpha_i^\vee)$. The vectors $e_i$, $f_i$, $\alpha_i^\vee$ satisfy the relations of the standard basis of $\mathfrak{sl}_2$. By induction on $k$,
$$ e_i f_i^{k+1}v = (k + 1)(\lambda_i - k)\,f_i^k v . $$
Since $V$ has finite dimension, there is a least $N \ge 0$ with $f_i^{N+1}v = 0$. Then $f_i^N v \ne 0$, and the formula with $k = N$ gives $\lambda_i = N$. So $\lambda_i \in \mathbb{Z}_{\ge 0}$. By @prop:afla-form, $K = \sum_i a_i^\vee\alpha_i^\vee$ with all $a_i^\vee > 0$. So $0 = \lambda(K) = \sum_i a_i^\vee\lambda_i$ forces all $\lambda_i = 0$. Then $N = 0$, that is, $f_i v = 0$.

*Conclusion.* The line $\mathbb{C}v$ is stable under $\mathfrak{h}$ and all $e_i$, $f_i$. These generate $\hat{\mathfrak{g}}$ (@thm:afla-realization), so $\mathbb{C}v$ is a submodule. As $v$ generates $V$, $V = \mathbb{C}v$.
:::

::: solution exr:afla-window
`TestWindowH2` computes these spaces with exact rational arithmetic. For $s = 0$ the quotient has dimension $1$, and for $s \ne 0$ it is $0$. This agrees with @thm:afla-cohomology: the class of $\psi$ lives in total degree $0$. In the program's window, the cocycles of total degree $0$ form a space of dimension $4$ and the coboundaries one of dimension $3$. For each $s \ne 0$ both spaces have dimension $3$.
:::

::: solution exr:afla-polynomial
Repeat the proof of @thm:afla-cohomology with all degrees in $\mathbb{Z}_{\ge 0}$. Steps 1 to 4 apply without change, since $t^0\dot{\mathfrak{g}} \subseteq \dot{\mathfrak{g}}[t]$. They give a linear $\mu_0$ such that $\omega' = \omega + \mu_0 \circ [\cdot, \cdot]$ has
$$ \omega'(t^m y, t^n y') = c(m, n)\,(y \mid y') \qquad (m, n \ge 0) , $$
with $c(0, n) = 0$ and $c(n, m) = -c(m, n)$. The identity @eq:afla-degrees holds for $m, n, p \ge 0$.

Fix $s \ge 0$ and put $\varphi(k) = c(s - k, k)$ for $0 \le k \le s$. Then $\varphi(0) = \varphi(s) = 0$, and $\varphi(m) + \varphi(n) + \varphi(p) = 0$ whenever $m, n, p \ge 0$ and $m + n + p = s$. With $p = 0$ we get $\varphi(s - m) = -\varphi(m)$. So $\varphi(m) + \varphi(n) = \varphi(m + n)$ when $m + n \le s$. By induction $\varphi(k) = k\varphi(1)$ for $0 \le k \le s$. If $s \ge 1$, then $0 = \varphi(s) = s\varphi(1)$, so $\varphi = 0$. If $s = 0$, then $c(0, 0) = 0$. So $\omega' = 0$, and $\omega = (-\mu_0) \circ [\cdot, \cdot]$ is a coboundary.

Here the degree $s = 0$ has only the pair $(0, 0)$, so there is no room for $\psi$. By @prop:afla-extensions, each central extension is equivalent to $\dot{\mathfrak{g}}[t] \oplus_0 Z$, which is the direct sum of Lie algebras.
:::

::: solution exr:afla-same-point
On $V(a) \otimes V(a)$ the element $t^n x$ acts by $a^n(x \otimes 1 + 1 \otimes x)$, and $K$ by $0$. So a subspace is an $\hat L$-submodule exactly when it is a $\dot{\mathfrak{g}}$-submodule of $V \otimes V$. The symmetric tensors $\operatorname{Sym}^2 V$ and the alternating tensors $\Lambda^2 V$ are $\dot{\mathfrak{g}}$-submodules. Both are nonzero when $\dim V \ge 2$, and $V \otimes V$ is their direct sum. So $V(a) \otimes V(a)$ is reducible.

For $\mathfrak{sl}_2$, the same argument shows that $V(a) \otimes W(a)$ is irreducible exactly when $V \otimes W$ is irreducible over $\mathfrak{sl}_2$. Let $V$, $W$ have the highest weights $m, n \ge 1$, with weight vectors $v_m, v_{m-2}, \dots$ and $w_n, w_{n-2}, \dots$. The weight $m + n$ of $V \otimes W$ has multiplicity $1$, and the weight $m + n - 2$ has the two vectors $v_{m-2} \otimes w_n$ and $v_m \otimes w_{n-2}$. An irreducible module of the highest weight $m + n$ has all multiplicities $1$. So $V \otimes W$ is reducible.
:::

::: solution exr:afla-inner
*The map.* We have $\mathfrak{g}_0 = \mathbb{C}h$ and $\mathfrak{g}_1 = \mathbb{C}e \oplus \mathbb{C}f$. As $n$ runs over the odd numbers, $(n + 1)/2$ and $(n - 1)/2$ run over $\mathbb{Z}$. So $\Phi$ is a linear bijection.

*Brackets.* For odd $m, n$ and $2k$,
$$ [\Phi(t^m e), \Phi(t^n f)] = t^{(m+n)/2}h = \Phi(t^{m+n}h), \qquad [\Phi(t^{2k}h), \Phi(t^n e)] = 2t^{k+(n+1)/2}e = \Phi(2t^{2k+n}e) . $$
The bracket with $f$ is the same with $-2$, and the brackets $[h, h]$, $[e, e]$, $[f, f]$ give $0$ on both sides. So $\Phi$ is a homomorphism.

*Cocycles.* With $\operatorname{tr}(ef) = 1$ and $\operatorname{tr}(h^2) = 2$,
$$ \psi(\Phi(t^m e), \Phi(t^n f)) = \tfrac{m+1}{2}\,\delta_{m+n, 0} = \tfrac12 m\,\delta_{m+n, 0} + \mu(t^{m+n}h) . $$
For the pair $t^{2k}h$, $t^{2j}h$ both sides are $2k\,\delta_{k+j, 0}$, since $\mu$ of $[h, h] = 0$ is $0$. For the other pairs of basis vectors both sides are $0$, since $\mu(t^j e) = \mu(t^j f) = 0$. So the identity holds.

*Conclusion.* Let $K'$ be the central element for $\tfrac12\psi$, and put $\hat\Phi(a + cK') = \Phi(a) + (\mu(a) + c)K$. Then
$$ \hat\Phi([a, b] + \tfrac12\psi(a, b)K') = \Phi([a, b]) + \psi(\Phi a, \Phi b)K = [\hat\Phi a, \hat\Phi b] . $$
On $\Phi(t^n x)$ the element $2d - \tfrac12 h$ acts by $n$: for $x = e$ the degree is $(n + 1)/2$ and $[h, e] = 2e$, for $x = f$ it is $(n - 1)/2$ and $[h, f] = -2f$, and for $x = h$ it is $n/2$. Also $\mu(d\,a) = 0$, since $d$ kills $t^0 h$. So $d \mapsto 2d - \tfrac12 h$ extends $\hat\Phi$ to an isomorphism onto $\hat{\mathfrak{g}}$ for $\mathfrak{sl}_2$, which realizes $A_1^{(1)}$ by @thm:afla-realization. `TestInnerTwist` checks the homomorphism and the cocycle identity.
:::

::: solution exr:afla-lean
One way to state the bracket, which we did not compile, is the following.

```text
example (R L : Type*) [CommRing R] [LieRing L] [LieAlgebra R L]
    (m n : ℤ) (x y : L) :
    ⁅(AddMonoidAlgebra.single m (1 : R) ⊗ₜ[R] x : LieAlgebra.loopAlgebra R ℤ L),
      AddMonoidAlgebra.single n (1 : R) ⊗ₜ[R] y⁆ =
      AddMonoidAlgebra.single (m + n) (1 : R) ⊗ₜ[R] ⁅x, y⁆ := by
  rw [LieAlgebra.ExtendScalars.bracket_tmul, AddMonoidAlgebra.single_mul_single, one_mul]
```

The lemma `LieAlgebra.ExtendScalars.bracket_tmul` says that $[s \otimes x, s' \otimes y] = ss' \otimes [x, y]$, and Mathlib proves it by `rfl`. Here $t^m$ is `AddMonoidAlgebra.single m 1`. The construction `LieAlgebra.LoopAlgebra.twoCocycleOfBilinear` takes a bilinear form `Φ` on `L` with two hypotheses: `Φ.lieInvariant L`, that `Φ` is invariant, and `Φ.IsSymm`, that it is symmetric.
:::
