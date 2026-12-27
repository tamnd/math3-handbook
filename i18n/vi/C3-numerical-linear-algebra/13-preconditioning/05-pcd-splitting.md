---
title: Phép tách, đa thức và nghịch đảo xấp xỉ
source: content/C3-numerical-linear-algebra/13-preconditioning/05-pcd-splitting.md
source_hash: "cfe86819"
translator: agent
reviewed_by: ""
---

Một phân tích không đầy đủ mang tính tuần tự: hàng $i$ phải chờ các hàng trước nó. Mục này gom các bộ tiền điều kiện được xây dựng từ một phép tách của Chương 9, từ một đa thức theo $A$, hoặc từ một bài toán bình phương tối thiểu cho mỗi cột, và hỏi mỗi loại tốn bao nhiêu.

## Jacobi và SSOR

Mọi phép tách hội tụ $A = M - N$ của Chương 9 đều cho ma trận $M$ của nó làm một bộ tiền điều kiện. Một bước của phép tách từ $x = 0$ cho $x_1 = M^{-1} b$, và một phương pháp Krylov làm tốt hơn phép lặp cố định với cùng ma trận $M$. Jacobi cho $M = D$, đã được xét trong @sec:pcd-equivalence. Gauss-Seidel cho $M = D - L$, ma trận này không đối xứng. SSOR (@def:cit-ssor, nhắc lại) cho một ma trận $M$ đối xứng.

