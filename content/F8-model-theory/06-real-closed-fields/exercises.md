---
title: Exercises
---

::: exercise exr:rcfm-cubic-chain {level=1}
Compute the Sturm chain of $x^3 + x + 1$. Find $V(-\infty)$ and $V(+\infty)$, and use them to find the number of real roots. Find two integers $a < b$ with $b = a + 1$ such that the root lies in $(a, b)$.
:::

::: exercise exr:rcfm-finite-fields {level=1}
Let $\mathbb{F}_q$ be a finite field.

1. Show that the squares in $\mathbb{F}_q$ are more than $q / 2$ elements if $q$ is odd.
2. Show that $-1$ is a sum of two squares in $\mathbb{F}_q$. Hint: compare the sets $\{a^2\}$ and $\{-1 - b^2\}$.
:::

::: exercise exr:rcfm-orders-q {level=1}
Show that the field $\mathbb{Q}$ has exactly one order. Hint: in each order, $n \cdot 1 > 0$ for each integer $n \geq 1$.
:::

::: exercise exr:rcfm-disc-square {level=1}
Let $r$ and $s$ be parameters. Write the statement "the disc $x^2 + y^2 \leq r^2$ lies in the square $-s \leq x \leq s$, $-s \leq y \leq s$" as a formula of $\mathcal{L}_{\mathrm{or}}$. Find a formula without quantifiers that is equivalent to it in each real closed field, and prove the equivalence.
:::

::: exercise exr:rcfm-fourth-root {level=2}
Let $K = \mathbb{Q}(\alpha)$ with $\alpha^4 = 2$, where $x^4 - 2$ is irreducible over $\mathbb{Q}$.

1. Let $<$ be an order of $K$. Show that there is an embedding of fields $K \to \mathbb{R}$ that preserves the order. Hint: a real closure of $(K, <)$ and @cor:rcfm-algebraic-part.
2. Show that $K$ has exactly two orders, and that $\alpha > 0$ in one of them and $\alpha < 0$ in the other.
:::

::: exercise exr:rcfm-infinite-element {level=2}
Find a real closed field $R$ with an element $t$ such that $t > n$ for each integer $n$. Then give a second proof with the compactness theorem.
:::

::: exercise exr:rcfm-rolle {level=2}
Let $R$ be a real closed field, $p \in R[x]$ and $a < b$ in $R$.

1. (Rolle) If $p(a) = p(b)$, then $p'(t) = 0$ for some $t \in (a, b)$. Hint: if $p$ is not constant, take two neighboring roots of $p - p(a)$ in $[a, b]$, and factor.
2. (Mean value) There is $t \in (a, b)$ with $p(b) - p(a) = p'(t) (b - a)$.
3. If $p'(t) > 0$ for all $t \in (a, b)$, then $p(u) < p(v)$ for all $u < v$ in $[a, b]$.

Do not use limits or the completeness of $\mathbb{R}$.
:::

::: exercise exr:rcfm-two-roots {level=2}
Eliminate the quantifiers from the formula "$x^2 + px + q$ has two different roots in the interval $(0, 1)$" in the variables $p$ and $q$, over a real closed field. First write the formula with quantifiers.
:::

::: exercise exr:rcfm-integers {level=2}
Show that the sets $\mathbb{Z}$, $\mathbb{N}$ and $\mathbb{Q}$ are not definable with parameters in the ordered field $\mathbb{R}$.
:::

::: exercise exr:rcfm-components {level=2}
Let $S \subseteq \mathbb{R}$ be a semialgebraic set. Show that $S$ has finitely many connected components, and that each of them is a point or an interval.
:::

::: exercise exr:rcfm-distance {level=2}
Let $R$ be a real closed field.

1. Show that each nonempty definable subset of $R$ with a lower bound has a greatest lower bound in $R$.
2. Let $S \subseteq R^n$ be semialgebraic and nonempty. For $x \in R^n$ let $d(x)$ be the greatest lower bound of the numbers $\sqrt{(x_1 - y_1)^2 + \dots + (x_n - y_n)^2}$ with $y \in S$. Show that $d(x)$ exists and that the function $d$ is semialgebraic, which means that its graph is.
:::

