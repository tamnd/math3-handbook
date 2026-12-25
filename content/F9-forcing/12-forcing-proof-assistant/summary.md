---
title: Summary
---

- A proof assistant knows types and terms. For the independence of CH one must define formulas, derivations and the theory ZFC as data, and build models from types.
- A set can be a tree with an index type, and two trees can be equal as sets (@def:fpax-pset). A universe of types plays the role of an inaccessible cardinal.
- "Independent" says that there is no derivation of $\varphi$ and none of $\neg \varphi$ (@def:fpax-independence-statement).
- In a Boolean-valued model each formula has a value in $\mathbb{B}$ (@def:fpax-boolean-valued-model). The laws of equality hold (@prop:fpax-bvm-equality), and a finite algebra can be computed (@alg:fpax-values). The condition $p$ forces $\varphi$ exactly if $e(p)$ is below the value (@prop:fpax-forcing-values).
- Derivations keep lower bounds of values (@thm:fpax-boolean-soundness), and each axiom of ZFC has the value $1$ (@thm:fpax-bvm-zfc). So a value other than $1$ shows that ZFC does not prove the sentence, if ZFC is consistent (@cor:fpax-independence).
- An algebra with the ccc keeps all cardinals with the value $1$ (@prop:fpax-cardinals). The regular open algebra of $2^{\omega_2 \times \omega}$ gives CH the value $0$ (@thm:fpax-cohen).
- In Lean 3 the independence of CH was proved with Boolean values. In Isabelle/ZF models with and without CH were built from countable transitive models, with 22 instances of replacement.
- On 25 December 2026 we found no published machine proof of GCH in $\mathbf{L}$, of Easton's theorem, of a model of Martin's axiom, or of Scott's theorem.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\mathcal{U}$ | a universe of types | @sec:fpax-sets |
| $(x_i)_{i : \alpha}$ | the tree with the index type $\alpha$ and the branches $x_i$ | @sec:fpax-sets |
| $\Gamma \vdash \varphi$ | there is a derivation of $\varphi$ from $\Gamma$ | @sec:fpax-syntax |
| $x \Rightarrow y$ | the element $\neg x \vee y$ of a Boolean algebra | @sec:fpax-boolean |
| $\mathbf{V}^{\mathbb{B}}$ | the class of all $\mathbb{B}$-names | @sec:fpax-boolean |
| $\lVert \varphi \rVert$ | the value of $\varphi$ in the Boolean-valued model | @sec:fpax-boolean |
| $\sigma^e$ | the $\mathbb{B}$-name of a $\mathbb{P}$-name $\sigma$ | @sec:fpax-boolean |
| $\check{x}$ | the $\mathbb{B}$-name of the set $x$ | @sec:fpax-bvm-zfc |
| $U_{\alpha, n}$ | the set of the tables with a $1$ in row $\alpha$ and column $n$ | @sec:fpax-cohen |
