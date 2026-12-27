---
title: Modules over a bialgebra
---

Let $A$ be an algebra over a field $K$ and let $V$ and $W$ be left $A$-modules. The space $V \otimes W$ is a module over $A \otimes A$, since each factor of $A$ can act on its own factor. To make it a module over $A$ we need a way to send $a \in A$ to $A \otimes A$, as in @fig:rphf-coproduct. Which maps $\Delta \colon A \to A \otimes A$ are allowed?

## The coproduct gives the tensor product

Write $\mathsf{Mod}_A$ for the category of all left $A$-modules, and $\omega \colon \mathsf{Mod}_A \to \mathsf{Vect}_K$ for the forgetful functor. We ask for monoidal structures on $\mathsf{Mod}_A$ for which $\omega$ is a strict monoidal functor. This means that the space of $V \otimes W$ is the usual tensor product, the space of the unit is $K$, and the maps $\alpha$, $\lambda$ and $\rho$ are those of vector spaces.

::: theorem thm:rphf-bialgebra (Tensor products of modules are coproducts)
Let $A$ be an algebra over $K$. The monoidal structures on $\mathsf{Mod}_A$ for which $\omega$ is strict monoidal correspond one to one to the pairs $(\Delta, \varepsilon)$ that make $A$ a [[bialgebra]]. The structure of $(\Delta, \varepsilon)$ is
$$ a (v \otimes w) = \sum a_1 v \otimes a_2 w , \qquad a \cdot 1_K = \varepsilon(a) . $$ {#eq:rphf-tensor-action}
:::

::: proof
*From a bialgebra to a monoidal category.* Since $\Delta$ and $\varepsilon$ are homomorphisms of algebras, @eq:rphf-tensor-action defines modules $V \otimes W$ and $K$. If $f$ and $g$ are maps of modules, then so is $f \otimes g$. On $(U \otimes V) \otimes W$ an element $a$ acts by $(\Delta \otimes 1) \Delta(a)$, and on $U \otimes (V \otimes W)$ by $(1 \otimes \Delta) \Delta(a)$. These are equal, so $\alpha$ is a map of modules. On $K \otimes V$ it acts by $1 \otimes v \mapsto \sum \varepsilon(a_1) \otimes a_2 v = 1 \otimes av$, so $\lambda$ is a map of modules, and $\rho$ is similar. The coherence laws hold since they hold for vector spaces.

*From a monoidal category to a bialgebra.* The algebra $A$ is a left module over itself. So $A \otimes A$ is a module, and we define $\Delta(a) = a (1 \otimes 1)$. We define $\varepsilon(a)$ as the number $a \cdot 1_K$.

Let $v \in V$ and $w \in W$. The maps $r_v \colon A \to V$, $b \mapsto bv$, and $r_w \colon A \to W$, $b \mapsto bw$, are maps of modules. Since $\otimes$ is a functor on $\mathsf{Mod}_A$, the map $r_v \otimes r_w \colon A \otimes A \to V \otimes W$ is one too. It sends $1 \otimes 1$ to $v \otimes w$. So
$$ a (v \otimes w) = (r_v \otimes r_w)(a (1 \otimes 1)) = (r_v \otimes r_w)(\Delta(a)) = \sum a_1 v \otimes a_2 w . $$
This is @eq:rphf-tensor-action, and it shows that $\Delta$ determines the structure.

It remains to check the axioms. For $a, b \in A$ the first equation of @eq:rphf-tensor-action for the module $A \otimes A$ gives $\Delta(ab) = a (b (1 \otimes 1)) = a \Delta(b) = \Delta(a) \Delta(b)$. Also $\Delta(1) = 1 \otimes 1$. The action on $K$ is a homomorphism $\varepsilon \colon A \to K$. Now apply $a$ to $1 \otimes 1 \otimes 1$ with the two bracketings of $A \otimes A \otimes A$. The map $\alpha$ is one of modules, so $(\Delta \otimes 1) \Delta(a) = (1 \otimes \Delta) \Delta(a)$. The map $\lambda \colon K \otimes A \to A$ sends $a (1 \otimes 1) = \sum \varepsilon(a_1) \otimes a_2$ to $\sum \varepsilon(a_1) a_2$, and also to $a \lambda(1 \otimes 1) = a$. The map $\rho$ gives the other counit law.
:::

We need one step of the proof again for braidings: a natural construction on modules is determined by what it does to $1 \in A$.

::: figure fig:rphf-coproduct {fig=f14-rphf-coproduct width=0.95}
The action on a tensor product. The strand of $a$ splits at $\Delta$, and one part acts on $V$ and the other one on $W$. For the second part to reach $W$ it must pass the strand of $V$. This is the flip of vector spaces. Right: for $\Delta(g) = g \otimes g$ the element $g$ acts on both factors.
:::

For $A = K[G]$ the action is $g (v \otimes w) = gv \otimes gw$, the tensor product of representations (@def:rgal-tensor). For the functions $K^G$ on a finite group, a module is a sum of spaces $V_g$ on which the function $f$ acts by the number $f(g)$. Since $\Delta(f)(g, h) = f(gh)$, the product $V_g \otimes W_h$ has the degree $gh$. So $\mathsf{Mod}_{K^G}$ is the category of $G$-graded spaces.

Does the order of the factors matter? The flip $V \otimes W \to W \otimes V$ is a map of modules for all $V$ and $W$ exactly if $\Delta$ is cocommutative, as we see with $1 \otimes 1 \in A \otimes A$. For $K^G$ with $gh \neq hg$ in $G$ even the spaces $V_g \otimes W_h$ and $W_h \otimes V_g$ are not isomorphic if they are not 0, since their degrees are $gh$ and $hg$.

::: example ex:rphf-sweedler-modules (Modules over Sweedler's algebra)
Let $H$ be Sweedler's algebra (@ex:hpfm-sweedler) over a field of characteristic different from 2. It has the relations $g^2 = 1$, $x^2 = 0$ and $gx = -xg$. Let $P$ have the basis $e_0, e_1$ with
$$ g e_0 = e_0 , \qquad g e_1 = -e_1 , \qquad x e_0 = e_1 , \qquad x e_1 = 0 . $$
This is a module, since $xg e_0 = e_1 = -gx e_0$. We have $\Delta(x) = 1 \otimes x + x \otimes g$, so $x$ acts on $P \otimes P$ by
$$ e_0 \otimes e_0 \mapsto e_0 \otimes e_1 + e_1 \otimes e_0 , \qquad e_0 \otimes e_1 \mapsto -e_1 \otimes e_1 , \qquad e_1 \otimes e_0 \mapsto e_1 \otimes e_1 , $$
and $e_1 \otimes e_1 \mapsto 0$. The sign in the second value comes from the $g$ in $x \otimes g$. It is needed: without it $x^2$ would send $e_0 \otimes e_0$ to $2 e_1 \otimes e_1$ and not to 0.

So $P \otimes P$ is the sum of two submodules. One is spanned by $e_0 \otimes e_0$ and $e_0 \otimes e_1 + e_1 \otimes e_0$, and it is isomorphic to $P$. The other one is spanned by $e_0 \otimes e_1$ and $e_1 \otimes e_1$, where $g$ has the eigenvalues $-1$ and $1$. The flip is not a map of modules: if we first apply $x$ to $e_0 \otimes e_1$ and then flip, we get $-e_1 \otimes e_1$, and in the other order $e_1 \otimes e_1$.
:::

## The antipode gives duals

For a representation $V$ of a group the element $g$ acts on $V^*$ by $f \mapsto f \circ g^{-1}$ (@def:rgal-dual). For a Hopf algebra the antipode $S$ replaces the inverse. We use the convention of @pit:rgpv-sides: a [[dual-object|left dual]] $V^*$ has the evaluation $V^* \otimes V \to K$.

::: proposition prop:rphf-dual (Duals of modules)
Let $H$ be a Hopf algebra over $K$, of any dimension, and let $V$ be a left $H$-module of finite dimension.

1. The dual space $V^*$ with $(hf)(v) = f(S(h) v)$ is a left dual of $V$ in $\mathsf{Mod}_H$. The maps $\operatorname{ev}$ and $\operatorname{coev}$ are those of vector spaces.
2. If $S$ is bijective, then the dual space with $(hf)(v) = f(S^{-1}(h) v)$ is a right dual ${}^*V$ of $V$, with $\operatorname{ev}' \colon V \otimes {}^*V \to K$, $v \otimes f \mapsto f(v)$.
3. The isomorphism of vector spaces $V \to V^{**}$ sends $S^2(h) v$ to $h$ applied to the image of $v$.
:::

::: proof
*Part 1.* Since $S$ reverses products, $V^*$ is a module. Let $e_1, \dots, e_n$ be a basis of $V$ and $e^1, \dots, e^n$ the dual basis, so that $\operatorname{coev}(1) = \sum_i e_i \otimes e^i$. The zigzag equations @eq:rgpv-zigzag say that $v = \sum_i e^i(v) e_i$ and $f = \sum_i f(e_i) e^i$, and this holds. So it is enough that both maps are maps of modules. For the evaluation,
$$ \operatorname{ev}(h (f \otimes v)) = \sum (h_1 f)(h_2 v) = f\Bigl( \sum S(h_1) h_2 v \Bigr) = \varepsilon(h) f(v) . $$
For the coevaluation we identify $V \otimes V^*$ with $\operatorname{End}(V)$, where $v \otimes f$ is the map $w \mapsto f(w) v$. Then $\operatorname{coev}(1) = 1_V$. An element $h$ sends $v \otimes f$ to the map $w \mapsto \sum f(S(h_2) w) h_1 v$. So it sends an endomorphism $\varphi$ to $w \mapsto \sum h_1 \varphi(S(h_2) w)$, and $1_V$ to $w \mapsto \sum h_1 S(h_2) w = \varepsilon(h) w$.

*Part 2.* The map $S^{-1}$ reverses products too. Apply it to $\sum S(h_1) h_2 = \varepsilon(h) 1$ and to $\sum h_1 S(h_2) = \varepsilon(h) 1$. This gives
$$ \sum S^{-1}(h_2) h_1 = \varepsilon(h) 1 = \sum h_2 S^{-1}(h_1) . $$ {#eq:rphf-inverse-antipode}
The first equation shows that $\operatorname{ev}'$ is a map of modules, since $\operatorname{ev}'(h (v \otimes f)) = \sum f(S^{-1}(h_2) h_1 v)$. The second one does the same for $\operatorname{coev}' \colon K \to {}^*V \otimes V$, as in part 1.

*Part 3.* Let $\hat{v}$ be the form $f \mapsto f(v)$ on $V^*$. Then $(h \hat{v})(f) = \hat{v}(S(h) f) = (S(h) f)(v) = f(S(S(h)) v)$. So $h \hat{v}$ is the image of $S^2(h) v$.
:::

For a group algebra part 1 is the dual representation of A8, and $S^2 = 1$, so left and right duals agree and $V \cong V^{**}$ by the usual map. In general part 2 needs the inverse of $S$. By @thm:rphf-integrals it exists if $H$ has finite dimension. Part 3 shows what is missing for $V \cong V^{**}$. If a group-like element $u \in H$ satisfies $S^2(h) = u h u^{-1}$ for all $h$, then the map $v \mapsto \widehat{uv}$ repairs it, since $h \widehat{uv} = \widehat{S^2(h) u v} = \widehat{u h v}$. In Taft's algebra $S^2(x) = qx = g x g^{-1}$, so $u = g$ works.

::: check chk:rphf-modules
1. Which module is the unit object of $\mathsf{Mod}_{K[G]}$?
2. Let $K_-$ be the line on which Sweedler's algebra acts by $g = -1$ and $x = 0$. How does $x$ act on $P \otimes K_-$ and on $K_- \otimes P$?
3. The algebra $K[x]$ has the coproducts with $x$ primitive and with $x$ group-like. How does $x$ act on $V \otimes W$ in the two cases?
:::
