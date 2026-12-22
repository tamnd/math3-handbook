---
title: Summary
---

- The norm and the trace of $\alpha$ are the product and the sum of its images under the embeddings, also in a tower (@prop:nrmd-embeddings). Integers of $K$ have norm and trace in $\mathbb{Z}$, and an integer is a unit exactly when its norm is $1$ or $-1$ (@prop:nrmd-units).
- The discriminant of a basis is $\det(\operatorname{Tr}(w_iw_j)) = \det(\sigma_i(w_j))^2$ (@prop:nrmd-square). A change of basis $P$ multiplies it by $\det(P)^2$ (@prop:nrmd-change).
- All integral bases of $K$ have the same discriminant, and this is the discriminant $d_K$ of the field (@def:nrmd-field-discriminant).
- The basis $1, a, \dots, a^{n-1}$ has the discriminant of the minimal polynomial $f(x)$ of $a$, which is $(-1)^{n(n-1)/2}\operatorname{N}(f'(a))$ (@prop:nrmd-power-basis). For $x^n + ax + b$ there is a formula (@prop:nrmd-trinomial).
- A lattice of index $m$ in $\mathcal{O}_K$ has the discriminant $m^2d_K$ (@thm:nrmd-index). So a basis of integers with a squarefree discriminant is an integral basis (@cor:nrmd-squarefree).
- If $p$ divides the index, then an integer with the denominator $p$ is missing (@prop:nrmd-test). The search for it gives an integral basis (@alg:nrmd-basis). At a prime $p$ for which the polynomial is Eisenstein, the search is not necessary (@lem:nrmd-eisenstein).
- The integers of $\mathbb{Q}(\zeta_p)$ are $\mathbb{Z}[\zeta_p]$ (@ex:nrmd-cyclotomic). For $\mathbb{Q}(\sqrt[3]{hk^2})$ the discriminant is $-27h^2k^2$ or $-3h^2k^2$, and the residue of $hk^2$ modulo $9$ decides (@prop:nrmd-pure-cubic).
- The sign of $d_K$ is $(-1)^{r_2}$ (@prop:nrmd-sign), and $d_K$ is $0$ or $1$ modulo $4$ (@thm:nrmd-stickelberger).
- If $[KL : \mathbb{Q}] = [K : \mathbb{Q}][L : \mathbb{Q}]$ and $d_K$, $d_L$ are coprime, then the products of two integral bases are an integral basis of $KL$ (@thm:nrmd-composite).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\operatorname{N}_{L/K}(\alpha)$ | the norm of $\alpha$ from $L$ to $K$ | @sec:nrmd-norm |
| $\operatorname{Tr}_{L/K}(\alpha)$ | the trace of $\alpha$ from $L$ to $K$ | @sec:nrmd-norm |
| $\operatorname{N}(\alpha)$ | the norm from $K$ to $\mathbb{Q}$ | @sec:nrmd-norm |
| $\operatorname{Tr}(\alpha)$ | the trace from $K$ to $\mathbb{Q}$ | @sec:nrmd-norm |
| $\operatorname{disc}(w_1, \dots, w_n)$ | the discriminant of a basis | @sec:nrmd-basis |
| $d_K$ | the discriminant of the number field $K$, with its sign | @sec:nrmd-basis |
| $\operatorname{disc} f$ | the discriminant of the polynomial $f(x)$ | @sec:nrmd-polynomial |
| $\operatorname{disc}\mathbb{Z}[a]$ | the discriminant of the basis $1, a, \dots, a^{n-1}$ | @sec:nrmd-polynomial |
| $[\mathcal{O}_K : \Lambda]$ | the index of a lattice $\Lambda$ in $\mathcal{O}_K$ | @sec:nrmd-index |