::: exercise exr:rcfm-one-variable {level=2}
Let $R$ be real closed, and let $p \in R[x]$ satisfy $p(a) \geq 0$ for all $a \in R$. Show that $p = g^2 + h^2$ with $g, h \in R[x]$. Hint: @chk:rcfm-closed, part 3, and the identity $(a^2 + b^2)(c^2 + d^2) = (ac - bd)^2 + (ad + bc)^2$.
:::

::: exercise exr:rcfm-real-algebraic {level=2}
Let $A$ be the set of the real numbers that are algebraic over $\mathbb{Q}$.

1. Show directly from condition 2 of @thm:rcfm-equivalents that $A$ is a real closed field.
2. Show that $A$ is countable, and that $A \preccurlyeq \mathbb{R}$ as ordered fields.
3. Is each sentence of $\mathcal{L}_{\mathrm{or}}$ with parameters in $A$ that is true in $\mathbb{R}$ also true in $A$?
:::

::: exercise exr:rcfm-nullstellensatz {level=3}
Let $R$ be real closed, let $x = (x_1, \dots, x_n)$, and let $f, g \in R[x]$. Suppose that $g(a) = 0$ for each $a \in R^n$ with $f(a) = 0$. Prove that there are an integer $m \geq 0$, a sum of squares $\sigma$ of polynomials in $R[x]$ and $h \in R[x]$ with
$$ g^{2m} + \sigma = h f . $$
Follow these steps. Suppose that no such $m$, $\sigma$, $h$ exist.

1. Let $T$ be the set of all $\sigma + hf$, with $\sigma$ a sum of squares and $h \in R[x]$. Show that $T + T \subseteq T$, $T T \subseteq T$, and that $-g^{2m} \notin T$ for all $m \geq 0$.
2. Among the sets $P \supseteq T$ with $P + P \subseteq P$, $P P \subseteq P$ and $-g^{2m} \notin P$ for all $m$, take a maximal one $P$. Show that $P \cup (-P) = R[x]$.
3. Show that $\mathfrak{p} = P \cap (-P)$ is a prime ideal, with $f \in \mathfrak{p}$ and $g \notin \mathfrak{p}$.
4. Order the domain $R[x] / \mathfrak{p}$ and its field of fractions by $P$. Use a real closure and @cor:rcfm-decidable to find $a \in R^n$ with $f(a) = 0$ and $g(a) \neq 0$.
:::

::: exercise exr:rcfm-field-language {level=3}
Let $T$ be the theory of the field $\mathbb{R}$ in the language $\{0, 1, +, -, \cdot\}$ without $<$.

1. Show that each formula of $\mathcal{L}_{\mathrm{or}}$ is equivalent in $\mathbb{R}$ to an existential formula of the language of fields. Conclude that $T$ is model complete.
2. Show that $T$ is the model companion of the theory of formally real fields.
3. Find a universal formula of the language of fields that is equivalent to $x \geq 0$ modulo $T$.
4. Show that no quantifier-free formula of the language of fields, even with parameters, defines the set $[0, \infty)$ in $\mathbb{R}$. So $T$ does not eliminate quantifiers.
:::

::: exercise exr:rcfm-root-size {level=3}
Let $K$ be an ordered field, and let $p = x^n + c_{n-1} x^{n-1} + \dots + c_0$ with $n \geq 1$. Put $A = \max \{ \lvert c_0 \rvert, \dots, \lvert c_{n-1} \rvert \}$.

