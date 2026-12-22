---
title: "Link: Hilbert spaces"
---

This section is for readers of N7. The rest of the volume does not use it.

## The space of square integrable forms as a Hilbert space {#sec:hodg-link-n7 link=N7}

A complete inner product space is a Hilbert space (@def:hilb-hilbert-space). So the space $L^2(X)$ of @def:hodg-square-integrable is a Hilbert space, and @thm:hodg-projection is the orthogonal decomposition @thm:hilb-decomposition. N7 writes inner products that are linear in the second slot. The change of convention conjugates all inner products and changes no statement about orthogonality.

With measure theory the space has a second description. Its elements are the $1$-forms $P \, dx + Q \, dy$ with measurable coefficients and with $\int (|P|^2 + |Q|^2) \, dx \, dy$ finite over the surface, up to equality almost everywhere. The completion of this chapter avoids measurable functions, and Weyl's lemma shows that nothing is lost for harmonic forms.

*Weak solutions.* A function $u$ is a weak solution of a differential equation if it satisfies the equation after integration against all test functions (@def:hilb-weak-solution). The conditions @eq:hodg-weak are the weak form of $d \xi = 0$ and $d \star \xi = 0$. Weyl's lemma says that a weak solution is a true solution. Results of this kind are called regularity theorems.

*Representing functionals.* There is a second way to the existence theorem, used by Donaldson. Let $X$ be compact, and let $\rho$ be a smooth real $2$-form on $X$ with $\int_X \rho = 0$. One wants $f$ with $d \star df = \rho$. On $E$ the map $dg \mapsto - \int_X g \rho$ is well defined, since $\int_X \rho = 0$. If it is bounded in the norm $\| dg \|$, the Riesz-Fréchet theorem (@thm:hilb-riesz-frechet) gives an element of $E$ that represents it, and Weyl's lemma makes this element a smooth $df$. The bound is an inequality like @eq:hodg-poincare for the whole surface.
