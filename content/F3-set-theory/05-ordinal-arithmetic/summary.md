---
title: Summary
---

- The sum, product and power of ordinals come from transfinite recursion on the right argument, with a supremum at limits (@def:oar-addition, @def:oar-multiplication, @def:oar-exponentiation).
- As order types, $\alpha + \beta$ is $\alpha$ followed by $\beta$ (@prop:oar-add-type), $\alpha \cdot \beta$ is $\beta$ copies of $\alpha$ in a row (@prop:oar-mul-type), and $\alpha^\beta$ is the set of functions $\beta \to \alpha$ of finite support (@prop:oar-finite-support).
- Addition and multiplication are associative, strictly increasing and continuous in the right argument, and cancel on the left. They are not commutative: $1 + \omega = \omega \ne \omega + 1$ and $2 \cdot \omega = \omega \ne \omega \cdot 2$. Multiplication distributes over addition on the left, not on the right (@prop:oar-add-laws, @prop:oar-mul-laws). Powers satisfy $\alpha^{\beta + \gamma} = \alpha^\beta \cdot \alpha^\gamma$ and $(\alpha^\beta)^\gamma = \alpha^{\beta \cdot \gamma}$ (@prop:oar-exp-laws), and $2^\omega = \omega$.
- An ordinal can be subtracted on the left, and divided with a remainder: $\alpha = \beta \cdot q + r$ with $r < \beta$, in one way only (@thm:oar-division).
- Each ordinal $\alpha > 0$ is $\omega^{\beta_1} \cdot c_1 + \dots + \omega^{\beta_k} \cdot c_k$ with $\beta_1 > \dots > \beta_k$ and natural numbers $c_i > 0$, in one way only (@thm:oar-cantor-normal-form). The same holds in each base $b \ge 2$.
- You compare normal forms term by term (@prop:oar-normal-compare, @alg:oar-compare). In a sum, the smaller terms on the left are absorbed (@lem:oar-absorb, @alg:oar-add). A product comes from the leading term of the left factor (@lem:oar-normal-arith, @alg:oar-mul).
- The least epsilon number, the least $\varepsilon$ with $\omega^\varepsilon = \varepsilon$, is $\varepsilon_0 = \sup \{\omega, \omega^\omega, \omega^{\omega^\omega}, \dots\}$ (@def:oar-epsilon-number, @prop:oar-epsilon-zero). The ordinals below $\varepsilon_0$ are the finite trees of normal forms.
- Each Goodstein sequence reaches $0$, because the ordinals of its terms, read in hereditary notation, fall below $\varepsilon_0$ (@thm:oar-goodstein). Peano arithmetic cannot prove this.
- In Mathlib, `Ordinal.one_add_omega0`, `Ordinal.mul_omega0`, `Ordinal.opow_add_one`, `Ordinal.opow_limit`, `Ordinal.div_add_mod` and `Ordinal.CNF` state the facts of this chapter. Goodstein's theorem is not in Mathlib.
