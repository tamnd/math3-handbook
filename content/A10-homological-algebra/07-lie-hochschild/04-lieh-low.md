---
title: Low degrees
---

## Derivations

In degree $0$ we have $H^0(\mathfrak{g}, M) = M^{\mathfrak{g}}$. By @eq:lieh-low a cocycle of degree $1$ is a linear map $f\colon \mathfrak{g} \to M$ with
$$ f([x, y]) = x f(y) - y f(x) . $$ {#eq:lieh-derivation}
This is a *derivation* of $\mathfrak{g}$ into $M$. The coboundaries are the *inner* derivations $x \mapsto xm$. For $M = \mathfrak{g}$ the condition is $f([x, y]) = [x, f(y)] + [f(x), y]$, the rule for the derivative of a product, and $m \in \mathfrak{g}$ gives $x \mapsto [x, m]$.

::: proposition prop:lieh-h1 (The first cohomology) {lean="none: the statement uses Lie algebra cohomology as Ext over the enveloping algebra, which Mathlib does not have"}
$H^1(\mathfrak{g}, M)$ is the space of derivations of $\mathfrak{g}$ into $M$ modulo the inner ones. Let $[\mathfrak{g}, \mathfrak{g}]$ be the span of all brackets. Then $H^1(\mathfrak{g}, k) = \operatorname{Hom}_k(\mathfrak{g}/[\mathfrak{g}, \mathfrak{g}], k)$.
:::

::: proof
The first claim is @eq:lieh-low. For $M = k$ the inner derivations are $0$, and @eq:lieh-derivation says that $f$ is $0$ on the brackets.
:::

## Abelian extensions

An *extension* of $\mathfrak{g}$ by an abelian Lie algebra $M$ is a Lie algebra $\mathfrak{e}$ with a surjective homomorphism $p\colon \mathfrak{e} \to \mathfrak{g}$ whose kernel is $M$, with $[M, M] = 0$. Then $\mathfrak{g}$ acts on $M$ by
$$ x \cdot m = [\tilde x, m] \qquad (p(\tilde x) = x) , $$ {#eq:lieh-action}
since a different lift $\tilde x$ differs by an element of $M$. The Jacobi identity of $\mathfrak{e}$ makes $M$ a $\mathfrak{g}$-module. Two extensions are *equivalent* when a homomorphism $\mathfrak{e} \to \mathfrak{e}'$ is the identity on $M$ and on $\mathfrak{g}$. It is then an isomorphism. The extension *splits* when some homomorphism $s\colon \mathfrak{g} \to \mathfrak{e}$ has $ps = 1$.

Choose a linear map $s\colon \mathfrak{g} \to \mathfrak{e}$ with $ps = 1$, a *section*. It need not keep the bracket. The failure is
$$ f(x, y) = [s(x), s(y)] - s([x, y]) \in M , $$ {#eq:lieh-factor}
as in @fig:lieh-extension.

::: figure fig:lieh-extension {fig=a10-lieh-extension width=0.9}
An extension as a strip over $\mathfrak{g}$. The section $s$ picks one point over each point of $\mathfrak{g}$. The bracket of $s(x)$ and $s(y)$ lies over $[x, y]$, and $f(x, y)$ is its distance from $s([x, y])$ in the direction of $M$.
:::

::: theorem thm:lieh-extensions (Abelian extensions and $H^2$) {lean="none: Mathlib has no bijection between the extensions of Lie algebras and the second cohomology"}
Let $M$ be a $\mathfrak{g}$-module. The map $\mathfrak{e} \mapsto [f]$ is a bijection from the equivalence classes of extensions of $\mathfrak{g}$ by $M$ with the action @eq:lieh-action equal to the given one, to $H^2(\mathfrak{g}, M)$. An extension splits exactly when its class is $0$.
:::

::: proof
For an alternating map $f \in C^2(\mathfrak{g}, M)$ define on $M \oplus \mathfrak{g}$ the bracket
$$ [(m, x), (n, y)] = (x n - y m + f(x, y), \, [x, y]) . $$ {#eq:lieh-bracket}
It is bilinear, and the bracket of an element with itself is $0$. For the Jacobi identity take $(m, x)$, $(n, y)$, $(l, z)$. The part with $m, n, l$ gives $0$, since $M$ is a module. What is left in $M$ is
$$ \sum_{\text{cyclic}} \big(f([x, y], z) - z f(x, y)\big) = -(df)(x, y, z) , $$
where the sum runs over the cyclic permutations of $x, y, z$. So @eq:lieh-bracket is a Lie algebra $\mathfrak{e}_f$ exactly when $df = 0$, and then it is an extension with the given action.

Let $\mathfrak{e}$ be an extension with the section $s$. The map $(m, x) \mapsto m + s(x)$ is a linear bijection $M \oplus \mathfrak{g} \to \mathfrak{e}$, and by @eq:lieh-action and @eq:lieh-factor it turns @eq:lieh-bracket into the bracket of $\mathfrak{e}$. So $df = 0$, and $\mathfrak{e}$ is equivalent to $\mathfrak{e}_f$. All other sections are $s' = s + h$ with a linear map $h\colon \mathfrak{g} \to M$, and
$$ f'(x, y) = f(x, y) + x h(y) - y h(x) - h([x, y]) = (f + dh)(x, y) . $$
So the class $[f]$ does not depend on $s$. An equivalence $\varphi\colon \mathfrak{e} \to \mathfrak{e}'$ carries a section $s$ to the section $\varphi s$ with the same $f$, so equivalent extensions have the same class. If $f' = f + dh$, then the sections $s + h$ of $\mathfrak{e}$ and $s'$ of $\mathfrak{e}'$ have the same cocycle $f'$, so $\mathfrak{e}$ and $\mathfrak{e}'$ are both equivalent to $\mathfrak{e}_{f'}$. Finally $\mathfrak{e}$ splits exactly when some section has the cocycle $0$.
:::

::: example ex:lieh-heisenberg (The Heisenberg algebra twice)
Let $x^\ast, y^\ast, z^\ast$ be the dual basis of the Heisenberg algebra $\mathfrak{h}$, and write $x^\ast y^\ast$ for the alternating map with the value $1$ at $(x, y)$ and $0$ at $(x, z)$ and $(y, z)$.

*As an extension.* On the abelian algebra $k^2$ with the basis $x, y$ and the trivial module $k$ all differentials are $0$. The cocycle $x^\ast y^\ast$ gives the bracket $[x, y] = z$ on $k \oplus k^2$, where $z = (1, 0)$. So $\mathfrak{h}$ is the extension of $k^2$ by $k$ with this class. It does not split.

*Its own cohomology.* By @eq:lieh-low $dx^\ast = dy^\ast = 0$ and $dz^\ast = -x^\ast y^\ast$. For $f \in C^2(\mathfrak{h}, k)$ we have $(df)(x, y, z) = -f(z, z) = 0$. So the dimensions of $H^0, \dots, H^3$ are $1, 2, 2, 1$ in every characteristic, with the classes in @fig:lieh-heisenberg.
:::

::: figure fig:lieh-heisenberg {fig=a10-lieh-heisenberg width=0.9}
The cochains of the Heisenberg algebra with values in $k$. The one differential that is not $0$ takes $z^\ast$ to $-x^\ast y^\ast$. These two cochains drop out, and the colored ones are a basis of the cohomology.
:::

::: check chk:lieh-low
1. Find a derivation of $\mathfrak{h}$ into $\mathfrak{h}$ that is not inner.
2. Is every extension of $\mathfrak{b}$ by the trivial module $k$ split?
3. Let $\mathfrak{g}$ have dimension $1$. Show that every extension of $\mathfrak{g}$ splits. What is $H^1(\mathfrak{g}, M)$?
:::
