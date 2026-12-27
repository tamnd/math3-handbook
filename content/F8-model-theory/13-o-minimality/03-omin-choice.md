---
title: Choice
---

To prove that a set is not empty is one thing, and to name a point of it is another. In an ordered group one can name a point of a set by a fixed recipe, for example the midpoint of an interval. O-minimality makes this possible for all definable sets at the same time.

For $Z \subseteq M^{m+n}$ and $x \in M^m$ we write $Z_x = \{y \in M^n : (x, y) \in Z\}$ for the *fiber* of $Z$ over $x$. The sets $Z_x$ form a *definable family* if $Z$ is definable.

::: definition def:omin-definable-choice (Definable choice)
The structure $\mathfrak{M}$ has **definable choice** if for each definable $Z \subseteq M^{m+n}$ there is a definable function $f$ from $A = \{x \in M^m : Z_x \neq \emptyset\}$ to $M^n$ such that $f(x) \in Z_x$ for all $x \in A$, and $f(x) = f(x')$ when $Z_x = Z_{x'}$.
:::

An *expansion of an ordered group* is a structure $\mathfrak{M}$ with a definable operation that makes $(M, <)$ an ordered group. In the o-minimal case the group is abelian and divisible by @thm:omin-groups-fields. We write it as a sum. Fix one element $1 > 0$. In an ordered field we take the unit.

::: theorem thm:omin-choice (Definable choice)
Let $\mathfrak{M}$ be an o-minimal expansion of an ordered group. Then $\mathfrak{M}$ has definable choice. The function $f$ for $Z$ has a definition with the parameters of $Z$ and the element $1$. In particular each definable [[equivalence-relation|equivalence relation]] on a definable set $X \subseteq M^n$ has a definable set of representatives.
:::

::: proof
For each nonempty definable $D \subseteq M$ we choose a point $e(D) \in D$ in this way.

1. If $D$ has a least element, let $e(D)$ be this element.
2. Otherwise let $a \in M \cup \{-\infty\}$ be the infimum of $D$, where $a = -\infty$ if $D$ has no lower bound. By @lem:omin-germs some interval $(a, q)$ lies in $D$ or misses $D$, and it cannot miss $D$. Let $b \in M_\infty$ be the supremum of all $q > a$ with $(a, q) \subseteq D$. Then $(a, b) \subseteq D$. Put
$$ e(D) = \begin{cases} \frac{a + b}{2} & \text{if } a, b \in M , \\ a + 1 & \text{if } a \in M \text{ and } b = \infty , \\ b - 1 & \text{if } a = -\infty \text{ and } b \in M , \\ 0 & \text{if } a = -\infty \text{ and } b = \infty . \end{cases} $$

The point $e(D)$ depends on the set $D$ only. For $n = 1$ let $f(x) = e(Z_x)$. The cases and the elements $a$ and $b$ are described by formulas in $x$, so $f$ is definable, and no parameter except $1$ is new.

For $n > 1$ we use induction. Let $D \subseteq M^n$ be definable and nonempty. Let $D' \subseteq M^{n-1}$ be its projection to the first $n - 1$ coordinates, and let $c = e(D')$ be the point that the induction gives. The set $D_c = \{y \in M : (c, y) \in D\}$ is not empty. Put $e(D) = (c, e(D_c))$. Again $f(x) = e(Z_x)$ is definable.

