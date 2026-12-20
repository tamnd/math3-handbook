---
title: Summary
---

- The Jacobson radical $J(R)$ is the intersection of the maximal left ideals (@def:jrad-jacobson-radical). It is the set of $x$ that kill each simple module, or with $1 - rx$ a unit for each $r$, and it is a two-sided ideal, the same on the right (@thm:jrad-characterizations). For example $J(\mathbb{Z}/72) = (6)$ and $J(\mathbb{Z}) = 0$.
- If $x$ is nilpotent, $1 - x$ is a unit, and $u$ is a unit exactly when its image in $R/J(R)$ is one (@prop:jrad-unit-criterion). $J(R/J(R)) = 0$ (@prop:jrad-quotient).
- A nil ideal lies in $J(R)$ (@def:jrad-nil-ideal, @prop:jrad-nil-in-radical). $J(T_n(k))$ is the strictly upper triangular matrices (@prop:jrad-triangular), and $J(k[C_n]) = (t^m - 1)$ for $n = qm$ with $q$ a power of $p = \operatorname{char} k$ and $p \nmid m$ (@prop:jrad-group-algebra).
- Nakayama's lemma: a finitely generated $M$ with $J(R)M = M$ is $0$ (@thm:jrad-nakayama). Generators of $M/J(R)M$ lift to generators of $M$ (@cor:jrad-lift-generators). Over a local ring, minimal generating sets are lifts of bases of $M/\mathfrak{m}M$ (@prop:jrad-minimal-generators), and finitely generated projective modules are free (@prop:jrad-local-free).
- For a left Artinian ring, $J(R)$ is nilpotent (@thm:jrad-artinian-nilpotent) and $R/J(R)$ is semisimple (@thm:jrad-semisimple-quotient). For an algebra of finite dimension, $x \in J(A)$ exactly when each $ax$ is nilpotent, and in characteristic $0$ the trace test finds $J(A)$ (@prop:jrad-finite-dimensional, @alg:jrad-radical).
- A sum of simple modules is Artinian or Noetherian exactly when it is finite (@lem:jrad-semisimple-chains). So over a left Artinian ring a module is Artinian exactly when it is Noetherian, and then it has finite length. In particular the ring is left Noetherian (@thm:jrad-hopkins-levitzki).
- Idempotents lift modulo a nil ideal with the step $a \mapsto 3a^2 - 2a^3$ (@thm:jrad-lifting-idempotents, @alg:jrad-lift), and so do complete orthogonal sets (@prop:jrad-lift-orthogonal). For a left Artinian ring, $P \mapsto P/J(R)P$ matches the principal indecomposable modules with the simple modules (@def:jrad-principal-indecomposable, @prop:jrad-pim-simple).
