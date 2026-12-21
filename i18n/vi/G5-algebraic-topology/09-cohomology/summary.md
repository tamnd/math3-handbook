---
title: "Tóm tắt"
source: content/G5-algebraic-topology/09-cohomology/summary.md
source_hash: "00000000"
translator: agent
reviewed_by: ""
---

- Một đối xích bậc $n$ là một đồng cấu $\varphi \colon C_n \to G$, với đối biên $\delta \varphi = \varphi \circ \partial$. Một đối chu trình không nhất thiết là một đối biên, và một cái lỗ là vật cản (@eq:coh-annulus, @eq:coh-coboundary).
- Tích tensor thỏa $\mathbb{Z}/n \otimes B \cong B / n B$ và khớp phải. Đồng điều với hệ số là đồng điều của $C_\bullet \otimes G$ (@def:coh-tensor, @lem:coh-tensor-rules, @lem:coh-right-exact, @eq:coh-coefficients, @prop:coh-rp2).
- Các nhóm con của các nhóm abel tự do là tự do, nên mỗi nhóm abel có một giải thức tự do $0 \to F_1 \to F_0 \to A \to 0$ (@def:coh-resolution, @prop:coh-subgroup-free).
- $\operatorname{Ext}(A, G)$ là đối hạt nhân của $\operatorname{Hom}(F_0, G) \to \operatorname{Hom}(F_1, G)$ và $\operatorname{Tor}(A, G)$ là hạt nhân của $F_1 \otimes G \to F_0 \otimes G$, không phụ thuộc vào giải thức. $\operatorname{Ext}(\mathbb{Z}/n, G) \cong G / n G$, và $\operatorname{Tor}(\mathbb{Z}/n, G)$ là phần xoắn bậc $n$ của $G$ (@def:coh-ext, @def:coh-tor, @thm:coh-ext-well-defined, @prop:coh-ext-cyclic, @prop:coh-tor-cyclic).
- Đối đồng điều kỳ dị $H^n(X; G)$ là đối đồng điều của $\operatorname{Hom}(C_\bullet(X), G)$, và nó thỏa các đối ngẫu của các tiên đề của đồng điều. Đối đồng điều đơn hình, tế bào và kỳ dị trùng nhau (@def:coh-cochain, @lem:coh-dual, @def:coh-cohomology, @thm:coh-cohomology-axioms, @prop:coh-cellular).
- Định lý hệ số phổ dụng: với một phức xích tự do $C$, dãy $0 \to \operatorname{Ext}(H_{n-1}(C), G) \to H^n(C; G) \to \operatorname{Hom}(H_n(C), G) \to 0$ là khớp và tự nhiên, và nó chẻ ra, nhưng không tự nhiên. Với $G = \mathbb{Z}$, phần tự do ở lại bậc $n$ còn phần xoắn dời lên một bậc (@thm:coh-uct, @eq:coh-uct-space, @eq:coh-uct-z).
- Với đồng điều, các số hạng là $H_n(C) \otimes G$ và $\operatorname{Tor}(H_{n-1}(C), G)$. Một ánh xạ xích giữa các phức tự do mà là đẳng cấu trên đồng điều thì cũng là đẳng cấu với mọi hệ số (@thm:coh-uct-homology, @cor:coh-quasi-iso, @alg:coh-coboundary, @alg:coh-uct).
- $H^k(\mathbb{R}P^n)$ là $\mathbb{Z}/2$ ở các bậc chẵn $0 < k \le n$, chai Klein có $H^* = \mathbb{Z}, \mathbb{Z}, \mathbb{Z}/2$ và $L(m, r)$ có $H^* = \mathbb{Z}, 0, \mathbb{Z}/m, \mathbb{Z}$. Đồng điều tự do cho $H^n(X; G) \cong G^{b_n}$ (@prop:coh-rpn, @eq:coh-klein-boundary, @eq:coh-lens, @prop:coh-free-case).
- $H^1(X; G) \cong \operatorname{Hom}(\pi_1(X, x_0), G)$, và với một phức CW liên thông thì $[X, S^1] \cong H^1(X; \mathbb{Z})$ qua $[f] \mapsto f^* u$. Đường tròn biểu diễn $H^1(\cdot; \mathbb{Z})$ (@prop:coh-h1-hom, @thm:coh-circle-maps, Mục 9.8).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\delta$ | đối biên $\varphi \mapsto \varphi \circ \partial$ của các đối xích, và đồng cấu nối của một dãy khớp dài trong đối đồng điều | @sec:coh-examples |
| $A \otimes B$, $a \otimes b$ | tích tensor của các nhóm abel và các phần tử của nó | @sec:coh-coefficients |
| $H_n(X; G)$ | đồng điều với hệ số trong $G$ | @sec:coh-coefficients |
| $\operatorname{Ext}(A, G)$ | nhóm Ext của $A$ và $G$ | @sec:coh-ext |
| $\operatorname{Tor}(A, G)$ | nhóm Tor của $A$ và $G$ | @sec:coh-ext |
| $Z^n(C)$, $B^n(C)$ | các đối chu trình và các đối biên của một phức đối xích | @sec:coh-cohomology |
| $C^n(X; G)$ | các đối xích kỳ dị bậc $n$ của $X$ với giá trị trong $G$ | @sec:coh-cohomology |
| $H^n(X; G)$, $H^n(X, A; G)$ | đối đồng điều kỳ dị của một không gian và của một cặp | @sec:coh-cohomology |
| $f^\sharp$ | ánh xạ đối xích $\varphi \mapsto \varphi \circ f_\sharp$ cảm sinh bởi một ánh xạ $f$ | @sec:coh-cohomology |
| $\operatorname{Hom}(A, G)$ | nhóm các đồng cấu từ $A$ tới $G$ | @sec:coh-ext |
| $\operatorname{ev}$ | phép đánh giá $H^n(C; G) \to \operatorname{Hom}(H_n(C), G)$, $\operatorname{ev}[\varphi]([z]) = \varphi(z)$ | @sec:coh-uct |
| $[X, S^1]$ | nhóm các lớp đồng luân của các ánh xạ từ $X$ vào đường tròn | @sec:coh-circle-maps |
| $u$ | lớp trong $H^1(S^1)$ cho bậc của mỗi vòng | @sec:coh-circle-maps |
| $\Theta$ | đẳng cấu $[X, S^1] \to H^1(X; \mathbb{Z})$, $[f] \mapsto f^* u$ | @sec:coh-circle-maps |
