---
title: The adjoint
---

For a bounded operator $T$ on $\mathcal{H}$ the adjoint is the operator with $\langle T^* y, x \rangle = \langle y, T x \rangle$ for all $x, y$ (@def:sptr-hilbert-adjoint). For an operator with a domain we keep the formula and ask for which $y$ it makes sense.

::: definition def:sadj-adjoint (The adjoint of a densely defined operator)
Let $A$ be an operator in $\mathcal{H}$ whose domain $D(A)$ is dense. Let $D(A^*)$ be the set of the $y \in \mathcal{H}$ for which there is a $z \in \mathcal{H}$ with
$$ \langle y, A x \rangle = \langle z, x \rangle \quad \text{for all } x \in D(A) , $$ {#eq:sadj-adjoint}
and put $A^* y = z$. The operator $A^*$ with the domain $D(A^*)$ is the **adjoint of a densely defined operator** $A$, or the adjoint of $A$.
:::

The vector $z$ is unique, because a vector orthogonal to the dense set $D(A)$ is $0$. This is the reason for asking that $D(A)$ be dense. Uniqueness makes $A^*$ a linear operator. By the theorem of Riesz and Fréchet (@thm:hilb-riesz-frechet), $y \in D(A^*)$ if and only if $|\langle y, A x \rangle| \le C \lVert x \rVert$ for some $C$ and all $x \in D(A)$. If $A$ is bounded and $D(A) = \mathcal{H}$, the definition gives the adjoint of @def:sptr-hilbert-adjoint, with $D(A^*) = \mathcal{H}$.

Two rules follow at once from @eq:sadj-adjoint. If $A \subset B$ and $D(A)$ is dense, then $B^* \subset A^*$: a larger operator gives more conditions in @eq:sadj-adjoint, so fewer $y$ satisfy them. And $(\lambda A)^* = \bar\lambda A^*$ for $\lambda \ne 0$.

::: example ex:sadj-multiplication-adjoint (A multiplication operator)
Let $(X, \mu)$ be a $\sigma$-finite measure space and $g$ a measurable function on $X$. Let $M_g f = g f$ on $D(M_g) = \{ f \in L^2(\mu) : g f \in L^2(\mu) \}$, which is dense by @prop:ubd-multiplication-dense. Then $M_g^* = M_{\bar g}$, with the same domain. The inclusion $M_{\bar g} \subset M_g^*$ is the identity $\int \overline{\bar g h} \, f \, d\mu = \int \bar h \, g f \, d\mu$; the other inclusion is @exr:sadj-multiplication-adjoint. In particular $M_g^* = M_g$ when $g$ is real.
:::

## Weak derivatives

For differential operators we need a fact about functions whose integral against all $m$th derivatives of test functions vanishes.

::: lemma lem:sadj-weak-derivative (Functions with vanishing weak derivative)
Let $(a, b)$ be a bounded interval, $m \in \{1, 2\}$, and $g \in L^2(a, b)$ with $\int_a^b \bar g \, \varphi^{(m)} \, dx = 0$ for all $\varphi \in C_c^\infty(a, b)$. Then $g$ is almost everywhere equal to a polynomial of degree less than $m$.
:::

::: proof
The map $\psi \mapsto \big( \int_a^b x^k \psi \, dx \big)_{k < m}$ from $C_c^\infty(a, b)$ to $\mathbb{C}^m$ is onto. Otherwise there would be a nonzero polynomial $p$ of degree less than $m$ with $\int_a^b \bar p \, \psi = 0$ for all $\psi \in C_c^\infty(a, b)$, and since $C_c^\infty(a, b)$ is dense in $L^2(a, b)$, $p = 0$. Choose $\psi_0, \dots, \psi_{m-1} \in C_c^\infty(a, b)$ with $\int x^k \psi_j = \delta_{jk}$.

Let $\psi \in C_c^\infty(a, b)$ and $\chi = \psi - \sum_{j < m} \big( \int x^j \psi \big) \psi_j$. Then $\int x^k \chi = 0$ for $k < m$. We claim that $\chi = \varphi^{(m)}$ for some $\varphi \in C_c^\infty(a, b)$. For $m = 1$ let $\varphi(x) = \int_a^x \chi$. It vanishes near $a$, and near $b$ because $\int \chi = 0$. For $m = 2$ the function $\varphi_1(x) = \int_a^x \chi$ is in $C_c^\infty(a, b)$ in the same way, and $\int \varphi_1 = - \int x \chi = 0$ by parts, so $\varphi(x) = \int_a^x \varphi_1$ works. Hence
$$ 0 = \int \bar g \, \chi = \int \bar g \, \psi - \sum_{j < m} \Big( \int x^j \psi \Big) \int \bar g \, \psi_j = \int (\bar g - \bar p) \, \psi , \qquad \bar p(x) = \sum_{j < m} \Big( \int \bar g \, \psi_j \Big) x^j . $$
This holds for every $\psi$ in the dense set $C_c^\infty(a, b)$, so $g = p$ almost everywhere.
:::

::: example ex:sadj-momentum-adjoint (The adjoint of the minimal momentum)
Let $A_0 = -i \frac{d}{dx}$ on $C_c^\infty(0, 1)$, as in @sec:sadj-opening. We show that $A_0^* = A_{\max}$, the operator $-i \frac{d}{dx}$ on $H^1(0, 1)$.

Functions in $H^1(0, 1)$ are absolutely continuous, so integration by parts holds for them. If $v \in H^1(0, 1)$ and $u \in C_c^\infty(0, 1)$, the boundary terms vanish and $\langle v, A_0 u \rangle = \langle -i v', u \rangle$. So $A_{\max} \subset A_0^*$.

Conversely let $v \in D(A_0^*)$, $w = A_0^* v$ and $W(x) = \int_0^x w$. For $\varphi \in C_c^\infty(0, 1)$, integration by parts gives $\int \bar w \varphi = - \int \bar W \varphi'$, and @eq:sadj-adjoint says $\int \bar w \varphi = -i \int \bar v \varphi'$. Subtracting, $\int \overline{(i v + W)} \, \varphi' = 0$ for all $\varphi$. By @lem:sadj-weak-derivative with $m = 1$, $i v + W = c$ is constant, so $v = i W - i c$ lies in $H^1(0, 1)$ and $v' = i w$, that is $w = -i v'$.
:::

The same argument with $m = 2$ shows that the adjoint of $-\frac{d^2}{dx^2}$ on $C_c^\infty(a, b)$ is $-\frac{d^2}{dx^2}$ on $H^2(a, b)$: take $W$ with $W'' = w$, and integrate by parts twice.

## The graph of the adjoint

Let $\mathcal{H} \oplus \mathcal{H}$ have the inner product $\langle (x_1, y_1), (x_2, y_2) \rangle = \langle x_1, x_2 \rangle + \langle y_1, y_2 \rangle$, and let $J(x, y) = (-y, x)$. Then $J$ is unitary and $J^2 = -1$. The graph of $A$ is $\Gamma(A) = \{ (x, A x) : x \in D(A) \}$.

::: proposition prop:sadj-adjoint-graph (The graph of the adjoint)
Let $D(A)$ be dense. Then $\Gamma(A^*) = (J \Gamma(A))^\perp$. In particular $A^*$ is closed.
:::

The proof is @exr:sadj-adjoint-graph: the condition $(y, z) \perp J(x, A x) = (-A x, x)$ is the condition $\langle y, A x \rangle = \langle z, x \rangle$ of @eq:sadj-adjoint. An orthogonal complement is closed, so $A^*$ is closed. @fig:sadj-graph shows the picture for $\mathcal{H} = \mathbb{R}$.

::: figure fig:sadj-graph {fig=n12-sadj-graph width=0.85}
Left: in $\mathbb{R} \oplus \mathbb{R}$, the graph of $A x = \frac{1}{2} x$, its image under $J$, which is the graph turned by a right angle, and the orthogonal complement of the image, which is the graph of $A^*$. Here $A^* = A$. Right: the closure of a graph that contains a vector $(0, z)$ with $z \ne 0$ is not the graph of an operator.
:::

::: theorem thm:sadj-closable (Closability and the adjoint)
Let $A$ be densely defined.

1. $A$ is closable if and only if $D(A^*)$ is dense.
2. If $A$ is closable, then $\bar A = A^{**}$ and $(\bar A)^* = A^*$.
:::

::: proof
Since $J$ is unitary, it maps orthogonal complements to orthogonal complements, and $J^{-1} = -J$ maps a subspace onto $J$ of it. By @prop:sadj-adjoint-graph, $\Gamma(A^*) = J (\Gamma(A)^\perp)$, so $\Gamma(A)^\perp = J \Gamma(A^*)$, and by @thm:hilb-decomposition
$$ \overline{\Gamma(A)} = \Gamma(A)^{\perp\perp} = (J \Gamma(A^*))^\perp . $$ {#eq:sadj-graph-closure}
Suppose that $D(A^*)$ is dense. Then @prop:sadj-adjoint-graph applies to $A^*$, and the right side of @eq:sadj-graph-closure is $\Gamma(A^{**})$. So the closure of the graph is the graph of an operator, $A$ is closable, and $\bar A = A^{**}$.

Suppose that $D(A^*)$ is not dense, and choose $z \ne 0$ orthogonal to $D(A^*)$. For $y \in D(A^*)$, $\langle (0, z), (-A^* y, y) \rangle = \langle z, y \rangle = 0$, so $(0, z) \in (J \Gamma(A^*))^\perp = \overline{\Gamma(A)}$. A closed subspace that contains $(0, z)$ with $z \ne 0$ is not a graph, so $A$ is not closable (@prop:ubd-closable-criterion).

Finally, a set and its closure have the same orthogonal complement, and $J \overline{\Gamma(A)} = \overline{J \Gamma(A)}$. So $\Gamma((\bar A)^*) = (J \Gamma(\bar A))^\perp = (J \Gamma(A))^\perp = \Gamma(A^*)$.
:::

For example, $A_{\max}^* = A_0^{**} = \bar A_0$ by @ex:sadj-momentum-adjoint, and @exr:sadj-derivative-adjoint computes it directly: it is $-i \frac{d}{dx}$ on the $u \in H^1(0, 1)$ with $u(0) = u(1) = 0$.

## Kernels, sums and products

::: proposition prop:sadj-kernel-range (Kernel of the adjoint)
If $D(A)$ is dense, then $\ker A^* = (\operatorname{ran} A)^\perp$.
:::

::: proof
A vector $y$ lies in $\ker A^*$ if and only if @eq:sadj-adjoint holds with $z = 0$, that is, $\langle y, A x \rangle = 0$ for all $x \in D(A)$.
:::

This is @prop:sptr-kernel-range for operators with a domain. Since $(\operatorname{ran} A)^{\perp\perp}$ is the closure of $\operatorname{ran} A$, the range of $A$ is dense if and only if $A^*$ is injective. We use it with $A - z$ in place of $A$, together with the first rule below.

::: proposition prop:sadj-sum-product (Sums and products)
Let $A$ and $B$ be operators in $\mathcal{H}$.

1. If $D(A + B) = D(A) \cap D(B)$ is dense, then $A^* + B^* \subset (A + B)^*$.
2. If $D(A)$ and $D(B A)$ are dense, then $A^* B^* \subset (B A)^*$.
3. If $B$ is bounded with $D(B) = \mathcal{H}$, then $(A + B)^* = A^* + B^*$ and $(B A)^* = A^* B^*$. In particular $(A - z)^* = A^* - \bar z$ for $z \in \mathbb{C}$.
:::

::: proof
For $y \in D(A^*) \cap D(B^*)$ and $x \in D(A) \cap D(B)$, $\langle y, (A + B) x \rangle = \langle (A^* + B^*) y, x \rangle$; this is part 1. For $y \in D(A^* B^*)$, that is $y \in D(B^*)$ with $B^* y \in D(A^*)$, and $x \in D(B A)$, $\langle y, B A x \rangle = \langle B^* y, A x \rangle = \langle A^* B^* y, x \rangle$; this is part 2.

For part 3, $D(B^*) = \mathcal{H}$. If $y \in D((A + B)^*)$, then $x \mapsto \langle y, A x \rangle = \langle y, (A + B) x \rangle - \langle B^* y, x \rangle$ is bounded on $D(A)$, so $y \in D(A^*)$. If $y \in D((B A)^*)$, then $D(B A) = D(A)$ and $x \mapsto \langle B^* y, A x \rangle = \langle y, B A x \rangle$ is bounded, so $B^* y \in D(A^*)$. In both cases the domain of the adjoint is not larger than that of the right side, and parts 1 and 2 give the rest.
:::

The inclusions can be strict: for $B = -A$ with $D(A) \ne \mathcal{H}$, $(A + B)^* = 0$ on $\mathcal{H}$, while $A^* + B^*$ is $0$ on $D(A^*)$.

::: check chk:sadj-adjoint
1. Let $A$ be bounded with the dense domain $D \ne \mathcal{H}$. What is $A^*$, and what is $\bar A$?
2. Why is $(\bar A_0 - z)^* = A_{\max} - \bar z$, and what does @prop:sadj-kernel-range then say about the range of $\bar A_0 - z$?
3. Let $A_0 \subset A_\theta \subset A_{\max}$ be as in @sec:sadj-opening. Which inclusions hold between $A_0^*$, $A_\theta^*$ and $A_{\max}^*$?
:::
