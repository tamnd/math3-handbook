---
title: Extensions of modules
---

## Equivalent extensions

Given two modules $A$ and $C$, we ask for all modules $E$ that contain a copy of $A$ with quotient $C$. A3 asked the same question for groups. For modules the answer is more regular, and this section works it out for $A = C = \mathbb{Z}/p$.

::: definition def:exsq-module-extension (Extension of modules)
Let $A$ and $C$ be left $R$-modules. An **extension of modules** of $C$ by $A$ is a short exact sequence $0 \to A \xrightarrow{f} E \xrightarrow{g} C \to 0$. Two extensions $E$ and $E'$ of $C$ by $A$ are *equivalent* if there is a homomorphism $\varphi: E \to E'$ with $\varphi f = f'$ and $g' \varphi = g$, so that the diagram
$$ \begin{array}{ccccccccc} 0 & \to & A & \xrightarrow{f} & E & \xrightarrow{g} & C & \to & 0 \\ & & \| & & \downarrow{\scriptstyle \varphi} & & \| & & \\ 0 & \to & A & \xrightarrow{f'} & E' & \xrightarrow{g'} & C & \to & 0 \end{array} $$ {#eq:exsq-equivalence}
commutes.
:::

::: lean def:exsq-module-extension
:::

By the short five lemma (@prop:exsq-short-five) the map $\varphi$ is an isomorphism, and its inverse is again such a map. So equivalence is an equivalence relation: it is reflexive with $\varphi = \mathrm{id}$, symmetric with $\varphi^{-1}$, and transitive by composition. The *split extension* is $0 \to A \to A \oplus C \to C \to 0$, and an extension is equivalent to it exactly when it splits, by @thm:modh-split.

Equivalence asks for more than $E \cong E'$. The isomorphism must be the identity on $A$ and over $C$. We now see that this is a real restriction.

## The extensions of ℤ/p by ℤ/p

::: proposition prop:exsq-zp-extensions (Extensions of ℤ/p by ℤ/p) {lean="none: the classification needs a count of all equivalence classes of extensions, a long case analysis that is not in Lean yet"}
Let $p$ be a prime. There are exactly $p$ classes of extensions of $\mathbb{Z}/p$ by $\mathbb{Z}/p$ as $\mathbb{Z}$-modules. One class is split, with middle module $\mathbb{Z}/p \oplus \mathbb{Z}/p$. The other $p - 1$ classes all have middle module $\mathbb{Z}/p^2$.
:::

::: proof
Let $0 \to \mathbb{Z}/p \xrightarrow{f} E \xrightarrow{g} \mathbb{Z}/p \to 0$ be an extension. Choose $e \in E$ with $g(e) = 1$. Then $g(pe) = p \cdot 1 = 0$, so $pe \in \ker g = \operatorname{im} f$, and $pe = f(c)$ for exactly one $c \in \mathbb{Z}/p$, since $f$ is one to one.

*The number $c$ does not depend on $e$.* Another choice is $e + f(a)$ with $a \in \mathbb{Z}/p$, and $p(e + f(a)) = pe + f(pa) = pe$, since $pa = 0$ in $\mathbb{Z}/p$.

*Every element of $E$ has the form $f(a) + je$.* For $x \in E$, let $j$ be an integer with $g(x) = j \bmod p$. Then $g(x - je) = 0$, so $x - je = f(a)$ for some $a$.

*Equivalent extensions have the same $c$.* Let $\varphi: E \to E'$ be an equivalence. Then $g'(\varphi(e)) = g(e) = 1$, so $\varphi(e)$ is a lift of $1$ in $E'$, and $p\varphi(e) = \varphi(f(c)) = f'(c)$. So $c' = c$.

*Extensions with the same $c$ are equivalent.* Let $e'$ be a lift of $1$ in $E'$ with $pe' = f'(c)$. Define $\varphi(f(a) + je) = f'(a) + je'$. To see that this is well defined, suppose $f(a) + je = f(b) + ke$. Apply $g$: then $j \equiv k \pmod p$, say $k = j + tp$. Then $f(a) = f(b) + tpe = f(b + tc)$, so $a = b + tc$, and $f'(a) + je' = f'(b) + tf'(c) + je' = f'(b) + tpe' + je' = f'(b) + ke'$. The map $\varphi$ is additive, and $\varphi f = f'$ and $g'\varphi = g$ hold by its formula.

*Every $c$ occurs.* For $c = 0$ take the split extension, where $e = (0, 1)$ has $pe = 0$. For $c \neq 0$ take $E = \mathbb{Z}/p^2$, with $g(x) = x \bmod p$ and $f(a) = p c^{-1} a$, where $c^{-1}$ is the inverse of $c$ modulo $p$ and $c^{-1}a$ is read as an integer. This $f$ is well defined and one to one, its image is $p\mathbb{Z}/p^2 = \ker g$, and with $e = 1$ we get $pe = p = f(c)$.

So the classes match the elements $c$ of $\mathbb{Z}/p$. When $c \neq 0$, the element $f(c)$ has order $p$, so $e$ has order $p^2$, and $E$ has order $p^2$. So $E$ is cyclic, $E \cong \mathbb{Z}/p^2$.
:::

@fig:exsq-extensions draws the three classes for $p = 3$.

::: figure fig:exsq-extensions {fig=a6-exsq-extensions width=0.95}
The three classes of extensions of $\mathbb{Z}/3$ by $\mathbb{Z}/3$. Left: $\mathbb{Z}/3 \oplus \mathbb{Z}/3$, the split extension. Middle and right: $\mathbb{Z}/9$ with $f(x) = 3x$, and with $g(1) = 1$ or $g(1) = 2$; the coloured dots lie over $1$. The last two have the same middle module, but they are not equivalent.
:::

::: example ex:exsq-same-middle (The same middle module, two classes)
Take $p = 3$ and $E = E' = \mathbb{Z}/9$ with $f(x) = f'(x) = 3x$. Let $g(x) = x \bmod 3$ and $g'(x) = 2x \bmod 3$. Both rows are exact. In $E$ the lift of $1$ is $e = 1$, and $3e = 3 = f(1)$, so $c = 1$. In $E'$ the lift of $1$ is $e' = 2$, since $g'(2) = 4 \bmod 3 = 1$, and $3e' = 6 = f'(2)$, so $c' = 2$. The two extensions are not equivalent, though their middle modules are equal. An isomorphism $\varphi$ of $\mathbb{Z}/9$ with $\varphi f = f'$ must fix $3$, so it is multiplication by a unit $u \equiv 1 \pmod 3$. Then $g'\varphi(1) = 2u \bmod 3 = 2$, while $g(1) = 1$.
:::

## The Baer sum

The classes of extensions of $C$ by $A$ form an abelian group. Baer defined the sum of two extensions in 1934 [@baer1934]. Take the pullback of $E \oplus E' \to C \oplus C$ over the diagonal of $C$, and then divide by the antidiagonal of $A$. The zero is the split class. For $C = A = \mathbb{Z}/p$ the Baer sum adds the invariants: the class of $c$ plus the class of $c'$ is the class of $c + c'$. So the group of classes is $\mathbb{Z}/p$. A10 names this group $\operatorname{Ext}^1_R(C, A)$ and computes it from a projective resolution of $C$. Chapter 3 gives the first step of that method.

::: check chk:exsq-extensions
1. Find the invariant $c$ of the extension $0 \to \mathbb{Z}/5 \xrightarrow{f} \mathbb{Z}/25 \xrightarrow{g} \mathbb{Z}/5 \to 0$ with $f(x) = 10x$ and $g(x) = x \bmod 5$.
2. Are the extensions $0 \to \mathbb{Z}/2 \to \mathbb{Z}/4 \to \mathbb{Z}/2 \to 0$ all equivalent? How many classes are there?
3. Why is $0 \to \mathbb{Z}/2 \to \mathbb{Z}/2 \oplus \mathbb{Z}/2 \to \mathbb{Z}/2 \to 0$, with $f(x) = (x, x)$ and $g(x, y) = x + y$, split?
:::
