---
title: Summary
---

- Over a complete field every two norms on a vector space of finite dimension are equivalent, and the space is complete (@thm:lext-norms). So a finite extension $L$ of a complete field has at most one absolute value that extends the given one (@cor:lext-unique).
- For $K$ complete and nonarchimedean it exists: $\lvert a \rvert = \lvert N_{L/K}(a) \rvert^{1/n}$, and $\mathcal{O}_L$ is the integral closure of $\mathcal{O}_K$ (@thm:lext-extension). Conjugate elements have the same size (@cor:lext-conjugates).
- For a complete field with a discrete valuation $n = ef$, and the elements $w_i\Pi^j$ are a basis of $\mathcal{O}_L$ over $\mathcal{O}_K$ (@thm:lext-ef). The index $e$ and the degree $f$ are multiplicative in towers (@prop:lext-tower).
- If the extension of the absolute value is unique, the defect is $\frac n{ef}$. It can be larger than $1$ if $K$ is not complete, or if the valuation is not discrete (@ex:lext-defect, @ex:lext-defect-complete).
- A side of the Newton polygon with slope $-m$ and length $l$ belongs to exactly $l$ roots of valuation $m$ (@thm:lext-newton-polygon). Over a complete field there is a factor for each slope (@cor:lext-slopes), and a simple factor of the residual polynomial gives an irreducible factor with known $e$ and $f$ (@prop:lext-residual).
- If $a$ is separable and $b$ is nearer to $a$ than all other conjugates of $a$, then $K(a) \subseteq K(b)$ (@thm:lext-krasner). So near polynomials give the same field (@prop:lext-near-polynomials), and each finite extension of $\mathbb{Q}_p$ is a completion of a number field (@cor:lext-number-field).
- For a finite separable extension $L$ of any field $K$ with a place $v$, the algebra $L \otimes_K K_v$ is the product of the completions $L_w$ with $w \mid v$ (@thm:lext-tensor). Degrees and traces are sums of the local ones, and the norm is a product (@cor:lext-local-norm).
- In a Galois extension the group permutes the places over $v$ transitively, and $D_w \cong \operatorname{Gal}(L_w/K_v)$ (@thm:lext-decomposition).
- The field $\bar{\mathbb{Q}}_p$ is not complete (@prop:lext-not-complete). Its completion $\mathbb{C}_p$ is algebraically closed (@thm:lext-complex).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\lVert x \rVert$ | a norm on a vector space over a valued field | @sec:lext-norms |
| $e(L/K)$ | the ramification index, the index of the value group of $K$ in that of $L$ | @sec:lext-ef |
| $f(L/K)$ | the residue degree, the degree of the residue fields | @sec:lext-ef |
| $L_w$ | the completion of $L$ at the place $w$ | @sec:lext-several |
| $w \mid v$ | the place $w$ of $L$ extends the place $v$ of $K$ | @sec:lext-several |
| $D_w$ | the decomposition group of $w$, the stabilizer of $w$ in the Galois group | @sec:lext-galois |
| $\mathbb{C}_p$ | the $p$-adic complex numbers, the completion of an algebraic closure of $\mathbb{Q}_p$ | @sec:lext-complex |
