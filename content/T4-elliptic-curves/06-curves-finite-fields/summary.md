---
title: Summary
---

- For odd $p$, $\#E(\mathbb{F}_p) = p + 1 + \sum_x \left(\frac{f(x)}{p}\right)$, which counts the points in about $p$ steps (@prop:ecff-legendre-count, @alg:ecff-count).
- The Frobenius endomorphism $\varphi(x, y) = (x^q, y^q)$ is a homomorphism, and $E(\mathbb{F}_{q^n})$ is the kernel of $\varphi^n - 1$ (@def:ecff-frobenius, @prop:ecff-frobenius-hom). The trace of Frobenius is $a = q + 1 - \#E(\mathbb{F}_q)$ (@def:ecff-trace).
- The degree is a positive definite quadratic form on endomorphisms, and $\#E(\mathbb{F}_q) = \deg(\varphi - 1)$. This gives Hasse's bound $|a| \le 2\sqrt{q}$ and $\varphi^2 - a\varphi + q = 0$ (@thm:ecff-hasse, @lem:ecff-char-poly).
- $E(\mathbb{F}_q) \cong \mathbb{Z}/n_1 \times \mathbb{Z}/n_2$ with $n_1 \mid n_2$ and $n_1 \mid q - 1$ (@thm:ecff-structure). Baby steps and giant steps in the Hasse interval find the order of a point in about $4q^{1/4}$ steps (@prop:ecff-bsgs-order).
- $E$ is supersingular when $p \mid a$; for $q = p \ge 5$ this means $\#E(\mathbb{F}_p) = p + 1$. Examples are $y^2 = x^3 - x$ for $p \equiv 3 \pmod 4$ and $y^2 = x^3 + 1$ for $p \equiv 2 \pmod 3$. Every $a$ with $|a| \le 2\sqrt{p}$ occurs (@def:ecff-supersingular, @prop:ecff-x3-minus-x, @prop:ecff-x3-plus-1, @thm:ecff-deuring).
- $\#E(\mathbb{F}_{q^n}) = q^n + 1 - \alpha^n - \bar{\alpha}^n$, and the zeta function is $(1 - aT + qT^2)/((1 - T)(1 - qT))$. Its zeros lie on $\operatorname{Re} s = \tfrac12$, which is Hasse's bound again (@thm:ecff-extension-count, @def:ecff-zeta, @thm:ecff-zeta-rational).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $E(\mathbb{F}_q)$ | the group of points of $E$ with coordinates in $\mathbb{F}_q$, together with $O$ | @sec:ecff-counting |
| $a_p$ | the trace of Frobenius $p + 1 - \#E(\mathbb{F}_p)$ of an elliptic curve over $\mathbb{F}_p$ | @sec:ecff-counting |
| $\varphi$ | the Frobenius endomorphism $(x, y) \mapsto (x^q, y^q)$ of an elliptic curve over $\mathbb{F}_q$ | @sec:ecff-frobenius |
| $\deg(\psi)$ | the degree of an endomorphism $\psi$, with $\#\ker(\psi) = \deg(\psi)$ when $\psi$ is separable | @sec:ecff-hasse |
| $\alpha$ | a root of $T^2 - aT + q$, the polynomial of the Frobenius endomorphism of a curve over $\mathbb{F}_q$ | @sec:ecff-zeta |
| $Z(E/\mathbb{F}_q, T)$ | the zeta function $\exp\bigl(\sum_{n \ge 1} N_n T^n/n\bigr)$ of $E$ over $\mathbb{F}_q$, with $N_n = \#E(\mathbb{F}_{q^n})$ | @sec:ecff-zeta |
