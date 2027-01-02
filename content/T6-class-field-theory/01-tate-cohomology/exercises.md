---
title: Exercises
---

::: exercise exr:tcoh-trivial-module {level=1}
Let $G$ have order $n$, and let $A$ be an abelian group with the trivial action. Show that $\widehat{H}^0(G, A) = A/nA$ and $\widehat{H}^{-1}(G, A) = A[n] = \{a : na = 0\}$.
:::

::: exercise exr:tcoh-complex-norm {level=1}
Let $G = \{1, \tau\}$ act on the additive group $\mathbb{C}$ by complex conjugation. Here $N_G$ is the trace $z \mapsto z + \bar z$. Find $\widehat{H}^0(G, \mathbb{C})$ and $\widehat{H}^{-1}(G, \mathbb{C})$ directly from @def:tcoh-tate-low, and compare with @cor:tcoh-additive.
:::

::: exercise exr:tcoh-rationals {level=2}
Show that $\widehat{H}^q(G, \mathbb{Q}) = 0$ for all $q$, where $\mathbb{Q}$ has the trivial action. Then show that $\widehat{H}^q(G, \mathbb{Q}/\mathbb{Z}) \cong \widehat{H}^{q+1}(G, \mathbb{Z})$, and deduce that $H^2(G, \mathbb{Z}) \cong \operatorname{Hom}(G, \mathbb{Q}/\mathbb{Z})$.
:::

::: exercise exr:tcoh-minus-two {level=2}
Find $\widehat{H}^{-2}(G, \mathbb{Z})$ for $G = S_3$ and for $G = Q_8$, and compare with the table of @sec:tcoh-computing.
:::

::: exercise exr:tcoh-f16 {level=2 compute=true}
Let $\mathbb{F}_{16} = \mathbb{F}_2[a]$ with $a^4 = a + 1$. Write a program that lists the $\theta \in \mathbb{F}_{16}$ that give a normal basis over $\mathbb{F}_2$. Check that there are $8$ of them, and check by hand that $\theta = a^3$ is one of them.
:::

::: exercise exr:tcoh-permutation {level=2}
Let $G$ be cyclic and $H$ a subgroup. Show that $\mathbb{Z}[G/H] \cong \operatorname{Coind}_H^G \mathbb{Z}$, and deduce $h(\mathbb{Z}[G/H]) = \lvert H \rvert$.
:::

::: exercise exr:tcoh-abelian-transfer {level=2}
Let $G$ be abelian and $H$ a subgroup. Show with @eq:tcoh-transfer that $\operatorname{Ver}(g) = g^{[G : H]}$.
:::

::: exercise exr:tcoh-odd-degrees {level=3}
Let $G$ be cyclic. Show that $\widehat{H}^q(G, \mathbb{Z}) = 0$ for every odd $q$. Show that $\widehat{H}^{-3}((\mathbb{Z}/2)^2, \mathbb{Z}) \neq 0$ with the program of @sec:tcoh-computing, and deduce that the groups $\widehat{H}^q((\mathbb{Z}/2)^2, \mathbb{Z})$ do not have the period $2$.
:::

::: exercise exr:tcoh-c2-periodic {level=3}
Let $G$ have order $2$. Show that $I_G \otimes I_G \cong \mathbb{Z}$ with the trivial action, and deduce $\widehat{H}^q(G, M) \cong \widehat{H}^{q+2}(G, M)$ for every $M$ from @prop:tcoh-shift, without the periodic resolution.
:::

::: exercise exr:tcoh-lattice {level=3}
Let $G$ be cyclic of prime order $p$, and let $M$ be a lattice with $M_{\mathbb{R}} \cong \mathbb{R}^a \oplus \mathbb{R}[G]^b$, where $\mathbb{R}$ has the trivial action. Show that $h(M) = p^a$. For $p = 2$, show that every lattice $M$ has $h(M) = 2^{a - b}$, where $a$ and $b$ are the dimensions of the eigenspaces of $\sigma$ for $1$ and $-1$ on $M_{\mathbb{R}}$.
:::

