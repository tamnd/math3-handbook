---
title: "Bài tập"
source: content/A15-finite-group-theory/04-transfer/exercises.md
source_hash: "76ad6fc9"
translator: agent
reviewed_by: ""
---

::: exercise exr:tnsf-cyclic {level=1}
Cho $G = \langle g \rangle$ là cyclic cấp $n$, và cho $H = \langle g^k \rangle$ với một ước $k$ của $n$. Tính $V_{G \to H}(g)$ từ định nghĩa với các phần tử đại diện $1, g, \dots, g^{k-1}$. Tìm ảnh và hạt nhân của $V_{G \to H}$.
:::

::: exercise exr:tnsf-twice-odd {level=1}
Cho $G$ là một nhóm cấp $2m$ với $m$ lẻ và $m > 1$. Chứng minh rằng $G$ không phải là nhóm đơn. Cũng chứng minh rằng các phần tử cấp lẻ tạo thành một nhóm con, và mọi phần tử cấp 2 nằm ngoài nhóm con này.
:::

::: exercise exr:tnsf-84 {level=1}
Chứng minh rằng không có nhóm đơn nào cấp 84. Sau đó chứng minh rằng mọi nhóm cấp 84 đều giải được.
:::

::: exercise exr:tnsf-normal-abelian {level=1}
Cho $A$ là một nhóm con abel chuẩn tắc có chỉ số hữu hạn trong $G$, và cho $t_1, \dots, t_n$ là các phần tử đại diện của các lớp kề của nó. Chứng minh rằng $V_{G \to A}(a) = \prod_i t_i^{-1}at_i$ với $a \in A$. Chứng minh rằng mọi giá trị của $V_{G \to A}$ nằm trong $Z(G)$. Tìm phép chuyển từ $D_n$ đến nhóm các phép quay của nó, với $n \ge 3$.
:::

::: exercise exr:tnsf-steps {level=2}
Cho $K \le H \le G$ là các nhóm, và cho $|G : K|$ hữu hạn. Phép chuyển $V_{H \to K}$ tầm thường trên $H'$, nên nó xác định một đồng cấu $\bar V : H/H' \to K/K'$. Chứng minh rằng $V_{G \to K} = \bar V \circ V_{G \to H}$.
:::

::: exercise exr:tnsf-kernel {level=2}
Cho $G$ là một nhóm hữu hạn và $p$ là một số nguyên tố. Ký hiệu $O^p(G)$ là nhóm con được sinh bởi tất cả các phần tử của $G$ có cấp nguyên tố cùng nhau với $p$.

1. Chứng minh rằng $O^p(G)$ là nhóm con chuẩn tắc nhỏ nhất của $G$ có thương là một $p$-nhóm.
2. Cho $P$ là một $p$-nhóm con Sylow. Chứng minh rằng hạt nhân của phép chuyển $G \to P/P'$ là $G'O^p(G)$.
3. Chứng minh rằng hạt nhân này là $O^p(G)$ nếu $P$ là abel. Tìm cả hai nhóm với $G = D_4$ và $p = 2$.
:::

::: exercise exr:tnsf-pqr {level=2}
Cho $p$, $q$ và $r$ là ba số nguyên tố khác nhau. Chứng minh rằng mọi nhóm cấp $pqr$ đều giải được.
:::

::: exercise exr:tnsf-torsion-free {level=2}
Một nhóm là không xoắn nếu 1 là phần tử duy nhất có cấp hữu hạn của nó. Cho $G$ là một nhóm không xoắn với một nhóm con $Z \cong \mathbb{Z}$ nằm trong tâm và có chỉ số hữu hạn. Chứng minh rằng $G \cong \mathbb{Z}$.
:::

::: exercise exr:tnsf-396 {level=2}
Chứng minh rằng không có nhóm đơn nào cấp $396 = 4 \cdot 9 \cdot 11$.
:::

::: exercise exr:tnsf-420 {level=2}
Chứng minh rằng không có nhóm đơn nào cấp $420 = 4 \cdot 3 \cdot 5 \cdot 7$. Gợi ý: chứng minh rằng có một phần tử $u$ cấp 2 giao hoán với mọi phần tử của một 7-nhóm con Sylow. $u$ hoán vị các 7-nhóm con Sylow như thế nào?
:::

::: exercise exr:tnsf-order-four {level=2}
Cho $G$ là một nhóm đơn hữu hạn không abel có 2-nhóm con Sylow $P$ cấp 4. Chứng minh rằng $|N_G(P) : C_G(P)| = 3$. Suy ra rằng 12 là ước của $|G|$ và mọi phần tử cấp 2 trong $G$ liên hợp với nhau.
:::