1. Show that each root $x$ of $p$ in $K$ satisfies $\lvert x \rvert < 1 + A$. This is sharper than @lem:rcfm-root-bound.
2. Let $c_0 \neq 0$. Show that each root $x$ satisfies $\lvert x \rvert > \lvert c_0 \rvert / (\lvert c_0 \rvert + B)$, where $B = \max \{1, \lvert c_1 \rvert, \dots, \lvert c_{n-1} \rvert\}$.
3. Let $q \in \mathbb{Z}[x]$ have degree $n$, and let all its coefficients have an absolute value at most $H$. Find bounds for the absolute values of the roots of $q$ in a real closed field from above, and for the roots $\neq 0$ from below, that depend only on $H$.
4. For fixed $n$, the statement of part 1 is one sentence of $\mathcal{L}_{\mathrm{or}}$. Write it. Why would a proof of part 1 for $K = \mathbb{R}$ only be enough for all real closed fields $K$?
:::

::: exercise exr:rcfm-artin-schreier {level=4}
Let $C$ be an algebraically closed field, and let $K \subseteq C$ be a subfield with $2 \leq [C : K] < \infty$. We prove that $K$ is real closed and that $C = K(i)$ for a root $i$ of $x^2 + 1$. In particular the characteristic is $0$.

1. Show that $C / K$ is a Galois extension. Hint: in characteristic $p > 0$, compare $[C : K]$ with $[C^p : K^p]$, where $C^p$ and $K^p$ are the sets of the $p$-th powers.
2. Let $K' = K(i)$, and suppose that $K' \neq C$. Let $q$ be a prime that divides the order of $\operatorname{Gal}(C / K')$. Find a field $F$ with $K' \subseteq F \subseteq C$ and $[C : F] = q$. Show that $C / F$ is cyclic, that $q$ is not the characteristic, and that $F$ contains a primitive $q$-th root of unity. Hint: if $q$ is the characteristic, use @prop:kumm-artin-schreier to write $C = F(\beta)$ with $a = \beta^q - \beta \in F$, and look at a root $\gamma \in C$ of $x^q - x - a \beta^{q-1}$.
3. Use @thm:kumm-hilbert90 to show that $C = F(\beta)$ with $a = \beta^q \in F$. Let $N$ be the norm of $C / F$ (@def:fext-norm-trace). Choose $\gamma \in C$ with $\gamma^q = \beta$. Show that $N(\beta) = \pm a$, and derive that $a$ is a $q$-th power in $F$. This is a contradiction, so $C = K(i)$ and $i \notin K$.
4. Show that each sum of two squares in $K$ is a square in $K$, and that $K$ is formally real. Why is the characteristic $0$?
5. Conclude with @thm:rcfm-equivalents that $K$ is real closed.

The title of [@artinschreier1927b] names a characterization of the real closed fields.
:::

::: exercise exr:rcfm-quintic {level=2 compute=true}
Use the package `rcf`. For which integers $a$ with $\lvert a \rvert \leq 10$ does the polynomial $x^5 - ax + 1$ have exactly three real roots? Then prove the answer by hand. Hint: the smallest value of $x^5 - ax + 1$ for $x \geq 0$ when $a > 0$.
:::

::: exercise exr:rcfm-lean {level=2 lean=true}
Let $K$ be a field with an order, in Lean `[Field K] [LinearOrder K] [IsStrictOrderedRing K]`. Prove in Lean that `0 ≤ a * a` for each `a : K`, and that `a * a ≠ -1`. Do not use the lemma `mul_self_nonneg`.
:::

## Talk about it

- Your friend says: "Tarski's theorem means that a computer can prove each true theorem of geometry." What is true in this, and what is missing? Think of @thm:rcfm-doubly-exponential and of the words "elementary geometry".
- *Teach it.* Take the table of @ex:rcfm-chain and explain to a friend why $V$ goes down by one at a root of $p$ and does not change at a root of $p_1$.
- Explain why the theorem of Artin (@thm:rcfm-hilbert) gives no formula for the squares, and how the identity for the polynomial of Motzkin fills this gap in one case.
- Project: Use the package `rcf` to draw the region of the pairs $(p, q)$ for which $x^3 + px + q$ has three real roots, by counting roots on a grid. Compare the boundary with the curve $4p^3 + 27q^2 = 0$.
