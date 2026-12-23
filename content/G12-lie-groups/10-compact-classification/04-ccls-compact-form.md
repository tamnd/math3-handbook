---
title: Isomorphisms and the compact real form
---

The complex Lie algebra $\mathfrak{sl}(2, \mathbb{C})$ is the complexification of $\mathfrak{su}(2)$, and also of $\mathfrak{sl}(2, \mathbb{R})$. The first real algebra belongs to a compact group, the second one does not. Does each semisimple complex Lie algebra come from a compact group? It does. We construct the compact form from the roots, with a map that sends root vectors to negative root vectors. To define this map we need a theorem that turns an isomorphism of root systems into an isomorphism of algebras.

In this section $L$ is a semisimple complex Lie algebra with a maximal toral subalgebra $H$, the root system $\Phi$ and a base $\{\alpha_1, \dots, \alpha_\ell\}$. We choose $e_i \in L_{\alpha_i}$ and $f_i \in L_{-\alpha_i}$ with $[e_i, f_i] = h_i$, where $h_i$ is the [[coroot|coroot]] of $\alpha_i$ (@thm:rtsp-sl2-of-root).

## The isomorphism theorem

A9 states the next theorem and derives it from Serre's theorem, which it does not prove (@thm:dynk-isomorphism). We give a proof that does not use Serre's theorem.

::: theorem thm:ccls-isomorphism (Isomorphism theorem)
Let $L'$ be a second semisimple complex Lie algebra, with $H'$, $\Phi'$, and let $\varphi \colon \Phi \to \Phi'$ be an isomorphism of root systems. Then $\alpha'_i = \varphi(\alpha_i)$ is a base of $\Phi'$. Choose $e'_i$, $f'_i$ and $h'_i$ for it in the same way. Then there is exactly one isomorphism $g \colon L \to L'$ with $g(e_i) = e'_i$ and $g(f_i) = f'_i$ for all $i$. It satisfies $g(h_i) = h'_i$, $g(H) = H'$ and $g(L_\beta) = L'_{\varphi(\beta)}$ for each $\beta \in \Phi$.
:::

::: proof
The plan is this. The pairs $(e_i, e'_i)$ and $(f_i, f'_i)$ generate a subalgebra $D$ of $L \oplus L'$. We show that $D$ is the graph of a map from $L$ to $L'$. This map is $g$.

*Uniqueness and the last statement.* The $e_i$ and $f_i$ generate $L$ (@prop:dynk-serre-hold), so there is at most one $g$. It takes $h_i = [e_i, f_i]$ to $h'_i$. The $h_i$ are a basis of $H$, so $g(H) = H'$. For $x \in L_\beta$ we get $[h'_i, g(x)] = \beta(h_i)g(x)$, and $\beta(h_i) = \varphi(\beta)(h'_i)$ because $\varphi$ keeps these integers. So $g(x) \in L'_{\varphi(\beta)}$, and the root spaces have the dimension $1$.

*Existence for a simple $L$.* Then $\Phi$ is irreducible (@thm:rsys-simple-irreducible), so $\Phi'$ is too, and $L'$ is simple. Let $\theta$ be the highest root of $\Phi$ (@prop:dynk-highest). Then $\theta' = \varphi(\theta)$ is the highest root of $\Phi'$. Let $M = L \oplus L'$, and choose nonzero $x \in L_\theta$ and $x' \in L'_{\theta'}$. In $M$ let
$$ \bar x = (x, x') , \quad \bar e_i = (e_i, e'_i) , \quad \bar f_i = (f_i, f'_i) , \quad \bar h_i = [\bar e_i, \bar f_i] = (h_i, h'_i) , $$
and let $D$ be the subalgebra that the $\bar e_i$ and $\bar f_i$ generate. We first show that $D \ne M$. Let $V$ be the span of all elements
$$ y = \operatorname{ad}\bar f_{i_1} \cdots \operatorname{ad}\bar f_{i_k}\,\bar x , \qquad k \ge 0 . $$
The algebra $D$ maps $V$ to itself. For the $\bar f_i$ this holds by definition. The element $\bar h_j$ multiplies $y$ by $(\theta - \alpha_{i_1} - \dots - \alpha_{i_k})(h_j)$, and the factor is the same in both components. For the $\bar e_j$ we use induction on $k$. We have $[\bar e_j, \bar x] = 0$, because $\theta + \alpha_j$ is not a root. And $[\bar e_j, \bar f_i] = \delta_{ij}\bar h_i$, because $\alpha_j - \alpha_i$ is not a root for $i \ne j$. So $[\bar e_j, [\bar f_i, y]] = \delta_{ij}[\bar h_i, y] + [\bar f_i, [\bar e_j, y]]$ is in $V$ if $[\bar e_j, y]$ is.