::: exercise exr:tnsf-cyclic-numbers {level=2}
Cho $n \ge 1$. Chứng minh rằng mọi nhóm cấp $n$ đều cyclic khi và chỉ khi $n$ và $\varphi(n)$ không có ước nguyên tố chung. Ở đây $\varphi$ là hàm Euler.
:::

::: exercise exr:tnsf-perfect-quotients {level=2}
1. Chứng minh rằng mọi thương của một nhóm hoàn hảo là hoàn hảo. Chứng minh rằng một nhóm con chuẩn tắc của một nhóm hoàn hảo không nhất thiết hoàn hảo.
2. Cho $N \trianglelefteq G$, và cho $N$ và $G/N$ là hoàn hảo. Chứng minh rằng $G$ là hoàn hảo.
3. Tìm cấp nhỏ nhất của một nhóm hoàn hảo khác 1.
:::

::: exercise exr:tnsf-264 {level=3}
Chứng minh rằng không có nhóm đơn nào cấp $264 = 8 \cdot 3 \cdot 11$. Gợi ý: tìm chuẩn hóa tử của một 11-nhóm con Sylow. Sau đó xét dấu của một phần tử cấp 2.
:::

::: exercise exr:tnsf-756 {level=3}
Chứng minh rằng không có nhóm đơn nào cấp $756 = 4 \cdot 27 \cdot 7$. Gợi ý: đếm các phần tử. Có 216 phần tử cấp 7. Nếu hai 3-nhóm con Sylow giao nhau theo một nhóm con $D \ne 1$, hãy nghiên cứu $N_G(D)$ và tìm các phần tử cấp 6.
:::

::: exercise exr:tnsf-stem-cyclic {level=3}
Cho $G$ là một nhóm hữu hạn có mọi nhóm con Sylow đều cyclic, và cho $\pi : E \to G$ là một mở rộng tâm với $\ker \pi \le E'$. Không giả thiết rằng $E$ hữu hạn. Chứng minh rằng $\pi$ là một đẳng cấu.
:::

::: exercise exr:tnsf-squarefree-count {level=4 compute=true}
Dùng @thm:tnsf-holder, tính số các nhóm của mỗi cấp dưới 1000 không có ước chính phương.

1. Có bao nhiêu cấp như thế, kể cả 1? Mỗi giá trị của $f$ xuất hiện bao nhiêu lần?
2. Giá trị lớn nhất là bao nhiêu, và nó xuất hiện với những cấp nào?
3. Các giá trị 3 và 7 lần lượt chỉ xuất hiện với cấp 609 và cấp 903. Giải thích chúng bằng các ước nguyên tố của hai cấp này.
:::

::: exercise exr:tnsf-lean-transfer {level=2 lean=true}
Cho $G$ là một nhóm abel cấp 6 và $H$ là một nhóm con cấp 2. Chứng minh trong Lean rằng phép chuyển từ $G$ đến $H$ là $g \mapsto g^3$, và rằng nó không tầm thường trên một phần tử cấp 6. Trong Mathlib, phép chuyển đến $H$ là `MonoidHom.transfer (MonoidHom.id H)`. Hãy xem `MonoidHom.transfer_eq_pow`.
:::

## Cùng trao đổi

- *Dạy lại.* Lấy các số từ 1 đến 6 làm các phần tử khả nghịch modulo 7, và để một người khác chọn một số từ mỗi cặp $\{s, -s\}$. Nhân các số được chọn với 3 và đếm các dấu trừ. Vì sao tính chẵn lẻ là như nhau với mọi cách chọn?
- Phép chuyển từ $G$ đến $H$ đi từ nhóm lớn đến nhóm nhỏ, ngược chiều với phép bao hàm. Những ánh xạ nào khác trong toán học cũng đi ngược chiều và lấy một tổng hoặc một tích trên một tập hữu hạn?
- Cái sàng loại 978 số và để lại 21 số. Trong 16 số còn lại mà không phải là cấp của nhóm đơn, với những số nào bạn sẽ thử tìm một phép thử mới, và với những số nào bạn sẽ xét chính nhóm ấy?
- Dự án: Thêm vào chương trình của @sec:tnsf-sieve lập luận về dấu của @exr:tnsf-264 và @exr:tnsf-420 như một phép thử. Nó cần thông tin nào về các ứng viên? Nó loại bao nhiêu số không quá 1000?
