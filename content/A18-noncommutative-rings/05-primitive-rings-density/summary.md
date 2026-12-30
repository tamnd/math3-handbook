---
title: Summary
---

- A left primitive ring is a ring $R$ with a faithful simple left module $V$. The division ring $D = \operatorname{End}_R(V)^{\mathrm{op}}$ acts on the right of $V$, and $R$ embeds in $\operatorname{End}(V_D)$ (@def:prmt-primitive, @eq:prmt-right-action). The zero ring is not a left primitive ring.
- Every simple ring is a left primitive ring, every left primitive ring is prime, and the commutative left primitive rings are the fields (@prop:prmt-basic). A primitive ideal is the annihilator of a simple module.
- Jacobson's density theorem: for $v_1, \dots, v_n$ independent over $D$ and any $w_1, \dots, w_n$ in $V$, some $r \in R$ has $r v_i = w_i$ for all $i$ (@thm:prmt-density). The proof rests on @lem:prmt-annihilator.
- If $\dim V_D = n$ is finite, then $R \cong M_n(D)$. Otherwise every $M_m(D)$ is a quotient of the subring $R_W$ for a subspace $W$ of dimension $m$ (@thm:prmt-structure). The left Artinian left primitive rings are the rings $M_n(D)$ (@prop:prmt-artinian).
- Bergman's ring is a right primitive ring that is not a left primitive ring (@thm:prmt-bergman). We do not prove this.
- $J(R)$ is the intersection of the primitive ideals. A ring is semiprimitive, $J(R) = 0$, exactly when it is a subdirect product of left primitive rings (@prop:prmt-radical).
- Jacobson: if every $x$ satisfies $x^{n(x)} = x$ for some $n(x) \geq 2$, then $R$ is commutative (@thm:prmt-commutativity). The proof passes to division rings and uses Wedderburn's little theorem.
- Amitsur: if $R$ is a $k$-algebra with $\dim_k R < \lvert k \rvert$, then every element of $J(R)$ is algebraic over $k$, and $J(R)$ is nil (@thm:prmt-amitsur-nil). If moreover $k$ is algebraically closed, then the endomorphisms of a simple $R$-module are scalars (@prop:prmt-schur-dixmier).
- The Weyl algebras in characteristic $0$, the free algebra $k\langle x, y \rangle$ over every field, $\operatorname{End}_k(V)$ for a space of countable dimension and the algebra of the bilateral shift are left primitive rings (@sec:prmt-examples, @prop:prmt-free-algebra).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\operatorname{Ann}(X)$ | the annihilator of a subset $X$ of a module, the elements $r$ of the ring with $rx = 0$ for all $x \in X$ | @sec:prmt-primitive |
| $R_W$ | the subring of the elements $r$ of $R$ with $rW \subseteq W$, for a subspace $W$ of $V$ | @sec:prmt-structure |
| $J(R)$ | the Jacobson radical of a ring $R$, the intersection of its primitive ideals | @sec:prmt-semiprimitive |
