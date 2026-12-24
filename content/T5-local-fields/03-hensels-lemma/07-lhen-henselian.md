---
title: Henselian rings
---

Completeness was used in this chapter for one purpose, to make sequences converge. The results themselves speak only of roots and factors. Which rings have these results without being complete?

::: definition def:lhen-henselian (Henselian rings)
Let $A$ be a commutative local ring with maximal ideal $\mathfrak{m}$ and residue field $k$. It is a **henselian ring** if for every monic $f \in A[x]$ each simple root of $\bar f$ in $k$ is the reduction of a root of $f$ in $A$. A nonarchimedean absolute value on a field $K$ is henselian if its valuation ring $\mathcal{O}_K$ is a henselian ring.
:::

::: lean def:lhen-henselian
:::

The lifted root is unique in every local ring. If $b$ and $b + h$ are roots with $h \in \mathfrak{m}$ and $f'(b)$ is a unit, then $0 = f(b + h) = h(f'(b) + gh)$ with $g \in A$, and the second factor is a unit.

Every complete local ring is henselian by @prop:acmp-hensel of A7. The valuation ring of a complete field is henselian by @prop:lhen-newton, for a dense value group too. The ring $\mathbb{Z}_{(p)}$ is not henselian. The polynomial $x^2 + x + p$ has the simple roots $0$ and $-1$ modulo $p$. It has no rational root, because its discriminant $1 - 4p$ is negative.

::: theorem thm:lhen-henselian (Forms of the henselian property) {lean="none: Mathlib has henselian local rings with the form for simple roots, but not the other forms of the theorem"}
Let $K$ be a field with a nonarchimedean absolute value and with the valuation ring $\mathcal{O}$. The following are equivalent.

1. $\mathcal{O}$ is henselian.
2. Let $f \in \mathcal{O}[x]$ be monic, and let $\bar f = g_1h_1$ with monic coprime $g_1, h_1 \in k[x]$. Then there are monic $g, h \in \mathcal{O}[x]$ with $f = gh$, $\bar g = g_1$ and $\bar h = h_1$.
3. Let $f \in \mathcal{O}[x]$ and $a \in \mathcal{O}$ with $\lvert f(a) \rvert < \lvert f'(a) \rvert^2$. Then $f$ has a root $\xi \in \mathcal{O}$ with $\lvert \xi - a \rvert < \lvert f'(a) \rvert$.
:::

::: proof
*Plan.* From (2) and from (3) we get (1) at once. For (1) $\Rightarrow$ (3) we change the variable. For (1) $\Rightarrow$ (2) we factor over the completion and show that the coefficients of the factors lie in $K$. For this we build from $f$ polynomials with a simple root modulo $\mathfrak{m}$.

*(2) $\Rightarrow$ (1).* If $\alpha$ is a simple root of $\bar f$, then $\bar f = (x - \alpha)h_1$ with coprime factors. The factor $g$ over $x - \alpha$ has degree $1$ and gives the root.

*(3) $\Rightarrow$ (1).* If $a$ represents a simple root, then $\lvert f(a) \rvert < 1 = \lvert f'(a) \rvert^2$.

