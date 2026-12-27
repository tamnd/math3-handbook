---
title: Exercises
---

::: exercise exr:hsam-plane {level=1}
Show that the Hilbert function of $k[x, y]$ is $n + 1$, and find the Hilbert polynomial and the Hilbert series. Do the same for the ideal $(x, y)$ of $k[x, y]$, as a graded module.
:::

::: exercise exr:hsam-two-lines {level=1}
Show that the Hilbert series of $k[x, y]/(xy)$ is $(1 + t)/(1 - t)$. At which $n$ does the Hilbert function differ from the Hilbert polynomial?
:::

::: exercise exr:hsam-extra-point {level=1}
Show that the Hilbert function of $k[x, y]/(x^2, xy)$ is $1, 2, 1, 1$ and then $1$ in every degree. Find a homogeneous ideal of $k[x, y]$ whose quotient has the function $1, 2, 2, 1, 1, \dots$.
:::

::: exercise exr:hsam-cone {level=2}
Prove that $k[x, y, z]/(xz - y^2)$ has Hilbert function $2n + 1$ in two ways other than @eq:hsam-cone-basis: by the exact sequence of multiplication by $xz - y^2$, and by the recursion @eq:hsam-numerator for $(y^2)$. For the second, say why the quotients by $(xz - y^2)$ and by $(y^2)$ have the same function.
:::

::: exercise exr:hsam-node-cusp {level=2}
Let $A$ be the local ring at the origin of the node or of the cusp.

1. Show without @lem:hsam-lowest-form that $\mathfrak{m}^n = (x^n, x^{n - 1}y)$ for $n \ge 1$.
2. Show that $\ell(\mathfrak{m}^n/\mathfrak{m}^{n + 1}) = 2$ for $n \ge 1$, and deduce that $\ell(A/\mathfrak{m}^n) = 2n - 1$ for $n \ge 1$.
:::

::: exercise exr:hsam-independent {level=2}
Prove @prop:hsam-independent, and answer two more questions.

1. For polynomials $F, G \in \mathbb{Q}[n]$ with positive leading coefficients and $F(n) \le G(n)$ for large $n$, show that $\deg F \le \deg G$. Prove the proposition with it.
2. In $k[x, y]_{(x, y)}$ let $\mathfrak{q} = (x^2, y^2)$. Find the least $N$ with $\mathfrak{m}^N \subseteq \mathfrak{q}$.
3. Compute $\ell(A/\mathfrak{q}^n)$ for this $\mathfrak{q}$. Do $\chi_{\mathfrak{q}, A}$ and $\chi_{\mathfrak{m}, A}$ have the same leading coefficient?
:::

::: exercise exr:hsam-d-le-delta {level=2}
Prove @prop:hsam-d-le-delta directly, without Hilbert's theorem. Let $r$ elements generate the ideal of definition $\mathfrak{q}$. Bound $\ell(\mathfrak{q}^i/\mathfrak{q}^{i + 1})$ by $\ell(A/\mathfrak{q})$ times the number of monomials of degree $i$, and sum.
:::

::: exercise exr:hsam-cone-parameters {level=2}
Let $A$ be the local ring of the cone $xz = y^2$ at the origin.

1. Show that $(x, z)$ is a system of parameters and $(x, y)$ is not.
2. Show that $\mathfrak{q} = (x, z)$ satisfies $\mathfrak{m}^{n + 1} = \mathfrak{q}\mathfrak{m}^n$ for $n \ge 1$, and deduce that $e(\mathfrak{q}, A) = e(A)$.
:::

::: exercise exr:hsam-powers {level=2}
Let $\mathfrak{q}$ be an ideal of definition of $A$, let $d = \dim A$ and $a \ge 1$. Prove that $e(\mathfrak{q}^a, M) = a^d e(\mathfrak{q}, M)$. Deduce that $e(\mathfrak{q}, A) \le N^d e(A)$ if $\mathfrak{m}^N \subseteq \mathfrak{q}$.
:::

::: exercise exr:hsam-hilbert {level=3}
Prove @thm:hsam-hilbert in a second way, without series. Use @eq:hsam-difference and induction on the number $r$ of generators to show that $H_M$ is a polynomial for large $n$ of degree at most $r - 1$. Where does the proof use that the generators have degree $1$? What is true for $k[x, y]$ with $x$ in degree $1$ and $y$ in degree $2$?
:::

