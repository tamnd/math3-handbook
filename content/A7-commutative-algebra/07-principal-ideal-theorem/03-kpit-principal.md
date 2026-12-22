---
title: The principal ideal theorem
---

One equation lowers the dimension by at most one. In the language of primes, this is **Krull's principal ideal theorem**.

::: theorem thm:kpit-principal (Krull's principal ideal theorem)
Let $A$ be a Noetherian ring, $x \in A$, and $\mathfrak{p}$ a prime ideal minimal over $(x)$. Then $\operatorname{ht}(\mathfrak{p}) \le 1$.
:::

::: lean thm:kpit-principal
:::

The proof uses the symbolic powers of Chapter 4 and the length of an Artinian local ring from Chapter 3.

::: proof
*Reduction to a local ring.* The ring $A_{\mathfrak{p}}$ is Noetherian by @prop:lclz-noetherian, and local with maximal ideal $\mathfrak{p} A_{\mathfrak{p}}$ by @prop:lclz-local. By @thm:lclz-prime-correspondence, its primes match the primes of $A$ inside $\mathfrak{p}$. So $\mathfrak{p} A_{\mathfrak{p}}$ is minimal over $(x/1)$, and it has the height of $\mathfrak{p}$ by @prop:lclz-height. Replacing $A$ by $A_{\mathfrak{p}}$, we may assume that $A$ is local with maximal ideal $\mathfrak{m} = \mathfrak{p}$.

*The plan.* After the reduction, let $\mathfrak{q} \subsetneq \mathfrak{m}$ be a prime. We show $\operatorname{ht}(\mathfrak{q}) = 0$ in four steps. (1) $A/(x)$ has finite length. (2) So the ideals $\mathfrak{q}^{(n)} + (x)$ stop. (3) Nakayama's lemma in $A$ removes $x$: the symbolic powers $\mathfrak{q}^{(n)}$ themselves stop. (4) Nakayama's lemma in $A_{\mathfrak{q}}$ shows that a power of $\mathfrak{q}A_{\mathfrak{q}}$ is $0$. Then a chain $\mathfrak{p}_0 \subsetneq \dots \subsetneq \mathfrak{p}_r = \mathfrak{m}$ has $r \le 1$, since $\mathfrak{p}_{r - 1}$ would otherwise have height at least $1$. Note that $x \notin \mathfrak{q}$, as $\mathfrak{m}$ is minimal over $(x)$.

*An Artinian ring.* Every prime of $A$ lies in $\mathfrak{m}$. So the only prime that contains $x$ is $\mathfrak{m}$, and $A/(x)$ is a Noetherian ring of dimension $0$. By @thm:nart-akizuki it is Artinian, and as a local ring it has finite length $\ell(A/(x))$ as an $A$-module, by @prop:nart-local-length.

*Symbolic powers.* Let $\mathfrak{q}^{(n)}$ be the symbolic powers of @def:pdec-symbolic-power. They decrease, and each is $\mathfrak{q}$-primary by @prop:pdec-symbolic. The ideals $J_n = \mathfrak{q}^{(n)} + (x)$ decrease too. Each $A/J_n$ is a quotient of $A/(x)$, so by @thm:flen-length-additive the lengths $\ell(A/J_n)$ increase and are bounded by $\ell(A/(x))$. Hence $\ell(J_n/J_{n + 1}) = 0$ for large $n$. Fix such an $n$, so that $J_n = J_{n + 1}$.

Let $a \in \mathfrak{q}^{(n)}$. Then $a = b + cx$ with $b \in \mathfrak{q}^{(n + 1)}$ and $c \in A$. So $cx = a - b$ lies in $\mathfrak{q}^{(n)}$. This ideal is $\mathfrak{q}$-primary and $x \notin \mathfrak{q}$, so $c \in \mathfrak{q}^{(n)}$. Thus
$$ \mathfrak{q}^{(n)} = \mathfrak{q}^{(n + 1)} + x \mathfrak{q}^{(n)} . $$
The finitely generated module $M = \mathfrak{q}^{(n)}/\mathfrak{q}^{(n + 1)}$ satisfies $M = xM \subseteq \mathfrak{m} M$. By Nakayama's lemma (A6, @thm:jrad-nakayama), $M = 0$ and $\mathfrak{q}^{(n)} = \mathfrak{q}^{(n + 1)}$.

*Back to a local ring.* Let $\iota : A \to A_{\mathfrak{q}}$. Then $\mathfrak{q}^{(n)} = \iota^{-1}(\mathfrak{q}^n A_{\mathfrak{q}})$, and by @lem:lclz-ideals the ideal $\mathfrak{q}^n A_{\mathfrak{q}}$ is the extension of $\mathfrak{q}^{(n)}$. The same holds for $n + 1$. So, with $\mathfrak{n} = \mathfrak{q} A_{\mathfrak{q}}$,
$$ \mathfrak{n}^n = \mathfrak{q}^{(n)} A_{\mathfrak{q}} = \mathfrak{q}^{(n + 1)} A_{\mathfrak{q}} = \mathfrak{n}^{n + 1} = \mathfrak{n} \cdot \mathfrak{n}^n . $$
Nakayama's lemma in the local ring $A_{\mathfrak{q}}$ gives $\mathfrak{n}^n = 0$. A nilpotent ideal lies in every prime, so $\mathfrak{n}$ is the only prime of $A_{\mathfrak{q}}$. Hence $\operatorname{ht}(\mathfrak{q}) = \dim A_{\mathfrak{q}} = 0$.
:::

::: example ex:kpit-symbolic-stop (The proof on an example)
Let $A = k[u, v]_{(u, v)}/(u^2 v)$, with the element $u + v$ in the role of $x$ and the prime $\mathfrak{q} = (u)$. Here $A/(u + v) \cong k[u]_{(u)}/(u^3)$ has length $3$, so $\mathfrak{m} = (u, v)$ is minimal over $(u + v)$. In $A_{\mathfrak{q}}$ the element $v$ is a unit, so $u^2 = 0$ there. Hence $\mathfrak{q}^{(1)} = (u)$, and for $n \ge 2$ the ideal $\mathfrak{q}^{(n)}$ is the kernel of $A \to A_{\mathfrak{q}}$, which is $(u^2)$. The ideals $\mathfrak{q}^{(n)} + (u + v)$ are $(u, v)$ for $n = 1$ and $(u^2, u + v)$ for $n \ge 2$, with quotients of length $1, 2, 2, \dots$. The last step gives $(\mathfrak{q}A_{\mathfrak{q}})^2 = 0$, so $\operatorname{ht}(\mathfrak{q}) = 0$.

Compare $k[u, v]_{(u, v)}$ with the element $v$ and $\mathfrak{q} = (u)$. There $\mathfrak{q}^{(n)} + (v) = (u^n, v)$ falls forever. The quotient by $(v)$ has infinite length, since $\mathfrak{m}$ is not minimal over $(v)$.
:::

In a domain the bound is reached.

::: proposition prop:kpit-principal-prime (Principal primes have height one)
Let $A$ be a Noetherian domain and $x \neq 0$ a nonunit. Every prime minimal over $(x)$ has height $1$. In particular, a nonzero principal prime of $A$ has height $1$.
:::

::: lean prop:kpit-principal-prime
:::

The proof is @exr:kpit-principal-prime. For a nonconstant $f$ in $A = k[x_1, \dots, x_n]$ over a field, the minimal primes of $(f)$ are the ideals $(g)$ for the irreducible factors $g$ of $f$. So @cor:nlst-polynomial-dimension already gives the conclusion there, and the zero set of $f$ is a union of hypersurfaces (@fig:kpit-hypersurface). The theorem reaches rings without unique factorization.

::: figure fig:kpit-hypersurface {fig=a7-kpit-hypersurface width=0.6}
The zero set of $f = z(x^2 + y^2 - 1)$ in $\mathbb{R}^3$. It has two components, the plane $z = 0$ and the cylinder $x^2 + y^2 = 1$, which meet in a circle. Both are surfaces, and the minimal primes $(z)$ and $(x^2 + y^2 - 1)$ of $(f)$ have height $1$.
:::

::: example ex:kpit-quadric-cone (A cone in four variables)
Let $A = k[x, y, z, w]/(xw - yz)$, a domain of dimension $3$ since $xw - yz$ is irreducible. The primes of $A$ that contain $x$ come from the primes of $k[x, y, z, w]$ that contain $(x, yz)$. So the minimal primes of $(x)$ in $A$ are $(x, y)$ and $(x, z)$, and both have height $1$ by @prop:kpit-principal-prime. In $k[x, y, z, w]$ they have height $2$. @sec:kpit-consequences shows that they are not principal in $A$.
:::

::: check chk:kpit-principal
1. In $\mathbb{Z}$, find the primes minimal over $(12)$ and their heights.
2. Let $A$ be a Noetherian ring and $x \in A$ nilpotent. Which primes are minimal over $(x)$, and what are their heights?
:::
