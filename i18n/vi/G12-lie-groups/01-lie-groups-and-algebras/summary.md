---
title: "Tóm tắt"
source: content/G12-lie-groups/01-lie-groups-and-algebras/summary.md
source_hash: "3f485620"
translator: agent
reviewed_by: ""
---

- Bốn phép xoay một góc nhỏ $t$ quanh hai trục cố định cho một phép xoay góc khoảng $t^2$ (@prop:gliea-four-turns). Móc là tác dụng này.
- Các nhóm của một dạng trên $\mathbb{R}$, $\mathbb{C}$ và $\mathbb{H}$ là các nhóm Lie ma trận. Một chứng minh chung tìm các số chiều và các đại số Lie của chúng (@prop:gliea-classical-dimensions).
- Một ma trận quaternion là một ma trận phức giao hoán với $J$ (@prop:gliea-quaternionic).
- $G_0$ là một nhóm con chuẩn tắc vừa mở vừa đóng, và các lớp kề của nó là các thành phần. Một nhóm con chuẩn tắc rời rạc của một nhóm liên thông nằm trong tâm (@prop:gliea-components).
- $U(n)$, $SU(n)$, $SO(n)$, $Sp(n)$ và $SL(n)$ liên thông (@prop:gliea-connected).
- Một đồng cấu có hạng hằng. Hạt nhân của nó là một nhóm Lie với đại số Lie $\ker dF_e$ (@prop:gliea-constant-rank). Một đồng cấu song ánh là một đẳng cấu, nếu tôpô có cơ sở đếm được (@cor:gliea-bijective).
- Đại số Lie của $N \rtimes H$ là $\mathfrak{n} \oplus \mathfrak{h}$, ở đó $\mathfrak{h}$ tác động bằng các phép suy dẫn (@prop:gliea-semidirect-algebra).
- Đạo hàm của $\operatorname{Ad}$ là $\operatorname{ad}$, và $\operatorname{Ad}(\exp X) = e^{\operatorname{ad} X}$ (@thm:gliea-ad).
- Với một nhóm liên thông, $\ker \operatorname{Ad} = Z(G)$, và $G$ abel đúng khi $\mathfrak{g}$ abel (@cor:gliea-center).
- $\mathfrak{su}(2)$ và $\mathfrak{sl}(2, \mathbb{R})$ là các dạng thực của $\mathfrak{sl}(2, \mathbb{C})$ và không đẳng cấu với nhau (@prop:gliea-two-real-forms). Một nhóm Lie phức compact liên thông là abel (@prop:gliea-compact-complex).
- Đại số Lie của nhóm bảo toàn các dạng đã cho là một không gian null (@alg:gliea-lie-algebra).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $R_x(t)$, $R_y(t)$ | các phép xoay góc $t$ quanh các trục $x$ và $y$ | @sec:gliea-opening |
| $J$ | ánh xạ của $\mathbb{C}^{2n}$ đến từ phép nhân bên phải với $j$ | @sec:gliea-classical |
| $Sp(n)$ | nhóm symplectic compact, gồm các ma trận quaternion | @sec:gliea-classical |
| $Sp(2n, \mathbb{R})$, $Sp(2n, \mathbb{C})$ | các nhóm symplectic của dạng thay phiên $J_n$ | @sec:gliea-classical |
| $J_n$ | ma trận có các khối $0, I$ và $-I, 0$ | @sec:gliea-classical |
| $I_{p,q}$ | ma trận đường chéo có $p$ phần tử $1$ và $q$ phần tử $-1$ | @sec:gliea-classical |
| $O(p, q)$, $U(p, q)$ | các nhóm của dạng $I_{p,q}$ | @sec:gliea-classical |
| $G_0$ | thành phần đơn vị của $G$ | @sec:gliea-components |
| $Z(G)$ | tâm của $G$ | @sec:gliea-components |
| $N \rtimes H$ | tích nửa trực tiếp | @sec:gliea-semidirect |
| $E(n)$ | nhóm các phép đẳng cự của $\mathbb{R}^n$ | @sec:gliea-semidirect |
| $\mathbb{R}^{1,3}$ | $\mathbb{R}^4$ với dạng $I_{1,3}$, thời gian đứng trước | @sec:gliea-semidirect |
| $\mathrm{Heis}$ | nhóm Heisenberg | @sec:gliea-semidirect |
| $C_g$ | phép liên hợp $h \mapsto ghg^{-1}$ | @sec:gliea-adjoint |
| $\operatorname{Ad}(g)$ | đạo hàm tại $e$ của phép liên hợp $C_g$, là $X \mapsto gXg^{-1}$ với các ma trận | @sec:gliea-adjoint |
| $\operatorname{ad} X$ | ánh xạ $Y \mapsto [X, Y]$ | @sec:gliea-adjoint |
| $\mathfrak{z}(\mathfrak{g})$ | tâm của $\mathfrak{g}$ | @sec:gliea-adjoint |
| $\mathfrak{g}_{\mathbb{C}}$ | phức hóa của $\mathfrak{g}$ | @sec:gliea-complex |
| $\kappa$ | dạng Killing | @sec:gliea-complex |
