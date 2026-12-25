---
title: "Tóm tắt"
source: content/A8-representations-of-finite-groups/04-character-tables/summary.md
source_hash: "fcbe3a3d"
translator: agent
reviewed_by: ""
---

- Bảng đặc trưng là ma trận vuông gồm các giá trị $\chi_i(g_j)$, với các đặc trưng bất khả quy là các hàng và các lớp là các cột (@def:ctab-table).
- Các cột cũng trực giao: $\sum_\chi \chi(g)\overline{\chi(h)}$ bằng $|C_G(g)|$ khi $g$ và $h$ liên hợp và bằng $0$ trong trường hợp còn lại. Vậy bảng cho các cỡ của lớp, và một hàng bị thiếu suy ra được từ các hàng khác (@thm:ctab-column-orthogonality).
- Hạt nhân $\ker\chi = \{g : \chi(g) = \chi(1)\}$ được đọc từ hàng, và các nhóm con chuẩn tắc là các giao của các hạt nhân. Bảng cho thấy $G$ có là nhóm đơn hay không (@prop:ctab-kernel, @thm:ctab-normal-subgroups, @cor:ctab-simple).
- Tâm là nơi $|\chi(g)| = \chi(1)$ với mọi $\chi$, và $G'$ là giao của các hạt nhân của các đặc trưng tuyến tính (@prop:ctab-centre, @prop:ctab-derived).
- Các đặc trưng của $G/N$ được nâng thành đúng các đặc trưng của $G$ có $N$ nằm trong hạt nhân (@prop:ctab-lift).
- Bảng của $G \times H$ là tích của các bảng, và $D_4$ và $Q_8$ có cùng một bảng (@prop:ctab-direct-product, @prop:ctab-d4-q8).
- Bảng của $A_5$ có các giá trị $\varphi = (1 + \sqrt{5})/2$ và $1 - \varphi$, và nó cho thấy một lần nữa rằng $A_5$ là nhóm đơn (@thm:ctab-a5).
- Các hằng số lớp $a_{ijk}$ đếm số nghiệm của $xy = g_k$ trong hai lớp, và bảng cho các hằng số này. Có $k|G|$ cặp giao hoán (@thm:ctab-class-constants, @prop:ctab-commuting-pairs).
- Các ma trận lớp giao hoán với nhau, và các vectơ riêng chung của chúng cho các hàng. Phương pháp Dixon làm việc theo modulo một số nguyên tố $p \equiv 1 \pmod e$ và khôi phục các giá trị chính xác (@alg:ctab-dixon, @alg:ctab-check).
- Bảng không cho cấp của các phần tử hay các ánh xạ lũy thừa, và $D_4$ và $Q_8$ cho thấy điều đó (@sec:ctab-limits).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $U_{\chi C}$ | bảng có trọng số, $\chi(g_C)$ nhân với căn bậc hai của cỡ của $C$ chia cho cấp của $G$, một ma trận unita | @sec:ctab-columns |
| $\ker\chi$ | hạt nhân của một đặc trưng $\chi$, gồm các phần tử $g$ với $\chi(g) = \chi(1)$ | @sec:ctab-kernels |
| $\tilde{\chi}$ | nâng của một đặc trưng $\psi$ của $G/N$, hợp của $\psi$ với $G \to G/N$ | @sec:ctab-kernels |
| $\varphi$ | tỉ số vàng $(1 + \sqrt{5})/2$ | @sec:ctab-small |
| $a_{ijk}$ | hằng số lớp, hệ số của $z_k$ trong $z_i z_j$ | @sec:ctab-class-algebra |
