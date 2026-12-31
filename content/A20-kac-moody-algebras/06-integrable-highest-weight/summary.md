---
title: Summary
---

- The category $\mathcal{O}$ has the modules with a weight decomposition, weight spaces of finite dimension, and weights in finitely many cones $D(\lambda)$ (@def:ihwm-category-o). Its modules are restricted, so $\Omega$ acts on them for symmetrizable $A$.
- $M(\Lambda)$ is free of rank $1$ over $U(\mathfrak{n}_-)$, and the $L(\Lambda)$ are the irreducible modules of $\mathcal{O}$ (@prop:ihwm-verma). Endomorphisms of $L(\Lambda)$ are scalars, and its only vectors killed by all $e_i$ are the multiples of $v$ (@prop:ihwm-schur).
- Characters are formal sums in $\mathcal{E}$, not functions. $\operatorname{ch} M(\Lambda) = e^\Lambda \prod_{\alpha > 0} (1 - e^{-\alpha})^{-\operatorname{mult}\alpha}$ (@prop:ihwm-verma-character). Down to any weight a module in $\mathcal{O}$ has a filtration with factors $L(\mu)$, and the multiplicities $[V : L(\mu)]$ are well defined (@lem:ihwm-local-series).
- A module is integrable if $\mathfrak{h}$ acts by weights and all $e_i$, $f_i$ act locally nilpotently (@def:ihwm-integrable). Then the weights lie in $P$, and $W$ keeps the multiplicities (@prop:ihwm-weyl-invariance).
- For every generalized Cartan matrix, $L(\Lambda)$ is integrable exactly when $\Lambda \in P_+$, exactly when $f_i^{\langle \Lambda, \alpha_i^\vee \rangle + 1} v = 0$ for all $i$ (@thm:ihwm-integrable).
- For $A$ affine and $\Lambda \in P_+$ of level $k > 0$, the weights of $L(\Lambda)$ are the $w\lambda$ with $\lambda \in P_+$, $\lambda \le \Lambda$. They lie on strings $\lambda - n\delta$ that go down without end, and $|\lambda|^2 \le |\Lambda|^2$ (@prop:ihwm-weights). At level $0$ the integrable $L(\Lambda)$ have dimension $1$.
- For symmetrizable $A$, an integrable module in $\mathcal{O}$ is a direct sum of modules $L(\mu)$ with $\mu \in P_+$ (@thm:ihwm-complete-reducibility). The proof uses the Casimir operator and @lem:ihwm-dominant-length. So $L(\Lambda) \otimes L(\Lambda')$ is such a sum with finite multiplicities (@prop:ihwm-tensor).
- The involution $\omega_0$ gives a contravariant hermitian form on $L(\Lambda)$ for real $\Lambda$ (@prop:ihwm-contravariant). For symmetrizable $A$ the form $-(\omega_0 x \mid y)$ is positive definite on $\mathfrak{n}_-$ (@prop:ihwm-lower). The form on $L(\Lambda)$ is positive definite exactly when $\Lambda \in P_+$ is real (@thm:ihwm-unitary).
- For $\widehat{\mathfrak{sl}}_2$ the program `examples/A20/hwmodule` gives the multiplicities $1, 1, 2, 3, 5, 7, 11, 15$ on the string of $\Lambda_0$ (@sec:ihwm-examples). Chapter 7 explains them.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\lambda \ge \mu$ | the order with $\lambda - \mu \in Q_+$ | @sec:ihwm-verma |
| $D(\lambda)$ | the cone of the $\mu \le \lambda$ | @sec:ihwm-verma |
| $\mathcal{O}$ | the category O of the modules with weights in finitely many cones | @sec:ihwm-verma |
| $M(\Lambda)$, $v_\Lambda$ | the Verma module and its highest weight vector | @sec:ihwm-verma |
| $M'(\Lambda)$ | the largest proper submodule of $M(\Lambda)$ | @sec:ihwm-verma |
| $L(\Lambda)$, $v$ | the irreducible quotient of $M(\Lambda)$ and the image of $v_\Lambda$ | @sec:ihwm-verma |
| $\mathcal{E}$ | the ring of formal sums with support in finitely many cones | @sec:ihwm-characters |
| $\operatorname{ch} V$ | the character of a module in $\mathcal{O}$ | @sec:ihwm-characters |
| $K(\beta)$ | the partition function with multiplicities | @sec:ihwm-characters |
| $[V : L(\mu)]$ | the multiplicity of the factor $L(\mu)$ | @sec:ihwm-characters |
| $\mathfrak{s}_i$ | the copy of $\mathfrak{sl}_2$ spanned by $e_i$, $\alpha_i^\vee$, $f_i$ | @sec:ihwm-integrable |
| $P$, $P_+$ | the integral and the dominant integral weights | @sec:ihwm-integrable |
| $P(\Lambda)$ | the set of weights of $L(\Lambda)$ | @sec:ihwm-dominant |
| $S_\mu$ | the vectors of weight $\mu$ killed by all $e_i$ | @sec:ihwm-reducibility |
| $\mathfrak{h}_{\mathbb{R}}$, $\mathfrak{h}^*_{\mathbb{R}}$ | the real forms of $\mathfrak{h}$ and $\mathfrak{h}^*$ | @sec:ihwm-unitary |
| $\omega_0$ | the antilinear involution with $\omega_0(e_i) = -f_i$ | @sec:ihwm-unitary |
| $H$ | the contravariant hermitian form with $H(v, v) = 1$ | @sec:ihwm-unitary |
| $B$ | the form $-(\omega_0 x \mid y)$ on $\mathfrak{n}_-$ | @sec:ihwm-unitary |
| $c_\alpha$ | the constant $2(\rho \mid \alpha) - (\alpha \mid \alpha)$ | @sec:ihwm-unitary |
