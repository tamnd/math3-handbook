---
title: Summary
---

- The quaternion algebra $(a, b)_k$ has the basis $1, i, j, ij$ with $i^2 = a$, $j^2 = b$ and $ji = -ij$ (@def:csa-quaternion-algebra). The norm $N(x) = x\bar x$ is multiplicative, and $x$ is a unit exactly when $N(x) \neq 0$ (@prop:csa-quaternion-norm). It is a division ring or $M_2(k)$ (@prop:csa-quaternion-simple).
- A central simple algebra is simple with center $k$ (@def:csa-central-simple). It is $M_n(D)$ for a central division algebra $D$, and its dimension is a square (@prop:csa-dimension-square). Tensor products of central simple algebras are central simple (@thm:csa-tensor, @prop:csa-opposite).
- Each automorphism of a central simple algebra is inner (@thm:csa-skolem-noether). So $\operatorname{Aut}_k M_n(k) \cong \mathrm{GL}_n(k)/k^\times$, and $\operatorname{Aut}_{\mathbb{R}} \mathbb{H} \cong \mathrm{SO}(3)$ by rotations (@prop:csa-rotations).
- For a simple subalgebra $B$ of a central simple $A$, $\dim B \cdot \dim C_A(B) = \dim A$ and $C_A(C_A(B)) = B$ (@def:csa-centralizer, @thm:csa-double-centralizer). A maximal subfield of a central division algebra of degree $n$ has degree $n$ (@prop:csa-maximal-subfield), and it splits the algebra (@def:csa-splitting-field, @prop:csa-subfield-splits). For example, $\mathbb{C}$ splits $\mathbb{H}$ (@prop:csa-h-tensor-c).
- Brauer classes form the group $\operatorname{Br}(k)$ under $\otimes$ (@def:csa-brauer-equivalence, @thm:csa-brauer-group). By Frobenius's theorem, $\operatorname{Br}(\mathbb{R}) \cong \mathbb{Z}/2$ (@thm:csa-frobenius, @eq:csa-br-r). A finite division ring is a field (@thm:csa-little-wedderburn), so $\operatorname{Br}(\mathbb{F}_q) = 0$, and @alg:csa-split splits $(a, b)_{\mathbb{F}_p}$.
