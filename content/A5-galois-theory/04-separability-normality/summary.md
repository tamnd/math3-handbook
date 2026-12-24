---
title: Summary
---

- The formal derivative of $f = \sum a_ix^i$ is $f' = \sum ia_ix^{i-1}$ (@def:sepn-formal-derivative). It is linear and obeys the product rule (@prop:sepn-derivative-rules). In characteristic $p$ it can be 0 for a nonconstant $f$, as for $x^p$.
- A root $\alpha$ of $f$ is multiple exactly when $f'(\alpha) = 0$. The gcd of $f$ and $f'$ is the same over every extension, and its roots are the multiple roots of $f$ (@thm:sepn-multiple-root). For example $\gcd(f, f') = (x - 1)^2(x + 1)$ for $f = (x - 1)^3(x + 1)^2$.
- A polynomial is separable when it has no multiple root, that is when $\gcd(f, f') = 1$. An element is separable when its minimal polynomial is, and an algebraic extension is separable when all its elements are (@def:sepn-separable).
- An irreducible $f$ is separable exactly when $f' \neq 0$. In characteristic 0 every irreducible polynomial is separable (@thm:sepn-char-zero). In characteristic $p$, $f' = 0$ exactly when $f = g(x^p)$ (@prop:sepn-inseparable-form). Over $\mathbb{F}_p(t)$, $x^p - t = (x - \beta)^p$ is irreducible and inseparable (@ex:sepn-xp-t).
- Yun's algorithm repeats the gcd with the derivative to write $f = c\,a_1a_2^2\cdots a_k^k$ with square-free $a_i$ (@alg:sepn-squarefree). Over $\mathbb{F}_p$ it adds a $p$-th root step.
- A field is perfect when every irreducible polynomial over it is separable (@def:sepn-perfect). Fields of characteristic 0 and finite fields are perfect, and a field of characteristic $p$ is perfect exactly when its Frobenius map is onto (@thm:sepn-perfect-fields). $\mathbb{F}_p(t)$ is not perfect.
- Separability passes down a tower (@prop:sepn-tower), and also up: $L/K$ is separable exactly when $L/E$ and $E/K$ are (@cor:sepn-separable-tower).
- An algebraic extension is normal when every irreducible polynomial with a root in it splits in it (@def:sepn-normal). A finite extension is normal exactly when it is a splitting field (@thm:sepn-normal-splitting). $\mathbb{Q}(\sqrt[3]{2})$ is not normal over $\mathbb{Q}$, and in $\mathbb{Q} \subset \mathbb{Q}(\sqrt 2) \subset \mathbb{Q}(\sqrt[4]{2})$ each step is normal and the whole is not (@ex:sepn-not-transitive).
- The normal closure of $L = K(\alpha_1, \dots, \alpha_n)$ is the splitting field of $m_{\alpha_1}\cdots m_{\alpha_n}$, the smallest normal extension of $K$ that contains $L$ (@def:sepn-normal-closure).
- The K-embeddings of a finite $L/K$ into a large field number $[L : K]_s \leq [L : K]$, with equality exactly when $L/K$ is separable (@thm:sepn-embeddings). Then $\lvert\operatorname{Aut}(L/K)\rvert \leq [L : K]_s$, and $\lvert\operatorname{Aut}(L/K)\rvert = [L : K]$ exactly when $L/K$ is normal and separable (@prop:sepn-aut-equality).
- Every finite separable extension is simple (@thm:sepn-primitive-element). Over an infinite field, $\alpha + c\beta$ works for all but finitely many $c$. $\sqrt 2 + \sqrt 3$ generates $\mathbb{Q}(\sqrt 2, \sqrt 3)$, and $\sqrt[3]{2} + \omega$ with minimal polynomial $x^6 + 3x^5 + 6x^4 + 3x^3 + 9x + 9$ generates $\mathbb{Q}(\sqrt[3]{2}, \omega)$.
- $\mathbb{F}_p(s, t)/\mathbb{F}_p(s^p, t^p)$ has degree $p^2$ and no primitive element, since every element has degree at most $p$ (@prop:sepn-no-primitive).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $f'$ | the formal derivative of a polynomial $f$ over a field | @sec:sepn-derivative |
| $[L : K]_s$ | the separable degree of a finite extension $L/K$, the number of its K-embeddings into a large field | @sec:sepn-embeddings |
