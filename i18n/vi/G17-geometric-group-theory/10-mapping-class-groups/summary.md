---
title: "Tóm tắt"
source: content/G17-geometric-group-theory/10-mapping-class-groups/summary.md
source_hash: "0072816f"
translator: agent
reviewed_by: ""
---

- Hai đường cong có số giao điểm nhỏ nhất khi và chỉ khi chúng không có đa giác hai đỉnh (@thm:mcgs-bigon). Trên mặt xuyến, số này là $|ps - qr|$ (@prop:mcgs-torus-curves).
- Nhóm này là tầm thường với đĩa, là $\mathbb{Z}$ với hình vành khăn, và là $\mathrm{SL}(2, \mathbb{Z})$ với mặt xuyến (@lem:mcgs-alexander, @prop:mcgs-annulus, @thm:mcgs-torus). Một lớp được xác định bởi các ảnh của những cung cắt mặt thành các đĩa (@lem:mcgs-arcs).
- Các phép xoắn Dehn thỏa mãn $i(T_a^k(b), b) = |k|\,i(a, b)^2$ (@prop:mcgs-twist-formula). Chúng giao hoán khi và chỉ khi $i(a, b) = 0$ (@cor:mcgs-twist-facts), và thỏa mãn hệ thức bện nếu $i(a, b) = 1$ (@prop:mcgs-braid-relation).
- Hữu hạn phép xoắn sinh ra $\operatorname{Mod}(S_g)$ (@thm:mcgs-dehn-lickorish). Với $g \geq 3$, hệ thức đèn lồng chứng tỏ rằng mỗi thương abel là tầm thường (@prop:mcgs-lantern, @thm:mcgs-perfect).
- Tác động lên đồng điều ánh xạ nhóm này lên $\mathrm{Sp}(2g, \mathbb{Z})$, và hạt nhân là nhóm Torelli (@thm:mcgs-symplectic, @def:mcgs-torelli).
- Đồ thị cung là hyperbolic với một hằng số chung cho mọi mặt (@thm:mcgs-arc-graph), nhưng $\operatorname{Mod}(S_g)$ không hyperbolic với $g \geq 2$ (@prop:mcgs-not-hyperbolic).
- Một lớp là tuần hoàn, khả quy hoặc giả Anosov (@thm:mcgs-nielsen-thurston). Trên mặt xuyến, vết quyết định điều này (@prop:mcgs-torus-classes).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $S_g$, $S_{g,n}$ | mặt đóng có định hướng và có giống $g$, không có và có $n$ điểm đánh dấu | @sec:mcgs-curves |
| $i(a, b)$ | số giao hình học | @sec:mcgs-curves |
| $x \cdot y$ | số giao đại số, với $b \cdot a = 1$ trên mặt xuyến | @sec:mcgs-curves |
| $\operatorname{Mod}(S)$, $\operatorname{PMod}(S)$ | nhóm lớp ánh xạ, và nhóm con của nó cố định mỗi điểm đánh dấu | @sec:mcgs-definition |
| $T_a$ | phép xoắn Dehn trái dọc theo $a$ | @sec:mcgs-twists |
| $\mathcal{I}(S_g)$ | nhóm Torelli | @sec:mcgs-homology |
| $\mathcal{A}(S)$, $\mathcal{C}(S_g)$ | đồ thị cung và đồ thị đường cong | @sec:mcgs-graphs |
| $\mathcal{P}(a, b)$ | đường đi kỳ lân từ $a$ đến $b$ | @sec:mcgs-graphs |
