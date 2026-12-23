---
title: "Tóm tắt"
source: content/G12-lie-groups/04-lie-correspondence/summary.md
source_hash: "c90622cb"
translator: agent
reviewed_by: ""
---

- Mỗi đại số con $\mathfrak{h}$ của $\mathfrak{g}$ ứng với đúng một nhóm con Lie liên thông, là nhóm được sinh bởi $\exp \mathfrak{h}$ (@thm:lcor-subgroup). Một ánh xạ trơn vào $G$ có giá trị trong nhóm con ấy cũng trơn khi xem như một ánh xạ vào nhóm con ấy (@lem:lcor-leaf).
- Phủ phổ dụng của một nhóm Lie liên thông là một nhóm Lie. Hạt nhân của phép chiếu rời rạc, nằm trong tâm và đẳng cấu với $\pi_1(G)$ (@thm:lcor-universal-cover-group). Vậy $\pi_1(G)$ giao hoán (@prop:lcor-pi1-abelian).
- Nếu $G$ đơn liên thì mỗi đồng cấu giữa các đại số tích phân được thành đúng một đồng cấu giữa các nhóm (@thm:lcor-integrate). Với một $G$ liên thông, một đồng cấu như thế tích phân được lên nhóm đúng khi tích phân của đồng cấu ấy trên $\widetilde G$ tầm thường trên $\pi_1(G)$ (@cor:lcor-descend).
- Mỗi đại số Lie thực hữu hạn chiều là đại số của một nhóm Lie đơn liên (@thm:lcor-lie-third). Chứng minh đầy đủ khi tâm bằng $0$ và với các đại số giải được, còn trong các trường hợp khác nó dùng định lý Ado.
- Các nhóm liên thông có cùng một đại số là các thương của nhóm đơn liên theo các nhóm con rời rạc nằm trong tâm (@cor:lcor-equivalence).
- $\mathrm{Spin}(n)$ là $SU(2)$, $SU(2) \times SU(2)$, $Sp(2)$ và $SU(4)$ với $n = 3, 4, 5, 6$. $SL(2, \mathbb{C})$ phủ $SO(1, 3)_0$ (@thm:lcor-low-rank).
- Nhóm phủ phổ dụng của $SL(2, \mathbb{R})$ không phải là một nhóm các ma trận (@thm:lcor-not-matrix).
- $SU(n)$ và $SL(n, \mathbb{C})$ có cùng các biểu diễn, liên tục và chỉnh hình (@prop:lcor-unitary-trick).
- Một đường gồm các phép quay được nâng từng bước (@alg:lcor-lift). Góc của nhân tử cực cho số vòng quấn trong $SL(2, \mathbb{R})$ (@alg:lcor-winding).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\mathcal{D}^{\mathfrak{h}}$ | phân bố bất biến trái của đại số con $\mathfrak{h}$ | @sec:lcor-subgroups |
| $\widetilde{G}$ | nhóm phủ phổ dụng của $G$ | @sec:lcor-universal-cover |
| $\widetilde{F}$ | tích phân của một đồng cấu trên nhóm phủ phổ dụng | @sec:lcor-integrate |
| $\operatorname{Aut}(G)$ | nhóm các tự đẳng cấu của $G$ | @sec:lcor-third |
| $\mathrm{Spin}(n)$ | nhóm spin, tức là nhóm phủ phổ dụng của $SO(n)$ | @sec:lcor-spin |
| $\varphi_{\mathbb{C}}$ | mở rộng tuyến tính phức của $\varphi$ | @sec:lcor-not-matrix |
| $V_m$ | các đa thức thuần nhất bậc $m$ của hai biến, một biểu diễn của $SU(2)$ có số chiều $m + 1$ | @sec:lcor-unitary-trick |
| $\sigma(A)$ | quaternion đơn vị có phần thực dương nằm trên phép quay $A$ | @sec:lcor-computing |
| $w(\gamma)$ | số vòng quấn của một đường đóng trong $SL(2, \mathbb{R})$ | @sec:lcor-computing |
