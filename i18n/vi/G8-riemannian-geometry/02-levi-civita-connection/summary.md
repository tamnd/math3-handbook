---
title: "Tóm tắt"
source: content/G8-riemannian-geometry/02-levi-civita-connection/summary.md
source_hash: "ad73cb97"
translator: agent
reviewed_by: ""
---

- Một liên thông biến $X$ và một lát cắt $s$ thành $\nabla_X s$. Nó tuyến tính trên các hàm theo $X$ và tuân theo quy tắc tích theo $s$ (@def:lcc-connection). Hiệu của hai liên thông là một tensor, và mỗi phân thớ đều có một liên thông (@prop:lcc-affine).
- Trong một khung, $\nabla_X s_j = \omega^i_j(X) s_i$ và $\nabla s = dy + \omega y$. Khi đổi khung, $\omega' = a^{-1} da + a^{-1} \omega a$ (@prop:lcc-connection-matrix).
- Dọc theo một đường cong có đúng một đạo hàm $D_t$ (@thm:lcc-along-curve). Phương trình $D_t s = 0$ cho các đẳng cấu tuyến tính $P_c$ giữa các thớ (@thm:lcc-parallel-transport), và chúng xác định $\nabla$ (@prop:lcc-from-transport).
- Liên thông chuyển sang được các tổng, đối ngẫu, tích tensor, phân thớ các đồng cấu và kéo lùi (@prop:lcc-induced). Một liên thông là liên thông mêtric khi và chỉ khi phép vận chuyển bảo toàn tích trong (@prop:lcc-metric).
- Các dạng độ cong là $\Omega = d\omega + \omega \wedge \omega$ (@thm:lcc-structure). Độ cong triệt tiêu khi và chỉ khi có các khung song song gần mỗi điểm (@thm:lcc-flat).
- Độ cong là phần thẳng đứng của móc Lie của các nâng ngang, sai khác dấu (@prop:lcc-horizontal). Các phân thớ phẳng tương ứng với các đồng cấu $\pi_1(M, p) \to \mathrm{GL}(r)$, sai khác phép liên hợp (@thm:lcc-flat-bundles). Dạng $\operatorname{tr} \Omega$ đóng, và lớp của nó chỉ phụ thuộc vào phân thớ (@prop:lcc-bianchi).
- Một đa tạp Riemann có đúng một liên thông mêtric không có độ xoắn (@thm:lcc-levi-civita). Các công thức @eq:lcc-koszul và @eq:lcc-christoffel cho phép tính nó. Trên một đa tạp con, nó là phần tiếp xúc (@prop:lcc-submanifold).
- Trong một khung trực chuẩn, phương trình $d\theta^i = -\omega^i_j \wedge \theta^j$ với $\omega$ phản đối xứng xác định nó (@thm:lcc-cartan-first). Với một mêtric song bất biến và các trường bất biến trái, $\nabla_X Y = \frac{1}{2} [X, Y]$ (@prop:lcc-biinvariant).
- Dạng Hesse $\operatorname{Hess} f$ là đạo hàm của gradient (@def:lcc-hessian), và $\operatorname{div} X$ là vết của $\nabla X$ (@prop:lcc-divergence). Trường $X$ là một trường Killing khi và chỉ khi $\nabla X$ phản đối xứng (@prop:lcc-killing).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\nabla_X s$ | đạo hàm hiệp biến của lát cắt $s$ dọc theo $X$ | @sec:lcc-connections |
| $\omega^i_j$ | các dạng liên thông trong một khung | @sec:lcc-connections |
| $\Gamma^k_{ij}$ | các ký hiệu Christoffel trong một bản đồ | @sec:lcc-connections |
| $P_c$ | phép vận chuyển song song dọc theo đường cong $c$ | @sec:lcc-curves |
| $R(X, Y)$ | độ cong của $\nabla$ | @sec:lcc-curvature |
| $\Omega^i_j$ | các dạng độ cong trong một khung | @sec:lcc-curvature |
| $\operatorname{Hol}_p(\nabla)$ | nhóm holonomy tại $p$ | @sec:lcc-holonomy |
| $T(X, Y)$ | độ xoắn của $\nabla$ | @sec:lcc-levi-civita |
| $\operatorname{Hess} f$ | dạng Hesse của $f$ | @sec:lcc-frames |
