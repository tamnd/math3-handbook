---
title: One generator for the integers
---

In the opening it was enough to look at one element, because $\mathcal{O}_L = \mathbb{Z}_2[\Pi]$. We now show that one element is enough in general.

::: theorem thm:lrmg-monogenic (One generator) {lean="none: the proof needs the largest unramified subfield and Eisenstein generators, which Mathlib does not have"}
Let $K$ be complete with a discrete valuation, and let $L/K$ be a finite extension with a separable residue extension $\ell/k$. Then there is an element $x \in \mathcal{O}_L$ with $\mathcal{O}_L = \mathcal{O}_K[x]$.
:::

::: proof
Let $e = e(L/K)$ and $f = f(L/K)$. The extension $\ell/k$ is finite and separable, so $\ell = k(\alpha)$ for some $\alpha$. Let $h \in \mathcal{O}_K[X]$ be a monic polynomial of degree $f$ whose reduction $\bar h(X)$ is the minimal polynomial of $\alpha$. Choose $a \in \mathcal{O}_L$ in the class $\alpha$. Then $\overline{h(a)} = \bar h(\alpha) = 0$, so $v_L(h(a)) \geq 1$.

*There is an $x$ in the class $\alpha$ with $v_L(h(x)) = 1$.* If $v_L(h(a)) = 1$, take $x = a$. If not, let $\Pi$ be a uniformizer of $L$ and $x = a + \Pi$. By Taylor's formula
$$ h(a + \Pi) \equiv h(a) + h'(a)\Pi \equiv h'(a)\Pi \pmod{\Pi^2} . $$
The class of $h'(a)$ is $\bar h'(\alpha)$, and this is not $0$ because $\alpha$ is separable over $k$. So $h'(a)$ is a unit, and $v_L(h(x)) = 1$.

*This $x$ is a generator.* The element $h(x)$ is a uniformizer of $L$, and the classes $1, \alpha, \dots, \alpha^{f - 1}$ of the powers of $x$ are a basis of $\ell$ over $k$. By part 2 of @thm:lext-ef the elements
$$ x^ih(x)^j , \qquad 0 \leq i < f , \quad 0 \leq j < e , $$ {#eq:lrmg-basis}
are a basis of $\mathcal{O}_L$ over $\mathcal{O}_K$. All of them lie in $\mathcal{O}_K[x]$.
:::

The proof does not need that $L/K$ is separable or Galois. For the two pure cases we know the generator already: a unit whose class generates $\ell$ in the unramified case (@thm:lunr-unramified), and any uniformizer in the totally ramified case (@thm:lunr-eisenstein). The theorem joins them in one element.

::: example ex:lrmg-monogenic (A generator for a mixed extension)
Let $K = \mathbb{Q}_3$ and $L = \mathbb{Q}_3(i, \sqrt3)$ with $i^2 = -1$. Here $e = 2$, $f = 2$, and $\ell = \mathbb{F}_9 = \mathbb{F}_3(\alpha)$ with the class $\alpha$ of $i$. We take $h(X) = X^2 + 1$. For $a = i$ we have $h(a) = 0$, so $a$ is not a generator: $\mathbb{Z}_3[i]$ is the ring of integers of the unramified part only. We take $x = i + \sqrt3$. Then
$$ h(x) = (i + \sqrt3)^2 + 1 = 3 + 2i\sqrt3 , \qquad v_L(h(x)) = 1 . $$
So $\mathcal{O}_L = \mathbb{Z}_3[i + \sqrt3]$. The minimal polynomial of $x$ follows from $x^2 - 2 = 2i\sqrt3$. It is
$$ (x^2 - 2)^2 + 12 = x^4 - 4x^2 + 16 . $$
Modulo $3$ this is $(x^2 + 1)^2$, that is $\bar h(x)^e$. This is always so, because all conjugates of $x$ have classes that are conjugates of $\alpha$.
:::

::: pitfall pit:lrmg-monogenic (Where one element is not enough)
Two hypotheses are necessary.

*The field must be complete.* The ring of integers of a number field need not have a power basis. In Dedekind's cubic field each index is even, because $2$ splits completely (@prop:ramk-no-power-basis). In the completions at the three places over $2$ there is no problem: each of them is $\mathbb{Q}_2$.

*The residue extension must be separable.* Let $k = \mathbb{F}_p(s, t)$ with two variables $s, t$, let $\ell = k(\sqrt[p]s, \sqrt[p]t)$, and take $K = k((u))$ and $L = \ell((u))$. Then $f(L/K) = p^2$. The $p$-th power of each element of $\ell$ lies in $k$, so no element of $\ell$ has a degree larger than $p$ over $k$. If $\mathcal{O}_L = \mathcal{O}_K[x]$, then the class of $x$ would generate $\ell$ over $k$. So there is no such $x$.
:::

For a local field the residue field is finite, and each finite extension of it is separable. So @thm:lrmg-monogenic holds for each finite extension of a local field, also in characteristic $p$.

From now on we use one generator to measure automorphisms.

::: lemma lem:lrmg-one-element (One element measures) {lean="none: the proof is long and is left to a later pass"}
Let $L/K$ be a finite Galois extension with the group $G$, and let $\mathcal{O}_L = \mathcal{O}_K[x]$. Then for $\sigma \in G$ and $y \in \mathcal{O}_L$
$$ v_L(\sigma(y) - y) \geq v_L(\sigma(x) - x) . $$ {#eq:lrmg-one-element}
:::

::: proof
Let $y = r(x)$ with $r \in \mathcal{O}_K[X]$. Then $\sigma(y) - y = r(\sigma(x)) - r(x)$. For each power, $\sigma(x) - x$ divides $\sigma(x)^j - x^j$ in $\mathcal{O}_L$. So $\sigma(x) - x$ divides $\sigma(y) - y$.
:::

::: check chk:lrmg-monogenic
1. Is $\mathcal{O}_L = \mathbb{Z}_3[i\sqrt3]$ for the field $L$ of @ex:lrmg-monogenic? Is it $\mathbb{Z}_3[i + 3]$?
2. Find a generator of the ring of integers of $\mathbb{Q}_2(\zeta_3, \sqrt2)$ over $\mathbb{Z}_2$.
3. Let $\ell/k$ be separable and $e(L/K) = 1$. Which step of the proof of @thm:lrmg-monogenic is not necessary?
:::
