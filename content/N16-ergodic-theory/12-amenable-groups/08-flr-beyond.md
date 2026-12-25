---
title: Beyond one map
---

Now we see an action of $\mathbb{Z}^2$ that is mixing, although three sets far from each other can stay dependent. Rokhlin asked in 1949 whether this can happen for one map, and the question was still open in 2006 [@delarue2006b].

## Ledrappier's action

Color each point of $\mathbb{Z}^2$ with $0$ or $1$ such that each small triangle has an even sum: $X$ is the set of the $x \in \{0, 1\}^{\mathbb{Z}^2}$ for which $x_{i,j} + x_{i+1,j} + x_{i,j+1}$ is even for all $i, j$ (@fig:flr-ledrappier). Two bits of a triangle give the third. The row $j + 1$ follows from the row $j$, so the bits $x_{i,0}$ with $i \in \mathbb{Z}$ determine all rows above. If we know the row $j + 1$, then one bit $x_{0,j}$ gives the whole row $j$, to the right and to the left. So the bits $x_{0,j}$ with $j < 0$ determine the rows below. These bits $x_{i,0}$ and $x_{0,j}$ are the *free* bits: each choice of them gives exactly one point of $X$. Let $\mu$ be the probability on $X$ for which the free bits are independent and fair. The shifts $(T_ux)_v = x_{u+v}$ map $X$ onto itself.

Now we translate sums of bits into algebra. Let $\mathbb{F}_2$ be the field with the elements $0$ and $1$, and let $\mathbb{F}_2(a)$ be the field of the rational functions in one variable $a$. We give the place $u = (i, j)$ the value $p_u = a^i(1 + a)^j$. For a finite $S \subset \mathbb{Z}^2$ let $p_S \in \mathbb{F}_2(a)$ be the sum of the $p_u$ with $u \in S$, and let $\varphi_S(x)$ be the sum of the $x_u$ with $u \in S$ modulo $2$. For the small triangle at the origin the sum is $1 + a + (1 + a) = 0$.

::: lemma lem:flr-ledrappier-sums (Sums of bits)
If $p_S = 0$, then $\varphi_S = 0$ on $X$. If $p_S \ne 0$, then $\varphi_S$ takes each of the values $0$ and $1$ with the probability $\frac12$.
:::

::: proof
Each bit $x_u$ is a sum modulo $2$ of finitely many free bits. We find it by repeated use of the rule $x_{i,j} + x_{i+1,j} + x_{i,j+1} = 0$. The values satisfy the same rule, $p_{i,j} + p_{i+1,j} + p_{i,j+1} = 0$. So there is a finite set $W$ of free places with $\varphi_S = \varphi_W$ on $X$ and $p_S = p_W$.

The values of the free places are $a^i$ for $i \in \mathbb{Z}$ and $(1 + a)^j$ for $j < 0$. No sum of one or more (finitely many) different ones is $0$. If a power $(1 + a)^j$ with $j < 0$ occurs, the sum has a pole at $a = 1$. If not, it is a sum of different powers of $a$. So $p_W = 0$ exactly if $W$ is empty. In this case $\varphi_W = 0$. If $W$ is not empty, then $\varphi_W$ is a sum modulo $2$ of independent fair bits, so it is a fair bit.
:::