For an equivalence relation $E$ on $X$ take $Z = \{(x, y) \in X \times X : x E y\}$. Here $Z_x$ is the class of $x$. So $f(x)$ lies in the class of $x$, and $f(x) = f(x')$ if and only if $x E x'$. The set $T = \{x \in X : f(x) = x\}$ is definable and has exactly one element in each class.
:::

::: example ex:omin-choice-intervals (Points in all intervals)
Let $Z$ be the set of all $(a, b, y) \in \mathbb{R}^3$ with $a < y < b$. The fibers are the bounded intervals. No interval has a least element, so the recipe gives the midpoint $f(a, b) = \frac{a + b}{2}$. For the family of the sets $\{y : y > a\} \cup \{0\}$ with parameter $a$ the recipe gives $0$ if $a \geq 0$, and $a + 1$ if $a < 0$.
:::

@fig:omin-choice shows the choice for a family with bounded and unbounded fibers.

::: figure fig:omin-choice {fig=f8-omin-choice width=0.75}
A definable set $Z$ in the plane, and in color the point that the recipe chooses in each fiber $Z_x$. For $x < 0$ the fiber is a bounded interval and the point is its midpoint. For $0 \leq x \leq 2$ the fiber has a least element, and this is the point. For $x > 2$ the fiber is an open half-line, and the point is the one at distance $1$ from the end. The function has jumps at $0$ and $2$, and it is still definable. The picture leaves out the rest of the half-lines.
:::

The group is necessary. In the pure order $(\mathbb{R}, <)$ there is no definable choice from the intervals $(a, b)$. Suppose that $f$ is one, with parameters $c_1, \dots, c_k$. Take $a < b$ such that no $c_i$ lies in $(a, b)$, and let $y = f(a, b)$. Some increasing bijection of $\mathbb{R}$ fixes all points outside $(a, b)$ and moves $y$. It is an automorphism that fixes the parameters and $a$, $b$. By @thm:dfn-automorphism it maps the point $(a, b, y)$ of the graph of $f$ into the graph, so $f(a, b)$ has two values, a contradiction.

::: corollary cor:omin-imaginaries (Elimination of imaginaries)
Let $\mathfrak{M}$ be an o-minimal expansion of an ordered group, and let the language have a constant symbol for one element $1 > 0$ and a formula without parameters for the group operation. Then $\mathfrak{M}$ has [[elimination-of-imaginaries|elimination of imaginaries]].
:::

::: proof
Let $E$ be an equivalence relation on $M^n$ that is definable without parameters, and let $a \in M^n$. The proof of the theorem gives $f \colon M^n \to M^n$, definable without parameters, with $f(x) = f(x')$ if and only if $x E x'$, and with $f(x) E x$. Let $d = f(a)$, and let $\psi(x, w)$ say "$x E w$ and $f(w) = w$". Since $f(d) = f(a) = d$, the set $\psi(\mathfrak{M}, d)$ is the class of $a$. If $\psi(\mathfrak{M}, w)$ is the class of $a$, then it is not empty, so $w = f(w)$ and $w E a$. Thus $w = f(a) = d$. By @lem:mstr-codes the tuple $d$ is a code of $a / E$ (@def:mstr-elimination-imaginaries).
:::

## Curve selection

In $\mathbb{R}^n$ a point in the closure of a set $X$ is the limit of a sequence in $X$. In an ordered structure sequences can be useless, because it can happen that no sequence of points $\neq a$ converges to $a$. A definable function on an interval takes their place. For $u \in M$ let $\lvert u \rvert = \max(u, -u)$.

::: corollary cor:omin-curve-selection (Curve selection)
Let $\mathfrak{M}$ be an o-minimal expansion of an ordered group. Let $X \subseteq M^n$ be definable, and let $a = (a_1, \dots, a_n)$ lie in the closure of $X$. Then there is a definable map $\gamma \colon (0, \infty) \to X$ with $\lvert \gamma(t)_i - a_i \rvert < t$ for all $t > 0$ and all $i$. So $\gamma(t)$ converges to $a$ for $t \to 0$.
:::

::: proof
Let $Z$ be the set of all $(t, y) \in M^{1 + n}$ with $t > 0$, $y \in X$ and $\lvert y_i - a_i \rvert < t$ for all $i$. For $t > 0$ the points $y$ with $\lvert y_i - a_i \rvert < t$ form a box around $a$, and it meets $X$. So $Z_t \neq \emptyset$. A definable choice $\gamma$ for $Z$ has the property. Each box around $a$ contains such a box for some $t > 0$, so $\gamma(t) \to a$.
:::

If $a$ is not in $X$, or lies in the closure of $X \setminus \{a\}$, we can use $X \setminus \{a\}$ in place of $X$ and get $\gamma(t) \neq a$ for all $t$. The proof does not say that $\gamma$ is continuous. The next section shows that it is continuous on some interval $(0, \varepsilon)$ (@rem:omin-continuous-curve).

::: check chk:omin-choice

1. Which point does the recipe choose from the set $\{(x, y) \in \mathbb{R}^2 : x^2 + y^2 < 1\}$?
2. Why does the recipe ask first for a least element? Give a set $D$ for which the formula with $\frac{a + b}{2}$ gives a point outside $D$ if the first case is left out.
3. Let $X$ be the graph of $1/x$ on $(0, \infty)$ in $\mathbb{R}^2$. Is there a point in the closure of $X$ that is not in $X$?
:::
