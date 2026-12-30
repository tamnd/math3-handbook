---
title: A model of each size
---

The order $(\mathbb{Q}, <)$ is a countable elementary substructure of $(\mathbb{R}, <)$. F2 proves that every structure in a countable language has a countable elementary substructure (@thm:lsk-downward). This section removes the word "countable": it finds elementary substructures of each size that the language permits.

## Closing a set under witnesses

Let $X \subseteq M$. The test of Tarski and Vaught (@thm:lsk-tarski-vaught) says when a substructure is elementary: if a formula $\exists y \, \varphi(a, y)$ with $a$ in the substructure is true in $\mathfrak{M}$, one of its witnesses must lie in the substructure. So we add witnesses to $X$. The new elements produce new formulas, which need new witnesses, and so we repeat the step. After $\aleph_0$ steps nothing is missing.

::: theorem thm:mstr-downward (Elementary substructures of a given size)
Let $\mathfrak{M}$ be an $\mathcal{L}$-structure, let $X \subseteq M$, and let $\kappa$ be a cardinal with
$$ \lvert X \rvert + \lvert \mathcal{L} \rvert \leq \kappa \leq \lvert M \rvert . $$
Then there is an elementary substructure $\mathfrak{N}$ of $\mathfrak{M}$ with $X \subseteq N$ and $\lvert N \rvert = \kappa$.
:::

::: lean thm:mstr-downward
:::

Since $\lvert \mathcal{L} \rvert \geq \aleph_0$, the cardinal $\kappa$ is infinite, and a structure for which such a $\kappa$ exists is infinite too.

::: proof
For each $\mathcal{L}$-formula $\varphi(x, y)$, where $x$ is a tuple of $n$ variables and $y$ is one variable, choose a Skolem function $f_\varphi \colon M^n \to M$ (@def:lsk-skolem-function): if $\mathfrak{M} \models \exists y \, \varphi(a, y)$, then $\mathfrak{M} \models \varphi(a, f_\varphi(a))$. For the other tuples $a$ the value is any element. For $n = 0$ the function is one element of $M$. This choice for all $\varphi$ and $a$ at the same time uses the axiom of choice.

Choose a set $X_0$ with $X \subseteq X_0 \subseteq M$ and $\lvert X_0 \rvert = \kappa$. Define by recursion
$$ X_{i + 1} = X_i \cup \{ f_\varphi(a) : \varphi(x, y) \text{ is an } \mathcal{L}\text{-formula and } a \text{ is a tuple in } X_i \} , \qquad N = \bigcup_{i \in \mathbb{N}} X_i . $$

*The size.* A set of size $\kappa$ has $\kappa + \kappa^2 + \kappa^3 + \cdots = \kappa$ finite tuples, by @thm:crd-hessenberg. So if $\lvert X_i \rvert = \kappa$, then $\lvert X_{i + 1} \rvert \leq \kappa + \lvert \mathcal{L} \rvert \cdot \kappa = \kappa$. By induction each $X_i$ has the size $\kappa$, and $\lvert N \rvert \leq \aleph_0 \cdot \kappa = \kappa$.

*A substructure.* Let $f$ be a function symbol of $\mathcal{L}$ and $a$ a tuple in $N$. Then $a$ lies in some $X_i$. The only witness of $\exists y \, (f(a) = y)$ is $f(a)$, so $f(a) \in X_{i + 1}$. For a constant $c$ use the formula $c = y$. So $N$ is the universe of a substructure $\mathfrak{N}$.

*Elementary.* Let $a$ be a tuple in $N$ with $\mathfrak{M} \models \exists y \, \varphi(a, y)$. Again $a$ lies in some $X_i$, and $f_\varphi(a) \in X_{i + 1} \subseteq N$ is a witness. By the test of Tarski and Vaught, $\mathfrak{N} \preccurlyeq \mathfrak{M}$.
:::

@fig:mstr-skolem shows why infinitely many steps are enough: a tuple is finite, so it is complete at some step, and its witnesses come one step later.