::: proposition prop:flr-ledrappier (Ledrappier)
The shifts $T_u$ on $X$ are an action of $\mathbb{Z}^2$ that keeps $\mu$, and the action is mixing. For $A = \{ x \in X : x_{0,0} = 0 \}$ and all $n \ge 0$
$$ \mu \big( A \cap T_{(2^n, 0)}^{-1}A \cap T_{(0, 2^n)}^{-1}A \big) = \frac14 , \qquad \text{but} \qquad \mu(A)^3 = \frac18 . $$ {#eq:flr-quarter}
So the action is not *mixing of order $3$*: for this the measure of $A \cap T_u^{-1}B \cap T_v^{-1}C$ would have to tend to $\mu(A)\mu(B)\mu(C)$ for all sets, when $u$, $v$ and $u - v$ leave each finite set.
:::

::: proof
*Bits at several places.* Let $u_1, \dots, u_m$ be places for which each nonempty subset $S$ has $p_S \ne 0$. We claim that the bits $x_{u_1}, \dots, x_{u_m}$ are independent and fair. Let $e \in \{0, 1\}^m$. The indicator function of $x_{u_k} = e_k$ is $\frac12(1 + (-1)^{x_{u_k} + e_k})$. We multiply these $m$ functions and integrate. By the lemma all terms with a nonempty subset give $0$, and $2^{-m}$ is left. This is the claim.

*The shifts keep $\mu$.* Let $w_1, \dots, w_m$ be free places and $u = (i, j)$. For a nonempty set $S$ of them, the set $S + u$ has the value $a^i(1 + a)^jp_S \ne 0$. So the bits of $T_ux$ at the free places, which are the bits of $x$ at $w_k + u$, are again independent and fair. The free bits determine the point, so the law of $T_ux$ is $\mu$.

*Mixing.* Let $\chi_S = (-1)^{\varphi_S}$. By the lemma $\int \chi_S \, d\mu$ is $1$ for $p_S = 0$ and $0$ for $p_S \ne 0$. Take finite sets $S$ and $S'$ and $u = (i, j)$. The function $\chi_S \cdot \chi_{S'} \circ T_u$ is $(-1)^{\varphi_S + \varphi_{S' + u}}$, so its integral is $1$ if $p_S = a^i(1 + a)^j p_{S'}$, and else it is $0$. If $p_S$ or $p_{S'}$ is $0$, then the integral is $\int \chi_S \, d\mu \int \chi_{S'} \, d\mu$ for all $u$. If both are not $0$, then this equation has at most one solution $(i, j)$, because $a^i(1 + a)^j = 1$ only for $i = j = 0$. So for all $u$ but one the integral is $0 = \int \chi_S \, d\mu \int \chi_{S'} \, d\mu$. The indicator functions of the sets that depend on finitely many bits are linear combinations of the functions $\chi_S$. With @lem:wmx-pi-dense we get @eq:flr-mixing for all sets, as in the proof of @prop:flr-bernoulli.

*Three sets.* In $\mathbb{F}_2(a)$ we have $(1 + a)^2 = 1 + a^2$, and so $(1 + a)^{2^n} = 1 + a^{2^n}$. Hence the places $(0, 0)$, $(2^n, 0)$ and $(0, 2^n)$ have the values $1$, $a^{2^n}$ and $1 + a^{2^n}$ with the sum $0$. By the lemma
$$ x_{0,0} + x_{2^n,0} + x_{0,2^n} \text{ is even for all } x \in X . $$ {#eq:flr-big-triangle}
So the set in @eq:flr-quarter is given by $x_{0,0} = 0$ and $x_{2^n,0} = 0$. These two bits are independent and fair, since $1$, $a^{2^n}$ and $1 + a^{2^n}$ are not $0$. The measure is $\frac14$.
:::

::: figure fig:flr-ledrappier {fig=n16-flr-ledrappier width=0.7}
A square of side $64$ in a point of Ledrappier's system. The bits $1$ are dark. At the corners of the triangle of side $16$ the sum is even, and so it is for each triangle of this form with a side $2^n$, at each place.
:::

Ledrappier found this action in 1978 [@ledrappier1978]. An $n \times n$ square of $x$ is determined by $2n - 1$ of its $n^2$ bits (@exr:flr-ledrappier-patterns). So it carries almost no information per point.

## Four theorems without proof

No proof in this volume uses these results. The first one follows from recurrence for commuting maps (@exr:fmr-commuting).

::: theorem thm:flr-szemeredi-zd (Furstenberg and Katznelson, stated)
Let $E \subseteq \mathbb{Z}^d$, and suppose that for some $\delta > 0$ there are cubes $c + [0, N)^d$ with arbitrarily large $N$ that contain at least $\delta N^d$ points of $E$. Then for each finite $V \subset \mathbb{Z}^d$ there are $c \in \mathbb{Z}^d$ and $n \ge 1$ with $c + nv \in E$ for all $v \in V$ [@furstenbergkatznelson1978].
:::

For a finite partition $\xi$ of $X$ and a finite $F \subseteq \Gamma$ let $\xi^F$ be the join of the partitions $T_g^{-1}\xi$ with $g \in F$. For $\Gamma = \mathbb{Z}$ and $F = [0, n)$ this is $\xi_0^{n-1}$ in Chapter 8.

::: theorem thm:flr-entropy (Ornstein and Weiss, stated)
Let $\Gamma$ be an infinite countable amenable group.

1. For each action that keeps a probability measure, and each finite partition $\xi$, the limit $h(\xi) = \lim_n \frac{1}{\lvert F_n \rvert} H(\xi^{F_n})$ exists for each Følner sequence. It does not depend on the sequence [@ornsteinweiss1987].
2. Take two finite laws $p$ and $q$ with the same entropy $H(p) = H(q)$. The shifts on the independent colorings of $\Gamma$ with the laws $p$ and $q$ are isomorphic [@ornsteinweiss1987].
:::

For such a $\Gamma$ a factor cannot have more entropy than the system, as for one map (@prop:kse-invariant). For the free group the shift with two fair colors has the shift with four fair colors as a factor [@ornsteinweiss1987].

Bowen found an entropy for a larger class. A countable group is *sofic* if for each finite $K \subseteq \Gamma$ and $\varepsilon > 0$ there are a finite nonempty set $D$ and permutations $\sigma_g$ of $D$ for $g \in \Gamma$ as follows. At least $(1 - \varepsilon)\lvert D \rvert$ points $v \in D$ satisfy $\sigma_g\sigma_hv = \sigma_{gh}v$ for all $g, h \in K$ and $\sigma_gv \ne \sigma_hv$ for all $g \ne h$ in $K$. The amenable groups and the free groups are sofic.

::: theorem thm:flr-sofic (Bowen, stated)
Let $\Gamma$ be a countable sofic group, and let $p$ and $q$ be two finite laws. If the shifts on the independent colorings of $\Gamma$ with the laws $p$ and $q$ are isomorphic, then $H(p) = H(q)$ [@bowenl2010, Theorem 1.1].
:::

So for the free group the shifts with two and with four fair colors are not isomorphic.

The last theorem keeps only the orbits.

::: theorem thm:flr-orbits (Dye, Ornstein and Weiss, stated)
Let $\Gamma$ and $\Lambda$ be infinite countable amenable groups. Let each act ergodically on a standard space without atoms and keep its probability measure. Suppose also that almost no point is fixed by some $T_g$ with $g \ne 1$. Then there is an isomorphism of the two measure spaces, up to null sets, that maps almost every orbit of $\Gamma$ onto an orbit of $\Lambda$ [@dye1959; @ornsteinweiss1980].
:::

So the orbits of an irrational rotation and of a Bernoulli shift look the same.

::: check chk:flr-beyond
1. Compute the row $j = 1$ and the row $j = 2$ of a point of $X$ from the row $j = 0$. Which three bits show the case $n = 1$ of @eq:flr-big-triangle?
2. Is the measure of the set in @eq:flr-quarter also $\frac14$ if we replace $2^n$ by $3$?
:::
