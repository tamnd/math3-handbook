---
title: "Tóm tắt"
source: content/A8-representations-of-finite-groups/05-induction-reciprocity/summary.md
source_hash: "901af860"
translator: agent
reviewed_by: ""
---

- Phép thu hẹp giữ nguyên không gian và bỏ qua các phần tử nằm ngoài $H$, và $\langle \operatorname{Res}\chi, \operatorname{Res}\chi \rangle_H \le [G : H]$ với $\chi$ bất khả quy (@def:indr-restriction, Mục 5.1).
- Biểu diễn cảm sinh có các ma trận đơn thức theo khối, và đặc trưng của nó là $\operatorname{Ind}\psi(g) = \frac{1}{|H|}\sum_x \psi^{\circ}(x^{-1}gx)$, hay $\frac{|G|}{|H||C|}\sum_{h \in C \cap H}\psi(h)$ trên một lớp $C$ (@thm:indr-induced-character).
- Luật thuận nghịch Frobenius: $\langle \operatorname{Ind}\psi, \varphi \rangle_G = \langle \psi, \operatorname{Res}\varphi \rangle_H$ (@thm:indr-frobenius-reciprocity). Vậy $\operatorname{Ind}(\psi \cdot \operatorname{Res}\varphi) = \operatorname{Ind}\psi \cdot \varphi$, và mỗi $\chi$ bất khả quy nằm trong một $\operatorname{Ind}\psi$ nào đó (@prop:indr-push-pull, @cor:indr-constituent).
- Một đặc trưng hoán vị là $\operatorname{Ind}_H^G 1$, chuẩn của nó là hạng, và $\pi - 1$ bất khả quy đúng khi tác động là bắc cầu kép (@prop:indr-rank, @thm:indr-doubly-transitive).
- Phép cảm sinh từ các nhóm con abel chặn các bậc bởi chỉ số và cho các bảng của $A_4$, $S_4$, $D_n$ và $F_{20}$ (@prop:indr-abelian-subgroup).
- Mỗi đặc trưng là một tổ hợp hữu tỉ của các đặc trưng cảm sinh từ các nhóm con cyclic (@thm:indr-artin), và là một tổ hợp nguyên của các đặc trưng cảm sinh từ các nhóm con sơ cấp (@thm:indr-brauer).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\operatorname{Res}^G_H$ | phép thu hẹp từ $G$ về một nhóm con $H$, của một biểu diễn hay của một hàm lớp | @sec:indr-opening |
| $\operatorname{Ind}_H^G$ | phép cảm sinh từ một nhóm con $H$ lên $G$, của một biểu diễn hay của một hàm lớp | @sec:indr-induced |
| $\psi^{\circ}$ | hàm $\psi$ trên $H$ được mở rộng lên $G$ bằng 0 bên ngoài $H$ | @sec:indr-induced |
| $\pi$ | đặc trưng hoán vị của một tác động của $G$ trên một tập hữu hạn, $\pi(g)$ là số điểm mà $g$ giữ cố định | @sec:indr-permutation |
