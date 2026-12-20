---
title: Summary
---

- A distribution of rank $k$ is a smooth field of $k$-planes, given near each point by a local frame (@def:frb-distribution). The kernel of a $1$-form with no zero is a distribution, with the frame @eq:frb-kernel-frame. Fields of lines are always tangent to curves, by the flow box theorem, but the planes $\ker(dz - y \, dx)$ are tangent to no surface.
- An integral manifold has the planes of $\mathcal{D}$ as its tangent planes (@def:frb-integral-manifold). $\mathcal{D}$ is integrable when integral manifolds pass through all points (@def:frb-integrable), and involutive when it is closed under the bracket (@def:frb-involutive). Integrable implies involutive (@thm:frb-integrable-involutive).
- $\ker\theta$ is involutive if and only if $\theta \wedge d\theta = 0$ (@prop:frb-form-criterion). A contact form has $\theta \wedge d\theta \ne 0$ at each point (@def:frb-contact-form), and $dz - y \, dx$ is one (@prop:frb-contact).
- The Frobenius theorem: involutive, integrable and the existence of flat charts are equivalent (@thm:frb-frobenius). The proof goes by induction from the flow box theorem. Commuting fields that are independent at a point are coordinate fields (@thm:frb-commuting-frame).
- The leaves of an involutive distribution form a foliation (@def:frb-foliation, @def:frb-leaf, @thm:frb-global-frobenius). Examples are the spheres about $0$ (@prop:frb-spheres-foliation), the Kronecker lines of the torus, dense for an irrational slope (@prop:frb-kronecker-leaves), and the Reeb foliation of the solid torus @eq:frb-reeb-form.
- The total equation $u_x = f$, $u_y = g$ has a solution through each point if and only if $f_y + f_u g = g_x + g_u f$ (@prop:frb-total-equation). For $f$ and $g$ without $u$ this says that a closed $1$-form is locally exact.
- The planes of a car are spanned by drive and steer, and their bracket is the sideways motion (@eq:frb-sideways). Four moves shift the car sideways by $t^2$ (@prop:frb-parking). Chow's theorem: if brackets span, curves tangent to $\mathcal{D}$ join any two points (@thm:frb-chow).
- By computer, involutivity is tested by $\theta \wedge d\theta$ or $\det(X, Y, [X, Y])$ in exact arithmetic (@alg:frb-involutive), and the parking gap is compared with the bracket (@alg:frb-parking).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\mathcal{D}$, $\mathcal{D}_p$ | a distribution on $M$, and its plane at $p$ | @sec:frb-plane-fields |
| $\theta \wedge d\theta$ | the $3$-form that tests a plane field $\ker\theta$ for involutivity | @sec:frb-involutive |
| $V$, $S$ | the drive and steer fields of the car on $\mathbb{R}^2 \times S^1$ | @sec:frb-holonomy |