*(1) $\Rightarrow$ (3).* Put $\delta = f'(a)$ and $f(a) = c\delta^2$ with $\lvert c \rvert < 1$. If $c = 0$, take $\xi = a$. Otherwise we expand $f(a + \delta y)$ in powers of $y$. The coefficient of $y^i$ is in $\delta^i\mathcal{O}$, so
$$ f(a + \delta y) = \delta^2\Bigl( c + y + \sum_{i = 2}^{n} e_iy^i \Bigr) , \qquad e_i \in \mathcal{O} , \quad n \geq 2 . $$
We put $y = c/w$, multiply the bracket by $w^n/c$, and get the monic polynomial
$$ G(w) = w^n + w^{n - 1} + \sum_{i = 2}^{n} e_ic^{i - 1}w^{n - i} \in \mathcal{O}[w] . $$ {#eq:lhen-reversed}
Its reduction is $w^{n - 1}(w + 1)$, with the simple root $-1$. By (1) it has a root $w \equiv -1$, and $w$ is a unit. So $\xi = a + \delta c/w$ is a root of $f$ with $\lvert \xi - a \rvert = \lvert \delta c \rvert < \lvert \delta \rvert$.

*(1) $\Rightarrow$ (2).* If the absolute value is trivial, then $\mathcal{O} = k$ and nothing is to prove. Let it be nontrivial. Then $\mathfrak{m}$ is infinite. Let $\hat K$ be the completion, with the valuation ring $\hat{\mathcal{O}}$. It has the same residue field $k$ by @prop:lcmp-invariants. By @thm:lhen-factorization there are monic $g, h \in \hat{\mathcal{O}}[x]$ with $f = gh$, $\bar g = g_1$ and $\bar h = h_1$. We show $g \in K[x]$.

Let $d = \deg f$, $m = \deg g$, and let $\alpha_1, \dots, \alpha_d$ be the roots of $f$ in an algebraic closure of $\hat K$. For $w \in \mathcal{O}[x]$ put
$$ F_w(T) = \prod_{S} \Bigl( T - \prod_{i \in S} w(\alpha_i) \Bigr) , $$ {#eq:lhen-resolvent}
where $S$ runs over the subsets of $\{1, \dots, d\}$ with $m$ elements. The coefficients of $F_w$ are symmetric in the $\alpha_i$. So they are polynomials with integer coefficients in the coefficients of $f$ and $w$, and $F_w \in \mathcal{O}[T]$. The same formula with the roots of $\bar f$ gives the reduction $\bar F_w$.

The polynomials $g_1$ and $h_1$ are coprime. So there is $u \in \mathcal{O}[x]$ with $\bar u \equiv 1$ modulo $g_1$ and $\bar u \equiv 0$ modulo $h_1$. For $c \in \mathfrak{m}$ let $w = u \cdot (1 + cx)$. Then $\bar w = \bar u$ has the value $1$ at the $m$ roots of $g_1$ and $0$ at the $d - m$ roots of $h_1$. A product over $S$ is $1$ if $S$ consists of the roots of $g_1$, and $0$ for all other $S$. So
$$ \bar F_w(T) = (T - 1)\,T^{N - 1} , \qquad N = \binom dm . $$
By (1) there is a root $\theta \in \mathcal{O}$ of $F_w$ with $\theta \equiv 1$. In $\hat{\mathcal{O}}$ we know another root of $F_w$ with the reduction $1$, the product over the roots of $g$, which is $\operatorname{Res}(g, w)$. A simple root has only one lift, so
$$ \rho(c) := \operatorname{Res}(g, w) = \operatorname{Res}(g, u)\prod_{g(\alpha) = 0}(1 + c\alpha) \in \mathcal{O} . $$ {#eq:lhen-rho}

For $c = 0$ this says that $\rho(0) = \operatorname{Res}(g, u)$ is in $\mathcal{O}$, and it is a unit. So
$$ \frac{\rho(c)}{\rho(0)} = 1 + s_1c + s_2c^2 + \dots + s_mc^m \in \mathcal{O} \qquad \text{for every } c \in \mathfrak{m} , $$
where the $s_i$ are the elementary symmetric functions of the roots of $g$. We take $m + 1$ different elements $c \in \mathfrak{m}$. The Vandermonde system for the coefficients $1, s_1, \dots, s_m$ has all its entries in $K$, so all $s_i$ lie in $K$. They are the coefficients of $g$ up to sign, so $g \in K[x]$. By division $h \in K[x]$. The coefficients lie in $\hat{\mathcal{O}} \cap K = \mathcal{O}$.
:::

So each result of this chapter that follows from Newton's condition for one unknown holds for henselian absolute values: @prop:lhen-roots-of-unity for a finite residue field, @prop:lhen-powers and part 1 of @prop:lhen-smooth.

## A henselian ring that is not complete

::: proposition prop:lhen-algebraic (Algebraic $p$-adic integers) {lean="none: the proof is long and is left to a later pass"}
Let $A$ be the set of all elements of $\mathbb{Z}_p$ that are algebraic over $\mathbb{Q}$. Then $A$ is a henselian discrete valuation ring with maximal ideal $pA$ and residue field $\mathbb{F}_p$, and $A$ is not complete.
:::

::: proof
The elements of $\mathbb{Q}_p$ that are algebraic over $\mathbb{Q}$ form a field $K_0$, and $A = K_0 \cap \mathbb{Z}_p$ is its valuation ring for the restricted absolute value. The value group is that of $\mathbb{Q}_p$, since $p \in K_0$. The residue field is $\mathbb{F}_p$, since $\mathbb{Z} \subseteq A$.

Let $f \in A[x]$ be monic with a simple root modulo $p$. By @thm:padl-hensel it lifts to a root $\xi \in \mathbb{Z}_p$. The element $\xi$ is algebraic over $K_0$, and $K_0$ is algebraic over $\mathbb{Q}$, so $\xi$ is algebraic over $\mathbb{Q}$ and lies in $A$. So $A$ is henselian.

There are only countably many algebraic elements, and $\mathbb{Z}_p$ is not countable. So $A \neq \mathbb{Z}_p$. The set $A$ contains $\mathbb{Z}$, which is dense in $\mathbb{Z}_p$. A complete subset that contains $\mathbb{Z}$ would be closed and equal to $\mathbb{Z}_p$, so $A$ is not complete.
:::

@fig:lhen-henselian compares three rings for $p = 7$. The ring $\mathbb{Z}_{(7)}$ contains the root of $3x - 1$, and only $A$ and $\mathbb{Z}_7$ contain the roots of $x^2 - 2$. The number $\sum_n 7^{n!}$ lies in $\mathbb{Z}_7$. It is not algebraic, by the argument of Liouville (@exr:lhen-liouville). So $A$ does not contain it.

::: figure fig:lhen-henselian {fig=t5-lhen-henselian width=0.95}
Three rings with the same residue field $\mathbb{F}_7$: the localization of $\mathbb{Z}$ at $7$, the ring $A$ of the algebraic elements of $\mathbb{Z}_7$, and $\mathbb{Z}_7$. Each line names a polynomial with a root that lies in this ring and in no smaller one of the three. The two columns say if the ring is henselian and if it is complete.
:::

Every henselian ring between $\mathbb{Z}_{(p)}$ and $\mathbb{Z}_p$ contains $A$. This is a theorem [@nagata1962], and we do not need it. The ring $A$ is called the henselization of $\mathbb{Z}_{(p)}$. Algebraic geometry uses henselizations because their elements are algebraic, so they come from finite extensions, while completions lose this.

::: pitfall pit:lhen-monic-needed (Integral roots and all roots)
Statement (2) of @thm:lhen-henselian is about monic polynomials, and @thm:lhen-factorization is about all $f$ with $\bar f \neq 0$. Do not read (1) as a claim on every root. The polynomial $(x - 1)(x^2 - 5)$ over $\mathbb{Z}_5$ has the reduction $(x - 1)x^2$. The simple root $1$ lifts, but the double root $0$ is not the reduction of a root in $\mathbb{Z}_5$.
:::

::: check chk:lhen-henselian
1. Is a field a henselian ring?
2. Show that $\mathbb{Z}_{(2)}$ does not satisfy (3) of @thm:lhen-henselian, with a polynomial $x^2 - c$.
3. Does the ring $A$ of @prop:lhen-algebraic for $p = 7$ contain a square root of $2$, of $3$ and of $15$?
:::