::: exercise exr:tcoh-divisible {level=2}
Let $M$ be a $G$-module on which multiplication by $\lvert G \rvert$ is bijective. Show that $M$ is cohomologically trivial.
:::

::: exercise exr:tcoh-inf-res-fails {level=3}
Let $G = \mathbb{Z}/4$, $H = 2\mathbb{Z}/4$ and $M = \mathbb{Z}/2$ with the trivial action. Show that $H^1(H, M) \neq 0$, and that $\operatorname{inf}\colon H^2(G/H, M) \to H^2(G, M)$ is $0$ while $H^2(G/H, M) \neq 0$. So @eq:tcoh-inf-res is not exact for $q = 2$.
:::

::: exercise exr:tcoh-klein {level=3}
Let $G = (\mathbb{Z}/2)^2$. Show that $\widehat{H}^0(G, \mathbb{Z}) = \mathbb{Z}/4$, $\widehat{H}^{-1}(G, \mathbb{Z}) = 0$, and for $k \geq 1$
$$ \widehat{H}^{2k}(G, \mathbb{Z}) \cong \widehat{H}^{-2k}(G, \mathbb{Z}) \cong (\mathbb{Z}/2)^{k+1} , \qquad \widehat{H}^{2k+1}(G, \mathbb{Z}) \cong \widehat{H}^{-2k-1}(G, \mathbb{Z}) \cong (\mathbb{Z}/2)^{k} . $$
Hint: tensor the periodic resolutions of the two factors.
:::

::: exercise exr:tcoh-period-four {level=3}
Let $G$ be a finite group with an exact sequence $0 \to \mathbb{Z} \to F_3 \to F_2 \to F_1 \to F_0 \to \mathbb{Z} \to 0$ of finitely generated free $G$-modules. Show that $\widehat{H}^q(G, M) \cong \widehat{H}^{q+4}(G, M)$ for all $q$ and $M$. Deduce that $\widehat{H}^q(G, \mathbb{Z})$ is $\mathbb{Z}/\lvert G \rvert$, $0$, $G^{\mathrm{ab}}$, $0$ for $q \equiv 0, 1, 2, 3$ modulo $4$, and compare with the row of $Q_8$ in @sec:tcoh-computing.
:::

::: exercise exr:tcoh-real-quadratic-units {level=2 compute=true}
Let $d > 1$ be squarefree, $E$ the unit group of the ring of integers of $\mathbb{Q}(\sqrt d)$, and $\varepsilon$ its fundamental unit. Show that $h(E) = 1/2$, that $\widehat{H}^0(G, E) = 0$ when $N(\varepsilon) = -1$, and that $\widehat{H}^0(G, E) \cong \mathbb{Z}/2$ when $N(\varepsilon) = 1$. Write a program that finds $\varepsilon$ for $d < 50$ and lists $\lvert \widehat{H}^0 \rvert$ and $\lvert \widehat{H}^1 \rvert$.
:::

::: exercise exr:tcoh-lean {level=2 lean=true}
In Mathlib, `Representation.norm ρ` is the sum of the maps `ρ g` over a finite group. Prove that the norm of the trivial representation on `ℤ` is multiplication by `|G|`.

```lean
import Mathlib.RepresentationTheory.Basic

example (G : Type) [Group G] [Fintype G] (m : ℤ) :
    (Representation.trivial ℤ G ℤ).norm m = Fintype.card G * m := by
  sorry
```
:::

## Talk about it

- Dimension shifting proves a statement in all degrees from degree $0$. Which results of this chapter use it?
- *Teach it.* Explain to a friend, with @fig:tcoh-complete, why the norm sits between homology and cohomology.
- Project: extend the program of @sec:tcoh-computing to the degrees $\pm 4$ for groups of order at most $6$, and test the periodicity of $S_3$ in the degrees that you reach.
