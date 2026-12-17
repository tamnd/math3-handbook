---
title: Tóm tắt
source: content/G2-classical-geometry/02-plane-isometries/summary.md
source_hash: "3d9fcf20"
translator: agent
reviewed_by: ""
---

- Một phép đẳng cự của mặt phẳng giữ nguyên khoảng cách (@def:ipl-isometry). Nó biến đường thẳng vào đường thẳng (@lem:ipl-lines-to-lines), và nó được xác định bởi ảnh của ba điểm không nằm trên một đường thẳng (@thm:ipl-three-point).
- Phép phản xạ qua một đường thẳng hoán đổi hai phía của đường thẳng đó (@def:ipl-reflection). Mỗi phép đẳng cự là tích của nhiều nhất ba phép phản xạ, nên nó là một song ánh (@thm:ipl-three-reflections), và hai tam giác có các cạnh bằng nhau sai khác nhau đúng một phép đẳng cự (@cor:ipl-triangles).
- Mỗi phép đẳng cự là một ánh xạ $x \mapsto Ax + b$ với $A$ thuộc nhóm trực giao $O(2)$ (@thm:ipl-affine, @def:ipl-orthogonal-group). Các phần tử của $O(2)$ là các ma trận quay $R_\theta$ và các ma trận phản xạ $S_\varphi$ (@prop:ipl-o2). Nhóm Euclid $E(2)$ là tích nửa trực tiếp $\mathbb{R}^2 \rtimes O(2)$ (@def:ipl-euclidean-group, @prop:ipl-semidirect).
- Một phép đẳng cự là thuận khi $\det A = 1$ và là nghịch khi $\det A = -1$ (@def:ipl-direct). Tích của một số chẵn phép phản xạ là thuận, và tích của một số lẻ phép phản xạ là nghịch (@cor:ipl-orientation).
- Hai phép phản xạ cho một phép tịnh tiến hoặc một phép quay (@prop:ipl-two-reflections). Mỗi phép đẳng cự là ánh xạ đồng nhất, một phép tịnh tiến, một phép quay, một phép phản xạ hoặc một phép đối xứng trượt (@def:ipl-glide, @thm:ipl-chasles).
- Hai phép quay cho một phép quay hoặc một phép tịnh tiến (@prop:ipl-rotation-product). Phép liên hợp dời tâm, gương hoặc vectơ bằng ánh xạ liên hợp (@prop:ipl-conjugation). Một nhóm hữu hạn các phép đẳng cự là nhóm cyclic hoặc nhóm nhị diện và giữ nguyên một điểm (@thm:ipl-leonardo).
- Một phép đồng dạng nhân mọi khoảng cách với một tỉ số $k$, và nó là một ánh xạ $x \mapsto kAx + b$ (@def:ipl-similarity, @prop:ipl-similarity-form). Với $k \ne 1$, nó có một tâm duy nhất (@thm:ipl-similarity-fixed-point). Trong số phức, các phép đồng dạng thuận là $z \mapsto az + b$ và các phép đồng dạng nghịch là $z \mapsto a\overline{z} + b$ (@prop:ipl-complex-form).
- Với dữ liệu hữu tỉ chính xác, một chương trình tìm được loại của một phép đẳng cự (@alg:ipl-classify) và một danh sách ngắn nhất các phép phản xạ cho nó (@alg:ipl-decompose).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\tau_{\mathbf{v}}$ | phép tịnh tiến theo vectơ $\mathbf{v}$ | @sec:ipl-isometries |
| $\rho_{P, \theta}$ | phép quay quanh điểm $P$ một góc $\theta$ | @sec:ipl-isometries |
| $\sigma_\ell$ | phép phản xạ qua đường thẳng $\ell$ | @sec:ipl-reflections |
| $O(2)$ | nhóm trực giao các ma trận $2 \times 2$ | @sec:ipl-affine |
| $SO(2)$ | nhóm trực giao đặc biệt các ma trận $2 \times 2$ | @sec:ipl-affine |
| $E(2)$ | nhóm Euclid của mặt phẳng | @sec:ipl-affine |
| $\delta_{C, k}$ | phép vị tự tâm $C$ hệ số $k$ | @sec:ipl-similarities |