::: figure fig:mstr-skolem {fig=f8-mstr-skolem width=0.95}
The sets $X_0 \subseteq X_1 \subseteq X_2 \subseteq \cdots$ in the proof, inside $M$. A tuple in one set has its values under the Skolem functions in the next set. The union $N$ is closed under all these functions. The picture shows three sets of the infinite sequence and one value for each step.
:::

## Each size

The upward theorem of F2 gives large elementary extensions, and the theorem above goes down again. Together they reach each size from $\lvert \mathcal{L} \rvert$ on.

::: corollary cor:mstr-each-size (A model of each size)
Let $\mathfrak{M}$ be an infinite $\mathcal{L}$-structure and let $\kappa \geq \lvert \mathcal{L} \rvert$ be a cardinal. Then there is a structure $\mathfrak{N}$ with $\mathfrak{N} \equiv \mathfrak{M}$ and $\lvert N \rvert = \kappa$. So a set of $\mathcal{L}$-sentences with an infinite model has a model of size $\kappa$ for each $\kappa \geq \lvert \mathcal{L} \rvert$.
:::

::: proof
Let $\mu = \max(\kappa, \lvert M \rvert)$. By @thm:lsk-upward there are a structure $\mathfrak{M}_1$ of size $\mu$ and an elementary embedding of $\mathfrak{M}$ into $\mathfrak{M}_1$, so $\mathfrak{M}_1 \equiv \mathfrak{M}$. Since $\lvert \mathcal{L} \rvert \leq \kappa \leq \mu$, @thm:mstr-downward with $X = \emptyset$ gives $\mathfrak{N} \preccurlyeq \mathfrak{M}_1$ of size $\kappa$. The second claim follows, because equivalent structures are models of the same sentences.
:::

::: lean cor:mstr-each-size
:::

Below $\lvert \mathcal{L} \rvert$ the result can fail. A language with one constant for each real number has a theory with infinite models and no countable model (@exr:mstr-uncountable-language).

## What a small model must contain

We may choose $X$, but some elements are in $\mathfrak{N}$ in any case.

::: example ex:mstr-countable-reals (A countable part of the real field)
Let $\mathfrak{M} = (\mathbb{R}, +, \cdot, <)$. By @thm:mstr-downward there is a countable $\mathfrak{K} \preccurlyeq \mathfrak{M}$, and we could put $\pi$, or any countable set of real numbers, into it. We claim that each real algebraic number is in $K$.

First, $0$ is the only $x$ with $x + x = x$, and $1$ is the only other $x$ with $x \cdot x = x$. So equations between polynomials with integer coefficients can be written as formulas without parameters: move the terms with negative coefficients to the other side, and write the coefficients as sums of ones. Now let $r$ be a real root of a polynomial $p \neq 0$ with integer coefficients, and let exactly $i$ real roots of $p$ be smaller than $r$. Let $\rho(y)$ be a formula that says: $p(y) = 0$, and there are exactly $i$ different elements $z < y$ with $p(z) = 0$. Then $\mathfrak{M} \models \rho(r)$, and no other element of $\mathbb{R}$ satisfies this formula.

We have $\mathfrak{M} \models \exists y \, \rho(y)$, so $\mathfrak{K} \models \rho(b)$ for some $b \in K$. Since $\mathfrak{K} \preccurlyeq \mathfrak{M}$, also $\mathfrak{M} \models \rho(b)$. Hence $b = r$, and $r \in K$.
:::

For example, $\sqrt{2}$ is the root of $y^2 - 2$ with exactly one smaller root. The last step of the example works in general: if one element of $\mathfrak{M}$ is definable without parameters, it lies in each elementary substructure of $\mathfrak{M}$. Section 1.8 studies such elements. The real algebraic numbers form a countable field, and Chapter 6 shows that this field is itself an elementary substructure of $\mathfrak{M}$. By the example it is the smallest one.

::: check chk:mstr-sizes
1. Where does the proof of @thm:mstr-downward use $\lvert \mathcal{L} \rvert \leq \kappa$?
2. Does $(\mathbb{R}, <)$ have an elementary substructure of size $\aleph_1$?
3. What does @thm:mstr-downward say for $X = M$?
:::