::: exercise exr:hsam-dim-le-d {level=3}
Prove @prop:hsam-dim-le-d for a domain $A$ with $d(A) = 1$, writing out each step, so that the only primes are $0$ and $\mathfrak{m}$. Then give the induction step for a general $A$. Why must one pass to $A/\mathfrak{p}_0$ before dividing by $x$?
:::

::: exercise exr:hsam-dimension {level=3}
Prove @thm:hsam-dimension from @prop:hsam-d-le-delta, @prop:hsam-dim-le-d and @thm:kpit-converse. Then show that the theorem gives back @thm:kpit-height: if a prime $\mathfrak{p}$ of a Noetherian ring $B$ is minimal over an ideal with $n$ generators, then $\operatorname{ht}(\mathfrak{p}) \le n$.
:::

::: exercise exr:hsam-order {level=3}
Let $f \in k[x, y]$ be nonzero of order $s \ge 1$, let $R = k[x, y]_{(x, y)}$ and $A = R/(f)$. Prove that $e(A) = s$ without the associated graded ring. Show that for $n \ge s$ multiplication by $f$ gives an exact sequence
$$ 0 \longrightarrow R/\mathfrak{M}^{n - s} \longrightarrow R/\mathfrak{M}^n \longrightarrow A/\mathfrak{m}^n \longrightarrow 0 , $$
and compute the lengths.
:::

::: exercise exr:hsam-associativity {level=3}
Let $A$ have dimension $d$, let $\mathfrak{q}$ be an ideal of definition and $M$ a finitely generated $A$-module. Prove that
$$ e(\mathfrak{q}, M) = \sum_{\mathfrak{p}} \ell_{A_{\mathfrak{p}}}(M_{\mathfrak{p}})\, e(\mathfrak{q}, A/\mathfrak{p}) , $$
where $\mathfrak{p}$ runs over the finitely many primes with $\dim A/\mathfrak{p} = d$. Use the chain of @prop:pdec-ass-finite. Test the formula on $k[x, y]/(x^2 y)$ at the origin.
:::

::: exercise exr:hsam-samuel-theory {level=4 source=samuel1951}
Samuel built intersection theory on the numbers $e(\mathfrak{q}, A)$. Read how he compares an ideal of definition with the ideals generated by systems of parameters. Let $k$ be infinite. Show by an example of your own, and then in general for the local rings of plane curves, that some parameter $u$ satisfies $e((u), A) = e(A)$.
:::

::: exercise exr:hsam-serre {level=4 source=serre1965}
For the reader who knows the Koszul complex from A10. Let $x_1, \dots, x_d$ be a system of parameters, $\mathfrak{q}$ its ideal, and $H_i$ the homology of the Koszul complex of $x_1, \dots, x_d$ on $M$. Serre shows that $e(\mathfrak{q}, M) = \sum_i (-1)^i \ell(H_i)$. Prove this for $d = 1$. Then read the general proof, and find where the Artin-Rees lemma enters.
:::

::: exercise exr:hsam-compute {level=2 compute=true}
Compute the Hilbert function of $k[x, y, z, w]$ modulo the minors $xz - y^2$, $xw - yz$, $yw - z^2$ up to degree $6$, and check it against $3n + 1$. Do it once by linear algebra: in degree $n$ find the rank of the products of the minors with the monomials of degree $n - 2$. Do it again by @alg:hsam-monomial for $(y^2, yz, z^2)$.
:::

::: exercise exr:hsam-lean {level=2 lean=true}
The series $p(t)/(1 - t)^d$ has coefficients that agree with one polynomial for large $n$. Prove this in Lean with Mathlib, where `invOneSubPow F d` stands for $1/(1 - t)^d$.

```lean
import Mathlib

example (F : Type*) [Field F] [CharZero F] (p : Polynomial F) (d : ℕ) :
    ∃! h : Polynomial F, ∃ N : ℕ, ∀ n > N,
      PowerSeries.coeff n (p * PowerSeries.invOneSubPow F d : PowerSeries F)
        = h.eval (n : F) := by
  sorry
```
:::

::: lean exr:hsam-lean
:::
