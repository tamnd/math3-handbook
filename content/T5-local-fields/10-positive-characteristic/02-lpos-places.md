---
title: The places of the rational function field
---

By @thm:labs-rational-places the places of $F = \mathbb{F}_q(t)$ are the monic irreducible polynomials $P$ and the place $\infty$. For $P$ of degree $d$ the residue field $A/(P)$ has $q^d$ elements, and $F_P \cong \mathbb{F}_{q^d}((X))$ with $P$ in the place of $X$ (@ex:lcdv-completion-function-field). At $\infty$ the residue field is $\mathbb{F}_q$, and $\frac1t$ is a uniformizer. We call $d$ the *degree* of the place $P$, and $\infty$ has the degree $1$.

All places are of the same kind. The substitution $t \mapsto \frac1t$ is an automorphism of $F$, and it exchanges $\infty$ with the place $t$. So $\infty$ is special only because we have chosen the ring $A$. For $\mathbb{Q}$ no automorphism exchanges the real place with a prime.

Now we look at quadratic extensions for odd $q$. Each of them is $F(\sqrt g)$ with a squarefree polynomial $g \in A$, because we may multiply $g$ by squares. We want to know what happens over each place. For $\mathbb{Q}(\sqrt m)$ the answer has a special case at the prime $2$. Here there is no such case.

::: proposition prop:lpos-quadratic (Places in a quadratic extension) {lean="none: Mathlib has no places of a quadratic extension of a rational function field"}
Let $q$ be odd, and let $g \in A$ be squarefree of degree $n \geq 1$ with the leading coefficient $c$. Let $L = F(\sqrt g)$.

1. If $P \mid g$, then there is one place of $L$ over $P$. It is ramified with $e = 2$.
2. If $P \nmid g$ and $g$ is a square modulo $P$, then there are two places over $P$, both with $e = f = 1$.
3. If $P \nmid g$ and $g$ is not a square modulo $P$, then there is one place over $P$, with $e = 1$ and $f = 2$.
4. If $n$ is odd, then $\infty$ is ramified. If $n$ is even, then there are two places over $\infty$ if $c$ is a square in $\mathbb{F}_q$, and one with $f = 2$ if not.
:::

::: proof
Let $v$ be a place of $F$. By @thm:lext-tensor the places of $L$ over $v$ belong to the irreducible factors of $x^2 - g$ over $F_v$. If $g$ is a square in $F_v$, there are two of them with $L_w = F_v$. Otherwise there is one, with $L_w = F_v(\sqrt g)$ of degree $2$.

Let $\pi$ be a uniformizer of $F_v$. We write $g = \pi^ru$ with a unit $u$. Up to a square $g$ is $u$ or $\pi u$. If $r$ is odd, then $\sqrt g$ has the valuation $\frac r2$, so $e = 2$. If $r$ is even, then $g$ is a square in $F_v$ exactly if $u$ is one. The residue characteristic is odd, so by Hensel's lemma $u$ is a square exactly if its class in the residue field is a square. If it is not a square, then $F_v(\sqrt u)$ is unramified of degree $2$ (@prop:lunr-quadratic).

For $v = P$ we have $r = 1$ if $P \mid g$, because $g$ is squarefree, and $r = 0$ with $u = g$ otherwise. For $v = \infty$ let $\pi = \frac1t$. Then $r = -n$, and $u = gt^{-n}$ has the class $c$.
:::

::: example ex:lpos-two-cubics (Two cubic polynomials over $\mathbb{F}_3$)
Let $q = 3$, and take $g_1 = t^3 - t$ and $g_2 = t^3 - t + 1$. For each $c \in \mathbb{F}_3$ we have $c^3 = c$. So $g_1(c) = 0$ and $g_2(c) = 1$ for all three $c$.

The polynomial $g_1$ is divisible by $t$, $t + 1$ and $t + 2$. These three places are ramified in $F(\sqrt{g_1})$, and so is $\infty$. In $F(\sqrt{g_2})$ the same three places split, because $1$ is a square, and $\infty$ is ramified.

For the places of degree $2$ we compute in fields with nine elements. Modulo $P = t^2 + 1$ we have $t^2 = -1$, so $g_1 \equiv -2t = t$. The class of $t$ has the order $4$ in a cyclic group of order $8$. So it is a square, and $P$ splits in $F(\sqrt{g_1})$. Further $g_2 \equiv t + 1$, and
$$ (t + 1)^2 = 2t , \qquad (t + 1)^4 = 4t^2 = -1 . $$
So $t + 1$ is not a square, and $P$ is inert in $F(\sqrt{g_2})$. The other two polynomials of degree $2$ give the same results. In @fig:lpos-splitting the two fields are side by side.
:::

::: figure fig:lpos-splitting {fig=t5-lpos-splitting width=0.95}
The places of $\mathbb{F}_3(t)$ of degree $1$ and $2$ in the extensions by $\sqrt{t^3 - t}$ and $\sqrt{t^3 - t + 1}$. A ramified place has one place over it with a thick line, a split place has two, and an inert place has one with an open circle. In the first field the places of degree $1$ do not split and those of degree $2$ do. In the second field it is the other way round, except for $\infty$.
:::

The proposition leaves out the case of a constant $g = c$. If $c$ is not a square in $\mathbb{F}_q$, then $F(\sqrt c) = \mathbb{F}_{q^2}(t)$. By the proof all places are unramified in it.

::: pitfall pit:lpos-unramified (Unramified everywhere)
The field $\mathbb{Q}$ has no extension of degree $n > 1$ in which all primes are unramified. This is a theorem of Minkowski. For $F$ this is false: $\mathbb{F}_{q^n}(t)$ is an extension of degree $n$ without a ramified place. We call it an extension by constants, and $\mathbb{Q}$ has nothing like it. So a theorem on number fields that uses Minkowski's theorem needs a new hypothesis when it goes to function fields.
:::

::: check chk:lpos-places
1. Which places of $\mathbb{F}_5(t)$ are ramified in the extension by $\sqrt{t^3 + t}$?
2. Let $q$ be odd. Find all quadratic extensions of $\mathbb{F}_q(t)$ in which only $t$ and $\infty$ are ramified.
3. Why does the proof need odd $q$? Find the two steps that use it.
:::