For $k \ge 1$ let $\beta = \theta - \alpha_{i_1} - \dots - \alpha_{i_k} \ne \theta$. If $\beta$ is a root, then $y$ lies in $L_\beta \oplus L'_{\varphi(\beta)}$. If $\beta = 0$, then $y$ lies in $H \oplus H'$. In all other cases $y = 0$. So $V$ meets the plane $L_\theta \oplus L'_{\theta'}$ only in the line of $\bar x$, and $V \ne M$. If $D$ were $M$, then $V$ would be an ideal of $M$. The ideals of $M$ are $0$, $L$, $L'$ and $M$ (@cor:kill-ideals). But $V \ne M$ contains $\bar x$, which is in neither $L$ nor $L'$. So $D \ne M$.

The projections of $D$ to $L$ and to $L'$ are onto, because the images contain generators. Let $y \in D \cap L$ and $z \in L$. There is a pair $(z, z') \in D$, and $[(z, z'), y] = [z, y]$. So $D \cap L$ is an ideal of $L$. If it were $L$, then $D$ would contain $L$ and, as it projects onto $L'$, all of $M$. So $D \cap L = 0$, and in the same way $D \cap L' = 0$. So $D$ is the graph of a bijective linear map $g \colon L \to L'$. As $D$ is a subalgebra, $g$ is an isomorphism of Lie algebras.

*Existence in general.* Let $\Phi_1, \dots, \Phi_m$ be the irreducible parts of $\Phi$ (@prop:rsys-decomposition), and let $L_j$ be the span of all $h_\beta$ and $L_\beta$ with $\beta \in \Phi_j$. Let $\beta$ and $\gamma$ be in different parts. Then $\gamma(h_\beta) = 0$. Also $\beta + \gamma$ is not $0$ and not a root, because it is orthogonal to neither $\beta$ nor $\gamma$, and a root lies in one part only. So $[L_j, L_k] = 0$ for $j \ne k$. If $\beta$ and $\gamma$ are in $\Phi_j$ and $\beta + \gamma$ is a root, then this root is in the span of $\Phi_j$, and so in $\Phi_j$. So each $L_j$ is a subalgebra, and $L$ is the direct sum of the ideals $L_j$. Each $L_j$ is semisimple with the irreducible root system $\Phi_j$, so it is simple. The map $\varphi$ takes the parts of $\Phi$ to the parts of $\Phi'$. We get $g$ from the isomorphisms of the simple parts.
:::

## The compact form

::: definition def:ccls-compact-form (Compact real form)
Let $L$ be a complex Lie algebra of finite dimension. A **compact real form** of $L$ is a [[real-form|real form]] of $L$ that is a compact Lie algebra (@def:lhaa-compact-algebra).
:::

So $\mathfrak{su}(n)$ is a compact real form of $\mathfrak{sl}(n, \mathbb{C})$. In it the map $\sigma X = -X^*$ is the identity. On $\mathfrak{sl}(n, \mathbb{C})$ this map is conjugate-linear, it is an automorphism of the real Lie algebra, and it takes the root vector $E_{jk}$ to $-E_{kj}$. We look for such a map in general.

::: theorem thm:ccls-compact-form (The compact real form)
Let $L$ be a semisimple complex Lie algebra with $H$, $\Phi$ and $e_i, f_i, h_i$ as above, and with the Killing form $\kappa$.

1. There is exactly one conjugate-linear map $\sigma \colon L \to L$ with $\sigma[x, y] = [\sigma x, \sigma y]$ for all $x, y$ and
$$ \sigma(e_i) = -f_i , \qquad \sigma(f_i) = -e_i \qquad \text{for } i = 1, \dots, \ell . $$ {#eq:ccls-sigma}
   It satisfies $\sigma^2 = 1$, $\sigma(h_i) = -h_i$ and $\sigma(L_\beta) = L_{-\beta}$ for $\beta \in \Phi$.
2. $(x, y) \mapsto -\kappa(x, \sigma y)$ is a positive definite Hermitian form on $L$.
3. $\mathfrak{u} = \{x \in L : \sigma x = x\}$ is a compact real form of $L$, and its Killing form is negative definite. The real span $\mathfrak{t}$ of $ih_1, \dots, ih_\ell$ is a maximal abelian subalgebra of $\mathfrak{u}$, and $\mathfrak{t} \oplus i\mathfrak{t} = H$.
:::

::: proof
The plan is this. Part 1 is the isomorphism theorem for $L$ and its complex conjugate. In part 2 we check the sign on $H$ and on the $e_i$, and carry it to all root spaces by automorphisms that commute with $\sigma$. Part 3 follows.

*Part 1.* Let $\overline L$ be the real Lie algebra $L$ with the new multiplication by scalars $c \cdot x = \bar cx$. It is a semisimple complex Lie algebra with the maximal toral subalgebra $H$. For $x \in L_\beta$ and $h \in H$ we have $[h, x] = \beta(h)x = \overline{\beta(h)} \cdot x$. So the roots of $\overline L$ are the functions $\bar\beta$ with the values $\overline{\beta(h)}$, with the same root spaces and the same coroots. Here $\bar\beta(h_\gamma) = \beta(h_\gamma)$, because this is an integer. So $\beta \mapsto -\bar\beta$ is an isomorphism from $\Phi$ to the root system of $\overline L$. For the root $-\bar\alpha_i$ we can choose the root vectors $e'_i = -f_i$ and $f'_i = -e_i$, because $[e'_i, f'_i] = [f_i, e_i] = -h_i$ is its coroot. By @thm:ccls-isomorphism there is exactly one isomorphism $L \to \overline L$ with $e_i \mapsto -f_i$ and $f_i \mapsto -e_i$. This is $\sigma$. It takes $h_i$ to $-h_i$ and $L_\beta$ to $L_{-\beta}$. The map $\sigma^2$ is a complex linear automorphism that fixes all $e_i$ and $f_i$, and these generate $L$. So $\sigma^2 = 1$.

*Part 2.* As $\operatorname{ad}(\sigma x) = \sigma\operatorname{ad}(x)\sigma^{-1}$ and $\sigma$ is conjugate-linear, $\kappa(\sigma x, \sigma y) = \overline{\kappa(x, y)}$. So $(x, y) = -\kappa(x, \sigma y)$ is Hermitian. The spaces $H$ and $L_\beta$ with $\beta \in \Phi$ are orthogonal to each other in this form, by $\sigma(L_\beta) = L_{-\beta}$ and @prop:rtsp-orthogonality. So we can check each of them.

For $x \in H$ and $\beta \in \Phi$ we have $\beta(\sigma x) = -\overline{\beta(x)}$, because $\beta(h_i)$ is real. By @prop:rtsp-form-sum we have $-\kappa(x, \sigma x) = \sum_{\beta \in \Phi}|\beta(x)|^2$, which is positive for $x \ne 0$, because the roots span $H^*$. For the root vector $e_i$ we get $-\kappa(e_i, \sigma e_i) = \kappa(e_i, f_i) = \tfrac{1}{2}\kappa([h_i, e_i], f_i) = \tfrac{1}{2}\kappa(h_i, [e_i, f_i]) = \tfrac{1}{2}\kappa(h_i, h_i) > 0$.

Now let $\tau_i = \exp(\operatorname{ad}e_i)\exp(-\operatorname{ad}f_i)\exp(\operatorname{ad}e_i)$. This is an automorphism of $L$. On the span of $e_i, h_i, f_i$, which is a copy of $\mathfrak{sl}(2, \mathbb{C})$, it is the conjugation with the matrix
$$ \begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix}\begin{pmatrix} 1 & 0 \\ -1 & 1 \end{pmatrix}\begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix} = \begin{pmatrix} 0 & 1 \\ -1 & 0 \end{pmatrix} . $$
So $\tau_ie_i = -f_i$, $\tau_if_i = -e_i$ and $\tau_ih_i = -h_i$. If $h \in H$ has $\alpha_i(h) = 0$, then $h$ commutes with $e_i$ and $f_i$, and $\tau_ih = h$. So $\tau_i$ acts on $H$ as the reflection of $\alpha_i$, and $\tau_i(L_\beta) = L_{s_i\beta}$. From $\tau_i = \tau_i\tau_i\tau_i^{-1}$ we get the first equation in
$$ \tau_i = \exp(-\operatorname{ad}f_i)\exp(\operatorname{ad}e_i)\exp(-\operatorname{ad}f_i) = \sigma\tau_i\sigma^{-1} , $$
and the second one is @eq:ccls-sigma. So $\tau_i$ commutes with $\sigma$. It keeps $\kappa$, so it keeps the form $(x, y)$. Each root is $w\alpha_i$ with a product $w$ of reflections $s_j$ (@thm:wgrp-generated). So a product of maps $\tau_j$ takes $L_{\alpha_i}$ onto $L_\beta$, and the form is positive on $L_\beta$ too.

*Part 3.* Since $\sigma$ is conjugate-linear with $\sigma^2 = 1$, each $x$ is the sum of $\tfrac{1}{2}(x + \sigma x) \in \mathfrak{u}$ and $\tfrac{1}{2}(x - \sigma x) \in i\mathfrak{u}$. So $\mathfrak{u}$ is a real form, and its Killing form is the restriction of $\kappa$. For $x \ne 0$ in $\mathfrak{u}$ we have $\kappa(x, x) = \kappa(x, \sigma x) < 0$. So $-\kappa$ is an invariant scalar product, and $\mathfrak{u}$ is a compact Lie algebra. Next, $\sigma(ih_i) = -i\sigma(h_i) = ih_i$, so $\mathfrak{t} \subseteq \mathfrak{u}$ and $\mathfrak{t} \oplus i\mathfrak{t} = H$. An element of $\mathfrak{u}$ that commutes with $\mathfrak{t}$ is in $C_L(H) = H$ (@thm:rtsp-centralizer), and $H \cap \mathfrak{u} = \mathfrak{t}$.
:::

The case $\mathfrak{sl}(3, \mathbb{C})$ is in @fig:ccls-compact-form.

::: figure fig:ccls-compact-form {fig=g12-ccls-compact-form width=0.9}
The map $\sigma$ on the roots of $\mathfrak{sl}(3, \mathbb{C})$. It exchanges the root spaces of $\beta$ and $-\beta$. For each pair the compact form contains a real plane, spanned by $x_\beta + \sigma x_\beta$ and $i(x_\beta - \sigma x_\beta)$. The three planes and the plane $\mathfrak{t}$ give $\dim\mathfrak{su}(3) = 8$.
:::

::: corollary cor:ccls-compact-group (A compact group for each algebra)
Each semisimple complex Lie algebra $L$ is isomorphic to $\mathfrak{g}_{\mathbb{C}}$ for a compact simply connected Lie group $G$. The roots of $G$ with respect to the torus with the Lie algebra $\mathfrak{t}$ are the roots of $L$ with respect to $H$.
:::

::: proof
By @thm:lhaa-compact-algebra there is a compact Lie group with the Lie algebra $\mathfrak{u}$, which has the center $0$. Its identity component has a compact universal covering group $G$ (@thm:ccls-weyl-finite). The roots agree by @prop:mtor-roots-a9.
:::

::: example ex:ccls-sl3 (The form on $\mathfrak{sl}(3, \mathbb{C})$)
Take $e_1 = E_{12}$, $e_2 = E_{23}$, $f_1 = E_{21}$ and $f_2 = E_{32}$. The map $x \mapsto -x^*$ satisfies @eq:ccls-sigma, so it is $\sigma$, and $\mathfrak{u} = \mathfrak{su}(3)$. For the third positive root, $E_{13} = [e_1, e_2]$ and $\sigma E_{13} = [f_1, f_2] = E_{21}E_{32} - E_{32}E_{21} = -E_{31}$. The Killing form is $\kappa(x, y) = 6\operatorname{tr}(xy)$ (@prop:kill-sl-n). So $-\kappa(E_{13}, \sigma E_{13}) = 6\operatorname{tr}(E_{13}E_{31}) = 6 > 0$.
:::

::: pitfall pit:ccls-signs (The signs matter)
There is also a conjugate-linear automorphism with $e_i \mapsto f_i$ and $f_i \mapsto e_i$. For $\mathfrak{sl}(2, \mathbb{C})$ its fixed algebra has the basis $e + f$, $i(e - f)$ and $ih$. Here $\operatorname{tr}\big((e + f)^2\big) = 2 > 0$, so the Killing form is not negative definite. This real form is isomorphic to $\mathfrak{sl}(2, \mathbb{R})$ and not to $\mathfrak{su}(2)$.
:::

The form $\mathfrak{u}$ depends on the choice of $H$ and of the $e_i$. Chapter 11 proves that two compact real forms of $L$ always differ by an inner automorphism of $L$. We do not need this here.

::: check chk:ccls-compact-form
1. In the proof of @thm:ccls-isomorphism, where do we use that $L$ is simple?
2. Give a basis of the compact real form of $\mathfrak{sl}(2, \mathbb{C})$ in terms of $e, f, h$.
3. What is $\dim_{\mathbb{R}}\mathfrak{u}$ if $L$ has the type $G_2$?
:::
