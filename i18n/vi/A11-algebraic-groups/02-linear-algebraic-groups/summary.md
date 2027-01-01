---
title: "Tóm tắt"
source: content/A11-algebraic-groups/02-linear-algebraic-groups/summary.md
source_hash: "f45cf462"
translator: agent
reviewed_by: ""
---

- Một nhóm đại số tuyến tính là một đa tạp afin có luật nhóm cho bởi các cấu xạ (@def:lnag-linear-algebraic-group). Theo @thm:agsc-points, nhóm đó là một lược đồ nhóm trơn, và @prop:lnag-embedding nhúng nhóm đó vào một $\mathrm{GL}_n$ nào đó như một nhóm con đóng.
- Bao đóng của một nhóm con là một nhóm con, và các tâm hóa tử và các chuẩn hóa tử của các nhóm con đóng là các nhóm con đóng (@prop:lnag-subgroup).
- Thành phần đơn vị $G^\circ$ là một nhóm con chuẩn tắc đóng có chỉ số hữu hạn. Các lớp kề của nhóm con này là các thành phần của $G$, và mỗi nhóm con đóng có chỉ số hữu hạn chứa thành phần đơn vị (@thm:lnag-identity-component).
- Các họ bất khả quy đi qua $e$ sinh ra một nhóm con đóng liên thông, và nhóm con đó là một tích của nhiều nhất $2\dim G$ tập trong họ (@prop:lnag-generation). Vậy nhóm giao hoán tử của hai nhóm con đóng liên thông lại là một nhóm con đóng liên thông (@cor:lnag-commutator).
- Các nhóm $\mathrm{GL}_n$, $\mathrm{SL}_n$, $D_n$, $B_n$, $U_n$ và $\mathrm{Sp}_{2m}$ mỗi nhóm có một thành phần. Nhóm $\mathrm{SO}_n = \mathrm{O}(q_n)^\circ$ được định nghĩa trong mọi đặc số. Khi $\operatorname{char} k \neq 2$, nhóm này có chỉ số $2$ trong $\mathrm{O}(q_n)$ và là hạt nhân của $\det$ (@exr:lnag-so-connected). Với $n = 2$, chỉ số là $2$ trong mọi đặc số (@ex:lnag-o2). Khi $\operatorname{char} k = 2$ và $n$ lẻ, $\mathrm{O}(q_n)$ liên thông.
- Mỗi quỹ đạo là mở trong bao đóng của quỹ đạo đó, và biên là một hợp các quỹ đạo có số chiều nhỏ hơn (@prop:lnag-orbit). Các quỹ đạo có số chiều nhỏ nhất là đóng (@cor:lnag-closed-orbit), và ảnh của một đồng cấu là một nhóm con đóng (@prop:lnag-image).
- $\operatorname{Lie}(G) = T_eG$ có số chiều của $G$. Với $G \subseteq \mathrm{GL}_n$, các số hạng tuyến tính của iđêan của $G$ cắt ra đại số Lie này, và móc là $XY - YX$ (@thm:lnag-lie-algebra).
- $\operatorname{Ad}(g)X = gXg^{-1}$ cho một biểu diễn hữu tỉ với $d\operatorname{Ad} = \operatorname{ad}$ (@prop:lnag-ad), và $\operatorname{Lie} Z_G(g) \subseteq \mathfrak{g}^{\operatorname{Ad} g}$ (@prop:lnag-centralizer-lie).
- $\dim G = \dim \ker \varphi + \dim \varphi(G)$ và $\varphi(G^\circ) = \varphi(G)^\circ$ (@thm:lnag-homomorphism-dimension); $\dim Gx = \dim G - \dim G_x$ (@cor:lnag-orbit-dimension).
- Trong đặc số $0$, $\operatorname{Lie}(H \cap K) = \operatorname{Lie}(H) \cap \operatorname{Lie}(K)$ (@prop:lnag-char-zero-intersection). Trong đặc số $p$, đẳng thức này không đúng (@ex:lnag-strict), và Frobenius là một đồng cấu song ánh nhưng không phải là một đẳng cấu (@ex:lnag-frobenius).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $k[G]$ | vành tọa độ của $G$, bằng $\mathcal{O}(G)$ | @sec:lnag-definition |
| $J_H$ | iđêan các hàm trên $G$ triệt tiêu trên một nhóm con đóng $H$ | @sec:lnag-definition |
| $D_n$ | nhóm các ma trận đường chéo khả nghịch cỡ $n \times n$ | @sec:lnag-definition |
| $B_n$ | nhóm các ma trận tam giác trên khả nghịch cỡ $n \times n$ | @sec:lnag-definition |
| $U_n$ | nhóm con của $B_n$ gồm các ma trận có các phần tử đường chéo bằng $1$ | @sec:lnag-definition |
| $Z_G(S)$ | tâm hóa tử của $S$ trong $G$ | @sec:lnag-definition |
| $N_G(H)$ | chuẩn hóa tử của $H$ trong $G$ | @sec:lnag-definition |
| $G^\circ$ | thành phần đơn vị của $G$ | @sec:lnag-identity-component |
| $q_n$ | dạng toàn phương chẻ ra trên $k^n$ | @sec:lnag-identity-component |
| $\mathrm{O}(q_n)$ | nhóm trực giao của $q_n$ | @sec:lnag-identity-component |
| $\mathrm{SO}_n$ | nhóm trực giao đặc biệt, tức là thành phần đơn vị của nhóm trực giao của $q_n$ | @sec:lnag-identity-component |
| $J_m$ | ma trận của dạng thay phiên chuẩn trên $k^{2m}$, với các khối $1_m$ và $-1_m$ | @sec:lnag-identity-component |
| $\mathrm{Sp}_{2m}$ | nhóm symplectic gồm các $g$ với $g^{\mathsf T}J_mg = J_m$ | @sec:lnag-identity-component |
| $(H, K)$ | nhóm con sinh bởi các giao hoán tử $hkh^{-1}k^{-1}$ | @sec:lnag-identity-component |
| $G_x$ | nhóm con ổn định của một điểm $x$ | @sec:lnag-orbits |
| $\mathfrak{g}$ | đại số Lie $\operatorname{Lie}(G)$ của $G$ | @sec:lnag-lie-algebra |
| $d\varphi$ | vi phân tại $e$ của một đồng cấu nhóm đại số $\varphi$ | @sec:lnag-lie-algebra |
| $\operatorname{Int} g$ | phép liên hợp $x \mapsto gxg^{-1}$ bởi $g$ | @sec:lnag-adjoint |
| $\operatorname{Ad}(g)$ | đạo hàm tại $e$ của phép liên hợp $h \mapsto g h g^{-1}$, là $X \mapsto g X g^{-1}$ với các nhóm ma trận | @sec:lnag-adjoint |
| $F$ | Frobenius $x \mapsto x^p$ của nhóm cộng $\mathbb{G}_a$ | @sec:lnag-separable |