::: proposition prop:pcd-ssor-symmetric (Bộ tiền điều kiện SSOR)
Cho $A = D - L - L^{\mathsf T}$ đối xứng xác định dương, với $D$ đường chéo và $L$ tam giác dưới ngặt, và $0 < \omega < 2$. Đặt
$$ \check{L} = \frac{1}{\sqrt{\omega (2 - \omega)}} (D - \omega L) D^{-1/2} . $$ {#eq:pcd-ssor-factor}
Khi đó ma trận SSOR $M$ của @prop:cit-ssor-split bằng $\check{L} \check{L}^{\mathsf T}$, và $\check{L}$ là tam giác dưới với đường chéo dương và có cấu trúc thưa của tam giác dưới của $A$. Một lần giải với $M$ là hai lần giải tam giác mà không cần phân tích nào.
:::

::: proof
Nhân ra: $\check{L} \check{L}^{\mathsf T} = (\omega (2 - \omega))^{-1} (D - \omega L) D^{-1/2} D^{-1/2} (D - \omega L^{\mathsf T})$, đó chính là $M$ của @prop:cit-ssor-split. Đường chéo của $\check{L}$ là $D^{1/2} / \sqrt{\omega(2 - \omega)} > 0$, và phần dưới ngặt của nó là một bội của $L D^{-1/2}$, ma trận có cấu trúc thưa của $L$.
:::

::: lean prop:pcd-ssor-symmetric
:::

Vậy **bộ tiền điều kiện SSOR** trông giống IC(0) với một nhân tử không cần tính. Theo @prop:cit-ssor-split, nhắc lại, $M$ xác định dương và các trị riêng của $M^{-1} A$ nằm trong $(0, 1]$. Với $\omega$ gần giá trị tối ưu của SOR, $\kappa(M^{-1} A)$ có bậc $h^{-1}$ trên bài toán mẫu, so với $h^{-2}$ khi $\omega = 1$ [@axelsson1994]. Ta phát biểu điều này mà không chứng minh. Trong @fig:pcd-kappa-h, SSOR tại $\omega_{\mathrm{opt}}$ có $\kappa = 16.20$ khi $m = 63$ và các tỉ số gần 2. Trong @fig:pcd-opening nó cần 34 bước, ít nhất trong năm lựa chọn.

## Các bộ tiền điều kiện đa thức

Một **bộ tiền điều kiện đa thức** là $M^{-1} = p(A)$ với một đa thức $p$ bậc thấp. Nó chỉ cần các phép nhân với $A$, vốn chạy song song tốt, và nó không cần tích trong nào bên trong $M^{-1}$.

::: proposition prop:pcd-neumann (Bộ tiền điều kiện chuỗi Neumann)
Cho $A = I - B$ với $\rho(B) < 1$, và $p_k(A) = I + B + \dots + B^{k - 1}$, một đa thức bậc $k - 1$ theo $A$. Khi đó $p_k(A) A = I - B^{k}$. Các trị riêng của nó là $1 - \mu^{k}$ với các trị riêng $\mu$ của $B$, và chúng nằm trong hình tròn bán kính $\rho(B)^{k}$ tâm 1.
:::

::: proof
Tổng triệt tiêu dần: $(I + B + \dots + B^{k - 1})(I - B) = I - B^{k}$. Vì $B = I - A$, $p_k(A)$ là một đa thức theo $A$. Các trị riêng của $I - B^{k}$ là $1 - \mu^{k}$, và $\lvert \mu^{k} \rvert \le \rho(B)^{k}$.
:::

::: lean prop:pcd-neumann
:::

Sau phép chia tỉ lệ Jacobi, $D^{-1/2} A D^{-1/2} = I - B$, và $\rho(B) < 1$ đúng với một ma trận $A$ chéo trội ngặt có đường chéo dương (@exr:pcd-neumann). Đa thức Neumann chỉ tốt gần $\lambda = 1$. Nếu phổ của $A$ nằm trong một khoảng đã biết $[\lambda_{\mathrm{lo}}, \lambda_{\mathrm{hi}}]$, lựa chọn tốt nhất làm cho $1 - \lambda p(\lambda)$ là đa thức Chebyshev co giãn của @eq:cit-chebyshev-p, nhắc lại. Khi đó $\lambda p(\lambda)$ cách 1 không quá $1 / T_k(\sigma)$ trên khoảng đó.

Có một giới hạn. CG vốn đã áp dụng đa thức tốt nhất cho phổ thật. Một bộ tiền điều kiện đa thức bậc $k - 1$ làm cho mỗi bước ngoài tốn $k$ phép nhân, và tổng số phép nhân không giảm xuống dưới số phép nhân của CG. Thứ nó tiết kiệm là các tích trong, mà trên một máy song song mỗi tích trong cần một phép tính tổng toàn cục.

## Các nghịch đảo xấp xỉ thưa

Vì sao phải xấp xỉ $A$ rồi nghịch đảo, khi ta có thể xấp xỉ trực tiếp $A^{-1}$? Khi đó bộ tiền điều kiện là một ma trận thưa, và áp dụng nó là một phép nhân.

::: definition def:pcd-spai (Nghịch đảo xấp xỉ thưa)
Cho $J$ là một tập các vị trí. **Nghịch đảo xấp xỉ thưa** của $A$ trên $J$, SPAI, là ma trận $M$ cực tiểu hóa $\lVert A M - I \rVert_F$ trên mọi $M$ với $m_{ij} = 0$ khi $(i, j) \notin J$.
:::

::: lean def:pcd-spai
:::

Chuẩn Frobenius làm cho bài toán tách rời thành các cột, và đây là điều làm cho SPAI song song được [@grote1997].

::: proposition prop:pcd-spai-columns (Một bài toán bình phương tối thiểu cho mỗi cột) {lean="none: việc quy về n bài toán bình phương tối thiểu nhỏ cần phép hạn chế A lên các hàng I_j và các cột J_j, một việc theo dõi dài các tập chỉ số chưa được làm ở đây"}
Cho $J_j = \{ i : (i, j) \in J \}$ là các hàng được phép của cột $j$ của $M$, và $I_j$ là các hàng mà trong đó có một cột $a_t$ nào đó của $A$ với $t \in J_j$ khác không. Khi đó cột $m_j$ của nghiệm cực tiểu có $m_j(J_j) = \hat{m}_j$, trong đó $\hat{m}_j$ cực tiểu hóa $\lVert A(I_j, J_j) \hat{m} - e_j(I_j) \rVert_2$. $n$ bài toán này độc lập với nhau, và mỗi bài toán có cỡ $\lvert I_j \rvert \times \lvert J_j \rvert$.
:::

::: proof
$\lVert A M - I \rVert_F^{2} = \sum_j \lVert A m_j - e_j \rVert_2^{2}$, và số hạng thứ $j$ chỉ phụ thuộc vào $m_j$. Vậy ta cực tiểu hóa từng số hạng riêng rẽ. Vì $m_j$ bằng không ngoài $J_j$, $A m_j = \sum_{t \in J_j} m_{tj} a_t$, và vectơ này bằng không ngoài các hàng $I_j$. Các hàng ngoài $I_j$ đóng góp hằng số $\lVert e_j \rVert^{2}$ thu hẹp trên các hàng đó, bằng 0 hoặc 1. Các hàng trong $I_j$ đóng góp $\lVert A(I_j, J_j) m_j(J_j) - e_j(I_j) \rVert_2^{2}$.
:::

::: algorithm alg:pcd-spai (Nghịch đảo xấp xỉ thưa trên một cấu trúc thưa cố định)
1. với $j = 1, \dots, n$, độc lập với nhau
2. | $J_j \leftarrow$ các hàng được phép của cột $j$, $\ I_j \leftarrow$ các hàng mà $A(:, J_j)$ khác không
3. | giải $\min \lVert A(I_j, J_j) \hat{m} - e_j(I_j) \rVert_2$ bằng QR
4. | $m_j(J_j) \leftarrow \hat{m}$, và bằng không ở các chỗ khác
:::

Grote và Huckle mở rộng $J_j$ từng bước, thêm vào các hàng làm giảm nhiều nhất phần dư của cột $j$. Ta giữ $J$ cố định là cấu trúc thưa của $A$, như ở nửa trái của @fig:pcd-spai. Với lưới $8 \times 8$, một cột trong $j$ có $\lvert J_j \rvert = 5$ và $\lvert I_j \rvert = 13$. Cột 27 của $M$ có $17/61$ trên đường chéo và $3/61$ tại bốn điểm lân cận của nó. Khi đó $\lVert A M - I \rVert_F = 2.013$, so với 3.742 của ma trận Jacobi $M = I/4$. Các phần dư theo cột từ 0.155 đến 0.286, so với từ 0.354 đến 0.5 của Jacobi.

::: figure fig:pcd-spai {fig=c3-pcd-spai width=0.9}
Các cấu trúc thưa của nghịch đảo xấp xỉ thưa $M$ trên cấu trúc thưa của $A$ (trái, 288 phần tử khác không) và của $A^{-1}$ (phải) với lưới $8 \times 8$. Cả 4096 phần tử của $A^{-1}$ đều khác không, và 3756 phần tử vượt quá 1% phần tử lớn nhất của nó. Các phần tử dưới 1% có màu xám.
:::

@fig:pcd-spai cho thấy điểm yếu. Nghịch đảo của một toán tử eliptic là một hàm Green rời rạc, dày đặc và suy giảm chậm, nên một ma trận thưa $M$ chỉ bắt được phần lớn của nó. SPAI hoạt động tốt nhất khi $A^{-1}$ suy giảm nhanh, như với các ma trận chéo trội mạnh.

::: check chk:pcd-splitting
1. Ma trận nào của @prop:pcd-ssor-symmetric đóng vai trò của nhân tử IC(0)?
2. Với $\rho(B) = 0.5$ và $k = 3$, các trị riêng của $p_k(A) A$ nằm trong hình tròn nào?
3. Vì sao các cột của một nghịch đảo xấp xỉ thưa có thể được tính song song?
:::
