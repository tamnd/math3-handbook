---
title: Ramification index and residue degree
---

::: definition def:lext-ef (Ramification index and residue degree)
Let $L$ be an extension of a nonarchimedean valued field $K$, with an absolute value that extends the one of $K$. The **ramification index of an extension** $L/K$ is the index $e = e(L/K)$ of the group $\lvert K^\times \rvert$ in $\lvert L^\times \rvert$. The **residue degree of an extension** $L/K$ is $f = f(L/K) = [\ell : k]$, the degree of the residue fields.
:::

::: lean def:lext-ef
:::

For $K$ complete and $L/K$ finite, the absolute value of $L$ is unique, so $e$ and $f$ depend only on the fields. If both valuations are discrete, with the uniformizers $\pi$ and $\Pi$, then $\pi\mathcal{O}_L = \Pi^e\mathcal{O}_L$ and $v_L(x) = e\,v_K(x)$ for $x \in K$. So $e$ is the ramification index of the prime $\mathfrak{m}_L$ over $\mathfrak{m}_K$ as in T2. We know $ef \leq n$ for a finite extension of degree $n$ (@lem:lcmp-ef-bound).

::: theorem thm:lext-ef (The degree is $ef$) {lean="none: the proof needs the expansion in a uniformizer, which this library has not stated yet"}
Let $K$ be complete with a discrete valuation, and let $L$ be an extension of $K$ of finite degree $n$, with $e = e(L/K)$ and $f = f(L/K)$.

1. The valuation of $L$ is discrete, and $n = ef$.
2. Let $\Pi$ be a uniformizer of $L$, and let the classes of $w_1, \dots, w_f \in \mathcal{O}_L$ be a basis of $\ell$ over $k$. Then the elements $w_i\Pi^j$ with $1 \leq i \leq f$ and $0 \leq j < e$ are a basis of $\mathcal{O}_L$ over $\mathcal{O}_K$, and a basis of $L$ over $K$.
3. For all $y \in L^\times$ we have $v_K(N_{L/K}(y)) = f\,v_L(y)$.
:::

::: proof
The numbers $e$ and $f$ are finite, and the valuation of $L$ is discrete (@cor:lcmp-discrete-extension). We apply @prop:lcdv-larger-ring to $B = \mathcal{O}_L$. The element $\pi$ is not a zero divisor there, $\bigcap_n \pi^n\mathcal{O}_L = 0$, and $\Pi^e\mathcal{O}_L = \pi\mathcal{O}_L$. So the $ef$ elements $w_i\Pi^j$ are a basis of $\mathcal{O}_L$ over $\mathcal{O}_K$. Each element of $L$ is an element of $\mathcal{O}_L$ divided by a power of $\pi$, so they are a basis of $L$ over $K$. Hence $n = ef$.

For part 3 we write @eq:lext-extension with valuations: $\frac1n v_K(N_{L/K}(y))$ is the value at $y$ of the valuation that extends $v_K$, and this is $\frac1e v_L(y)$. So $v_K(N_{L/K}(y)) = \frac ne v_L(y) = f\,v_L(y)$.
:::

In A7 the integral closure of a discrete valuation ring in a finite extension is a finitely generated module if the extension is separable (@thm:intx-finite-closure). Here we did not need this hypothesis, because $K$ is complete.

