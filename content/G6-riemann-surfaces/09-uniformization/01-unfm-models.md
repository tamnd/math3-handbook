---
title: Three models
---

The sphere $\mathbb{P}^1$, the plane $\mathbb{C}$ and the unit disc $\mathbb{D}$ are the surfaces that the theorem of this chapter needs. This section shows that they are different, and gives the plan of the proof.

## The models and their automorphisms

::: proposition prop:unfm-models (The three models) {lean="none: Mathlib has no complex structure on the Riemann sphere, so the statements about it and part 3 are missing, and Lean does not show that the Cayley map is onto the disc"}
1. $\mathbb{P}^1$, $\mathbb{C}$ and $\mathbb{D}$ are simply connected (@def:fgrp-simply-connected), and no two of them are biholomorphic.
2. The upper half-plane $H = \{ \operatorname{Im} z > 0 \}$ is biholomorphic to $\mathbb{D}$ by $z \mapsto \frac{z - i}{z + i}$.
3. Each automorphism of $\mathbb{P}^1$ has a fixed point. The automorphisms of $\mathbb{C}$ without a fixed point are the translations $z \mapsto z + b$ with $b \neq 0$.
:::

::: proof
1. The sphere $S^2$ is simply connected by @prop:fgrp-sphere. The sets $\mathbb{C}$ and $\mathbb{D}$ are convex, so they are simply connected. Only $\mathbb{P}^1$ is compact. A holomorphic map $\mathbb{C} \to \mathbb{D}$ is a bounded entire function, so it is constant by Liouville's theorem (@thm:cif-liouville), and it is not biholomorphic.
2. We have $|z - i| < |z + i|$ exactly when $z$ is closer to $i$ than to $-i$, that is, when $\operatorname{Im} z > 0$. The inverse is $w \mapsto i \frac{1 + w}{1 - w}$.
3. We use @thm:rsurf-automorphisms. An automorphism of $\mathbb{P}^1$ is a Möbius map $\frac{az + b}{cz + d}$. If $c = 0$, it fixes $\infty$. If $c \neq 0$, the equation $c z^2 + (d - a) z - b = 0$ has a root in $\mathbb{C}$, and the root is a fixed point. An automorphism of $\mathbb{C}$ is $az + b$ with $a \neq 0$. If $a \neq 1$, it fixes $\frac{b}{1 - a}$.
:::

The plane and the disc are homeomorphic, for example by $z \mapsto z/(1 + |z|)$ from $\mathbb{C}$ onto $\mathbb{D}$. So topology does not tell them apart, but the complex structure does. The disc has bounded holomorphic functions that are not constant, and the plane has none. The automorphisms show the same difference. Those of $\mathbb{P}^1$, of $\mathbb{C}$ and of $H$ are given by $3$ complex numbers, $2$ complex numbers and $3$ real numbers.

## The plan of the proof

Let $X$ be a simply connected Riemann surface. We want an injective holomorphic map from $X$ into $\mathbb{P}^1$. By the [[riemann-mapping-theorem]] (@thm:rmt-riemann-mapping) we know the simply connected regions in $\mathbb{C}$, so such a map settles the matter.

Look for a map $f$ into the disc with $f(p) = 0$ at one point $p$ and no other zero. Then $G = - \log |f|$ is harmonic and positive on $X \setminus \{ p \}$, with a logarithmic pole at $p$. In terms of physics, $G$ is the potential of a point charge at $p$ when the boundary of $X$ is held at the potential $0$. On $\mathbb{D}$ with $p = 0$ it is $- \log |z|$. So we first look for $G$, and then find $f$ from $G$.

This works only if $G$ exists. On $\mathbb{P}^1$ it does not, since a harmonic function on a compact surface with one logarithmic pole would have a charge without a counterpart. On $\mathbb{C}$ it does not exist either. The potential for the disc $|z| < R$ is $\log(R/|z|)$, which tends to $\infty$ as $R \to \infty$. Section 9.4 gives the proof. In these cases we use a second function, the dipole of Section 4.6 with a pole like $1/z$, and get a map into $\mathbb{P}^1$ directly.

To find $G$ we need solutions of boundary value problems on a surface. We do not assume that any holomorphic function on $X$ exists. Perron's idea builds harmonic functions as upper envelopes of functions that are easy to write down. Sections 9.2 and 9.3 explain it.

::: check chk:unfm-models
1. Find a biholomorphic map from the strip $\{ 0 < \operatorname{Im} z < \pi \}$ onto $\mathbb{D}$.
2. Show that $\mathbb{C} \setminus \{ 0 \}$ and $\mathbb{D} \setminus \{ 0 \}$ are not biholomorphic.
3. Find an automorphism of $H$ without a fixed point in $H$, and one with exactly one.
:::
