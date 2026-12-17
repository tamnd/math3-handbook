---
title: Tóm tắt
source: content/G2-classical-geometry/03-space-isometries/summary.md
source_hash: "df6ec4bb"
translator: agent
reviewed_by: ""
---

- Một phép đẳng cự của không gian là một ánh xạ $x \mapsto Ax + b$ với $A$ thuộc $O(3)$ (@def:isp-orthogonal, @prop:isp-affine). Nó là một tích của nhiều nhất bốn phép phản xạ qua các mặt phẳng (@thm:isp-four-reflections).
- Mỗi phần tử của $SO(3)$ là một phép quay quanh một trục (@thm:isp-euler, @def:isp-axis). Góc của nó suy ra từ $\operatorname{tr} A = 1 + 2\cos\theta$ và trục của nó suy ra từ $A - A^{\mathsf{T}}$ (@prop:isp-trace-angle). Công thức Rodrigues cho ma trận từ trục và góc (@thm:isp-rodrigues).
- Hai phép phản xạ qua các mặt phẳng cho một phép quay hoặc một phép tịnh tiến (@prop:isp-two-reflections). Mỗi phép đẳng cự thuận là phép đồng nhất, một phép tịnh tiến, một phép quay hoặc một phép xoắn vít, và mỗi phép nghịch là một phép phản xạ, một phép đối xứng trượt hoặc một phép quay phản xạ (@def:isp-screw, @def:isp-rotary-reflection, @thm:isp-classification).
- Một đa diện đều $\{p, q\}$ thỏa mãn $1/p + 1/q = 1/2 + 1/E$ (@def:isp-regular-polyhedron, @def:isp-schlafli, @prop:isp-schlafli-inequality). Có đúng năm đa diện đều: $\{3, 3\}$, $\{4, 3\}$, $\{3, 4\}$, $\{5, 3\}$ và $\{3, 5\}$ (@thm:isp-five-solids). Đối ngẫu của $\{p, q\}$ là $\{q, p\}$, với cùng nhóm quay (@def:isp-dual, @prop:isp-dual-group).
- Một nhóm quay đưa mỗi cạnh có hướng đến mọi cạnh có hướng khác có $2E$ phần tử (@prop:isp-order). Các nhóm quay của các khối là $\mathcal{T} \cong A_4$, $\mathcal{O} \cong S_4$ và $\mathcal{I} \cong A_5$, có cấp $12$, $24$ và $60$ (@thm:isp-tetrahedral, @thm:isp-octahedral, @thm:isp-icosahedral).
- Các cực của một nhóm hữu hạn các phép quay thỏa mãn $2(1 - 1/N) = \sum (1 - 1/n_i)$ (@def:isp-pole, @prop:isp-pole-counting). Vậy mỗi nhóm con hữu hạn của $SO(3)$ là $C_n$, $D_n$, $\mathcal{T}$, $\mathcal{O}$ hoặc $\mathcal{I}$ (@thm:isp-finite-so3).
- Một nhóm con hữu hạn của $O(3)$ là một nhóm quay $H$, hoặc $H \times \{\pm I\}$, hoặc một nhóm hỗn hợp $M(K, H)$ (@lem:isp-index-two, @thm:isp-finite-o3).
- Phép tính chính xác trong $\mathbb{Q}(\sqrt{5})$ tìm trục và góc (@alg:isp-axis-angle) và sinh các nhóm từ các phần tử sinh của chúng (@alg:isp-closure).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $O(3)$, $SO(3)$ | nhóm trực giao và nhóm trực giao đặc biệt của các ma trận $3 \times 3$ | @sec:isp-space |
| $E(3)$ | nhóm các phép đẳng cự của không gian | @sec:isp-space |
| $\sigma_\Pi$ | phép phản xạ qua mặt phẳng $\Pi$ | @sec:isp-space |
| $R_{\mathbf{u}, \theta}$ | phép quay một góc $\theta$ quanh vectơ đơn vị $\mathbf{u}$ | @sec:isp-space |
| $\left\{p, q\right\}$ | ký hiệu Schläfli của một đa diện đều | @sec:isp-platonic |
| $\operatorname{Rot}(P)$ | nhóm quay của đa diện $P$ | @sec:isp-solid-groups |
| $\mathcal{T}$ | nhóm tứ diện, nhóm quay của một khối tứ diện đều | @sec:isp-solid-groups |
| $\mathcal{O}$ | nhóm bát diện, nhóm quay của một khối lập phương | @sec:isp-solid-groups |
| $\mathcal{I}$ | nhóm hai mươi mặt, nhóm quay của một khối hai mươi mặt đều | @sec:isp-solid-groups |
| $C_n$ | nhóm cyclic các phép quay một góc là bội của $2\pi/n$ quanh một trục | @sec:isp-finite-subgroups |
| $D_n$ | nhóm nhị diện cấp $2n$, nhóm quay của một $n$-giác đều trong không gian | @sec:isp-finite-subgroups |
| $M(K, H)$ | nhóm hỗn hợp của $H$ trong $K$ | @sec:isp-finite-o3 |