::: corollary cor:lext-normalized (Normalized absolute values) {lean="none: the proof needs the formula n equal to ef for complete fields, which this library has not stated yet"}
Let $K$ be a local field and $L$ a finite extension of $K$. Then $L$ is a local field, and the normalized absolute values satisfy
$$ \lvert y \rvert_L = \lvert N_{L/K}(y) \rvert_K \quad \text{for all } y \in L . $$ {#eq:lext-normalized}
For $x \in K$ this gives $\lvert x \rvert_L = \lvert x \rvert_K^n$.
:::

::: proof
The field $L$ is complete with a discrete valuation, and $\ell$ has $q^f$ elements. By part 3 of the theorem, $\lvert y \rvert_L = q^{-fv_L(y)} = q^{-v_K(N_{L/K}(y))}$.
:::

So a finite extension $L$ of a local field $K$ has two natural absolute values. One keeps the values on $K$, and the other is the factor by which multiplication changes the Haar measure (@prop:lcmp-haar). They differ by the exponent $n$.

::: proposition prop:lext-tower (Towers) {lean="none: Mathlib has the tower rules for ideals of Dedekind domains, but not for extensions of valued fields"}
Let $K \subseteq L \subseteq M$ be nonarchimedean valued fields, each with the restriction of the absolute value of $M$. If $e$ and $f$ are finite for $M/K$, then $e(M/K) = e(M/L)e(L/K)$ and $f(M/K) = f(M/L)f(L/K)$.
:::

::: proof
The first rule is the rule for the index of subgroups $\lvert K^\times \rvert \subseteq \lvert L^\times \rvert \subseteq \lvert M^\times \rvert$. The second is the rule for degrees in the tower of the residue fields.
:::

::: example ex:lext-ef-six (A field of degree 6)
Let $L = \mathbb{Q}_2(\sqrt[3]2, \zeta)$ with $\zeta^2 + \zeta + 1 = 0$. The value group of $L$ contains $\frac13 = v(\sqrt[3]2)$, so $3$ divides $e$. The class of $\zeta$ in $\ell$ is a root of $x^2 + x + 1$, which is irreducible over $\mathbb{F}_2$. So $2$ divides $f$. The degree of $L$ is at most $6$, hence $e = 3$, $f = 2$ and the degree is $6$. By the theorem
$$ \mathcal{O}_L = \bigoplus_{j = 0}^{2} \bigl( \mathbb{Z}_2 \oplus \mathbb{Z}_2\zeta \bigr) \sqrt[3]2^{\,j} . $$
@fig:lext-ef shows the basis as a table. We found the ring of integers without a discriminant.
:::

::: figure fig:lext-ef {fig=t5-lext-ef width=0.8}
The basis $w_i\Pi^j$ of $\mathcal{O}_L$ for $L = \mathbb{Q}_2(\sqrt[3]2, \zeta)$, with $w_1 = 1$, $w_2 = \zeta$ and $\Pi = \sqrt[3]2$. The $e = 3$ rows are the levels $0$, $\frac13$, $\frac23$ of $v = v_K$. The $f = 2$ columns are a basis of $\mathbb{F}_4$ over $\mathbb{F}_2$. The next row has the level $1$, and it is $2$ times the first row.
:::

::: example ex:lext-uniformizer (Two elements on the same level)
Let $L = \mathbb{Q}_2(\sqrt2, \sqrt3)$. We look for $e$ and for a uniformizer. The elements $\sqrt2$ and $1 + \sqrt3$ are on the level $\frac12$ of $v = v_{\mathbb{Q}_2}$, since their norms from the quadratic fields are $-2$. Neither of them gives a new level, but their quotient is a unit
$$ u = \frac{1 + \sqrt3}{\sqrt2} , \qquad u^2 = 2 + \sqrt3 . $$
The residue field of $\mathbb{Q}_2(\sqrt3)$ is $\mathbb{F}_2$, because $e = 2$ there. So $u^2 \equiv 1$ and hence $u \equiv 1$. We look at $u - 1$. We have $(u - 1)(u + 1) = 1 + \sqrt3$, with the valuation $\frac12$, and the two factors differ by $2$, with the valuation $1$. If the valuations of the factors were different, the smaller one would be $1$, and the sum would be larger than $\frac12$. So both are $\frac14$.

Hence $4 \mid e$, and $[L : \mathbb{Q}_2] \leq 4$. So the degree is $4$, with $e = 4$, $f = 1$ and the uniformizer $\Pi = u - 1$. By @thm:lext-ef the elements $1, \Pi, \Pi^2, \Pi^3$ are a basis, and $\mathcal{O}_L = \mathbb{Z}_2[u]$. The ring $\mathbb{Z}_2[\sqrt2, \sqrt3]$ is smaller: each of its elements has the form $a + b\sqrt2 + c\sqrt3 + d\sqrt6$ with $a, b, c, d \in \mathbb{Z}_2$, and $u = \frac12(\sqrt2 + \sqrt6)$ is not of this form.

The method works in general. If two elements $x$ and $y$ are on the same level, then $x/y$ is a unit. We subtract a representative of its class and get an element of $\mathfrak{m}_L$. Its level can be new.
:::

## When $ef$ is smaller than $n$

The equality $n = ef$ can fail for two reasons. The first reason is that the absolute value of $K$ has several extensions to $L$. Then they share the degree, and @sec:lext-several counts them. The second reason is deeper.

::: definition def:lext-defect (Defect)
Let $K$ be a nonarchimedean valued field, and let $L$ be an extension of finite degree $n$ such that the absolute value of $K$ has exactly one extension to $L$. The **defect of an extension** $L/K$ is the number $\frac{n}{ef}$. The extension has no defect if this number is $1$.
:::

::: lean def:lext-defect
:::

@thm:lext-ef says that over a complete field with a discrete valuation there is no defect. Ostrowski proved a general result, which we state without a proof and do not use. The defect is always a power of the characteristic of $k$, and it is $1$ if $k$ has characteristic $0$ [@ostrowski1935]. The next two examples show that neither of the hypotheses "complete" and "discrete" can be left out.

::: example ex:lext-defect (A discrete valuation that is not complete)
Let $u \in \mathbb{F}_p[[t]]$ be transcendental over $\mathbb{F}_p(t)$. Such a series exists: the elements that are algebraic over $\mathbb{F}_p(t)$ are countably many, and $\mathbb{F}_p[[t]]$ is uncountable. Let
$$ K = \mathbb{F}_p(t, u^p) \subset L = \mathbb{F}_p(t, u) \subset \mathbb{F}_p((t)) , $$
with the valuation of $\mathbb{F}_p((t))$. The field $L$ is a field of rational functions in $u$ over $\mathbb{F}_p(t)$, so $[L : K] = p$.

- There is only one extension of the absolute value from $K$ to $L$: for $y \in L$ we have $y^p \in K$, so $\lvert y \rvert = \lvert y^p \rvert^{1/p}$ is determined.
- We have $e = 1$, since $t \in K$ and all valuations are integers.
- We have $f = 1$, since both residue fields lie between $\mathbb{F}_p$ and the residue field $\mathbb{F}_p$ of $\mathbb{F}_p((t))$.

So the defect is $p$. @fig:lext-defect shows that the valuation does not see the extension. The ring $\mathcal{O}_L$ is integral over $\mathcal{O}_K$, but it is not a finitely generated module. A finitely generated module without torsion over the principal ideal domain $\mathcal{O}_K$ is free. Its rank would be $p$, and $\mathcal{O}_L/t\mathcal{O}_L$ would have $p^p$ elements. But this quotient is $\mathbb{F}_p$.
:::

::: figure fig:lext-defect {fig=t5-lext-defect width=0.75}
The defect for $p = 3$. The fields $K = \mathbb{F}_3(t, u^3)$ and $L = \mathbb{F}_3(t, u)$ have the same levels $v = -1, 0, 1, 2$ and the same residue field with the three elements $0, 1, 2$. The degree is $3$, and $e = f = 1$.
:::

::: example ex:lext-defect-complete (A complete field with a dense value group)
Let $K_0$ be the union of the fields $\mathbb{F}_p((t^{1/p^m}))$ for $m \geq 0$, with $v(t) = 1$, and let $K$ be its completion. Let $L = K(y)$ with $y^p - y = \frac1t$. We show that $L/K$ has degree $p$ and defect $p$.

**No root in $K$, and more.** Let $c \in K$. We claim that $d = \frac1t - c^p + c$ is not in $\mathcal{O}_K$. Suppose that it is. Change $c$ by an element of $\mathcal{O}_K$. Then $d$ stays in $\mathcal{O}_K$, and we may suppose that $c \in \mathbb{F}_p((s))$ with $s = t^{1/p^m}$. Now $\frac1t = s^{-p^m}$. The elements $s^{-p^i}$ and $s^{-p^{i - 1}}$ differ by $c_i^p - c_i$ with $c_i = s^{-p^{i - 1}}$. So $s^{-1} = b^p - b + d'$ with $b \in \mathbb{F}_p((s))$ and $d' \in \mathbb{F}_p[[s]]$. If $b$ has a pole of order $j \geq 1$, then $b^p - b$ has a pole of order $pj \neq 1$. If $b$ has no pole, then $b^p - b$ has none. This is a contradiction.

**The degree.** If $y$ is a root, then the roots are $y, y + 1, \dots, y + p - 1$. If $x^p - x - \frac1t$ had a factor over $K$ of degree $m$ with $0 < m < p$, the sum of its roots would be $my$ plus an integer, and $y \in K$. So the degree is $p$.

**The index.** Each element of $K_0$ is a $p$-th power, so $v(K^\times) = p \cdot v(K^\times)$. For $x \in L^\times$ we have $p\,v(x) = v(N_{L/K}(x)) \in v(K^\times)$, so $v(x) \in v(K^\times)$. Hence $e = 1$.

**The residue degree.** The residue field of $K$ is $\mathbb{F}_p$. Let $\bar w$ generate $\ell$ over $\mathbb{F}_p$. Its minimal polynomial has degree $f$ and simple roots, and by @prop:lhen-newton a lift of it to $\mathcal{O}_K[x]$ has a root $w \in \mathcal{O}_L$ in the class $\bar w$. So $w$ has degree $f$ over $K$, and $f$ divides $p$. Suppose that $f = p$. Then $1, w, \dots, w^{p - 1}$ is a basis of $L$, and $\lvert \sum a_iw^i \rvert = \max \lvert a_i \rvert$, as in the proof of @lem:lcmp-ef-bound. Write $y = \sum a_iw^i$. For all $c \in K$ we have $\lvert y - a_0 \rvert = \max_{i \geq 1} \lvert a_i \rvert \leq \lvert y - c \rvert$. Take $c = \sum_{i = 1}^{m} t^{-1/p^i}$. The element $z = y - c$ satisfies $z^p - z = t^{-1/p^m}$, so $v(z) = -p^{-m - 1}$. For $m \to \infty$ we get $\lvert y - a_0 \rvert \leq 1$. So $(y - a_0)^p - (y - a_0) = \frac1t - a_0^p + a_0$ is in $\mathcal{O}_K$, against the first step. Hence $f = 1$.
:::

::: check chk:lext-ef
1. Find $e$, $f$ and a basis of $\mathcal{O}_L$ over $\mathbb{Z}_3$ for $L = \mathbb{Q}_3(\sqrt3, i)$.
2. Let $K$ be a local field and $L/K$ an extension of prime degree. Which pairs $(e, f)$ are possible?
3. In @ex:lext-defect replace $K$ and $L$ by their completions. What is the degree now?
:::
