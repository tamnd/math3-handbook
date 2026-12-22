---
title: Summary
---

- There are $\varphi(q)$ characters modulo $q$, and they form a group (@thm:anch-count). The two orthogonality relations pick out one residue class from all $n$ prime to $q$ (@thm:anch-orthogonality).
- Each character is induced by one [[primitive-dirichlet-character|primitive character]] $\chi^*$. Its modulus is the conductor (@thm:anch-primitive). An induced character has the L-function of $\chi^*$ without the Euler factors at $p \mid q$ (@eq:anch-l-induced).
- The real primitive characters are the $\chi_D$, one for each [[fundamental-discriminant|fundamental discriminant]] $D$ (@thm:anch-real-characters).
- For a primitive character $\sum_n \chi(n) e(\frac{an}{q}) = \bar\chi(a) g(\chi)$ for all $a$, and $|g(\chi)| = \sqrt q$ (@thm:anch-gauss-sum). For $\chi_D$ it is $\sqrt D$ or $i \sqrt{|D|}$ (@cor:anch-real-gauss).
- A sum of $\chi(n)$ over any interval is less than $2 \sqrt q \log q$, for every $\chi \neq \chi_0$ (@thm:anch-polya-vinogradov).
- $L(s, \chi)$ is entire for $\chi \neq \chi_0$, and it is a sum of $\varphi(q)$ Hurwitz zeta functions (@prop:anch-continuation). Near $\sigma = 1$, $L$ is $O(\mathcal{L})$ and $L'$ is $O(\mathcal{L}^2)$ (@prop:anch-near-one).
- For primitive $\chi$, $\xi(s, \chi) = W(\chi) \, \xi(1 - s, \bar\chi)$ with $|W(\chi)| = 1$ (@thm:anch-functional-equation), and $W(\chi_D) = 1$ (@cor:anch-real-root-number).
- The zeros in the critical strip are symmetric about the critical line. For complex $\chi$ they are not symmetric about the real axis (@prop:anch-zeros).
- $\xi(s, \chi)$ is a product over its zeros, and $\operatorname{Re} B(\chi) = -\sum_\rho \operatorname{Re} \frac1\rho$ (@thm:anch-product). So $B(\chi)$ goes out of the real part of $\frac{L'}{L}$ (@cor:anch-log-derivative).
- On the critical line $L(s, \chi) = O_\varepsilon((q (|t| + 2))^{1/4 + \varepsilon})$ for primitive $\chi$ (@prop:anch-convexity).

## Symbols

| Symbol | Meaning | Section |
|---|---|---|
| $\chi_0$ | the principal character modulo $q$ | 4.2 |
| $\bar\chi$ | the character with the conjugate values | 4.2 |
| $\chi^*$, $q^*$ | the primitive character that induces $\chi$, and its modulus | 4.3 |
| $\varphi^*(q)$ | the number of primitive characters modulo $q$ | 4.3 |
| $\chi_D$ | the real primitive character of the discriminant $D$ | 4.4 |
| $g(\chi)$ | the Gauss sum of $\chi$ | 4.5 |
| $L(s, \chi)$ | the L-function of $\chi$ | 4.6 |
| $\zeta(s, a)$ | the Hurwitz zeta function | 4.6 |
| $\mathcal{L}$ | $\log(q (\lvert t \rvert + 2))$ | 4.6 |
| $a$ | $0$ if $\chi(-1) = 1$, and $1$ if $\chi(-1) = -1$ | 4.7 |
| $\theta(t, \chi)$ | the theta function of $\chi$ | 4.7 |
| $W(\chi)$ | the root number of $\chi$ | 4.7 |
| $\xi(s, \chi)$ | the completed L-function | 4.7 |
| $B(\chi)$ | the constant in the product | 4.8 |
| $Z(t, \chi)$ | the Hardy function of $\chi$ | 4.9 |
