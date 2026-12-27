---
title: "Bài tập"
source: content/C1-numerical-analysis/07-direct-methods/exercises.md
source_hash: "5cd1c136"
translator: agent
reviewed_by: ""
---

::: exercise exr:dls-lu-3x3 {level=1}
Cho $A = \begin{pmatrix} 2 & 1 & 1 \\ 4 & 3 & 3 \\ 8 & 7 & 9 \end{pmatrix}$.

1. Tính $PA = LU$ với chọn trụ một phần. Viết $P$, $L$ và $U$.
2. Kiểm tra rằng mọi phần tử của $L$ có độ lớn không quá 1.
3. Dùng các nhân tử để giải $Ax = (4, 10, 24)^{\mathsf T}$.
:::

::: exercise exr:dls-forward-cost {level=1}
1. Đếm số flop của phép thế xuôi cho một ma trận tam giác dưới $L$ cấp $n$. Chứng minh rằng số đó bằng $n^{2}$.
2. Số đếm thay đổi thế nào khi $L$ có các số một trên đường chéo, như nhân tử của phép khử?
:::

::: exercise exr:dls-thomas-4 {level=1}
Giải hệ với ma trận ba đường chéo cấp 4 có các hàng $(-1, 2, -1)$ và vế phải $d = (1, 0, 0, 1)^{\mathsf T}$ bằng thuật toán Thomas. Viết tất cả các $m_i$, $u_i$ và $y_i$, và kiểm tra nghiệm của bạn.
:::

::: exercise exr:dls-growth-given {level=1}
1. Tính hệ số tăng trưởng của phép khử không chọn trụ và với chọn trụ một phần cho $\begin{pmatrix} 0.1 & 1 \\ 1 & 1 \end{pmatrix}$.
2. Tính hệ số tăng trưởng của chọn trụ một phần cho $\begin{pmatrix} 1 & 2 \\ 1 & -2 \end{pmatrix}$.
:::

::: exercise exr:dls-no-pivot-fails {level=2}
1. Chứng minh rằng ma trận khả nghịch $\begin{pmatrix} 0 & 1 \\ 1 & 1 \end{pmatrix}$ không có phân tích $A = LU$ với $L$ là ma trận tam giác dưới đơn vị và $U$ là ma trận tam giác trên.
2. Với $A_\epsilon = \begin{pmatrix} \epsilon & 1 \\ 1 & 1 \end{pmatrix}$ và $b = (1, 2)^{\mathsf T}$, hãy theo dõi phép khử không chọn trụ trong dấu phẩy động và chứng minh rằng $x_1$ được tính bằng 0 mỗi khi $\epsilon \le u/4$ là một lũy thừa của 2. Chương trình tính ra gì với $\epsilon = u/2$?
3. Tính $\kappa_\infty(A_\epsilon)$, và giải thích vì sao sự thất bại thuộc về thuật toán, chứ không phải bài toán.
:::

::: exercise exr:dls-wilkinson-growth {level=2}
1. Viết $W_4$ và thực hiện phép khử với chọn trụ một phần bằng tay. Kiểm tra rằng không hàng nào bị đổi chỗ và cột cuối của $U$ là $(1, 2, 4, 8)^{\mathsf T}$.
2. Chứng minh rằng với $W_n$, nhân tử $L$ có $-1$ ở mọi vị trí dưới đường chéo.
:::

::: exercise exr:dls-dominance-columns {level=2}
Cho $A$ chéo trội ngặt theo cột.

1. Chứng minh rằng chọn trụ một phần không đổi chỗ ở bước đầu tiên.
2. Chứng minh rằng khối còn lại lại chéo trội ngặt theo cột. Dùng @thm:dls-diagonal-dominance cho $A^{\mathsf T}$, và sự kiện khối còn lại của $A^{\mathsf T}$ là chuyển vị của khối còn lại của $A$.
3. Kết luận rằng chọn trụ một phần hoàn toàn không đổi chỗ hàng nào.
:::

::: exercise exr:dls-band-pivot {level=2}
1. Chứng minh phần 2 của @prop:dls-band-lu bằng quy nạp: khi chọn trụ một phần, hàng $i$ của mỗi khối còn lại chỉ có các phần tử khác không ở các cột đến $i + p + q$.
2. Phân tích $A = \begin{pmatrix} 1 & 1 & 0 \\ 2 & 1 & 1 \\ 0 & 1 & 1 \end{pmatrix}$ với chọn trụ một phần, và kiểm tra rằng $U$ có độ rộng băng trên $2 = p + q$.
:::

::: exercise exr:dls-triangular-2 {level=2}
Với $L = \begin{pmatrix} l_{11} & 0 \\ l_{21} & l_{22} \end{pmatrix}$, viết $\hat{y}_1$ và $\hat{y}_2$ được tính bằng phép thế xuôi cùng với các sai số làm tròn $\delta_i$ của mô hình chuẩn. Tìm tường minh $\Delta L$ với $(L + \Delta L) \hat{y} = b$, và kiểm tra rằng $\lvert \Delta L \rvert \le \gamma_2 \lvert L \rvert$.
:::

::: exercise exr:dls-inverse-cost {level=2}
Để tính $A^{-1}$, phân tích $PA = LU$ và giải $LUx_j = Pe_j$ với $j = 1, \dots, n$.

1. Chứng minh rằng phép thế xuôi với $Pe_j$ chỉ cần các hàng bên dưới vị trí của số một, và tất cả $n$ phép thế xuôi cộng lại tốn khoảng $\frac{1}{3} n^{3}$ flop.
2. Chứng minh rằng tổng chi phí là khoảng $2n^{3}$ flop, gấp ba lần chi phí của phép phân tích.
3. So sánh chi phí giải $Ax = b$ với $k$ vế phải bằng các nhân tử và bằng $A^{-1}$.
:::

::: exercise exr:dls-cholesky-solve {level=3}
Cho $\hat{L}$ là nhân tử Cholesky được tính của một ma trận xác định dương $A$, và cho $\hat{x}$ được tính bằng phép thế xuôi với $\hat{L}$ và phép thế ngược với $\hat{L}^{\mathsf T}$.

1. Chứng minh rằng $\gamma_a + \gamma_b + \gamma_a \gamma_b \le \gamma_{a + b}$ và $\gamma_a + \gamma_b \le \gamma_{a + b}$.
2. Chứng minh rằng $(A + \Delta A) \hat{x} = b$ với $\lvert \Delta A \rvert \le \gamma_{3n + 1} \lvert \hat{L} \rvert \lvert \hat{L} \rvert^{\mathsf T}$.
3. Suy ra một cận cho $\lvert \Delta a_{ij} \rvert$ theo $\sqrt{a_{ii} a_{jj}}$, như trong @thm:dls-cholesky-stable.
:::

::: exercise exr:dls-cholesky-positive {level=3}
Cho $A$ là ma trận đối xứng xác định dương.

1. Chứng minh rằng $a_{11} > 0$ và khối còn lại $a'_{ij} = a_{ij} - a_{i1} a_{1j} / a_{11}$ lại là ma trận đối xứng xác định dương.
2. Chứng minh rằng $a'_{ii} \le a_{ii}$, và $\lvert a_{ij} \rvert \le \sqrt{a_{ii} a_{jj}}$ với mọi ma trận xác định dương.
3. Kết luận rằng phép khử không chọn trụ chạy đến cùng trong số học chính xác với các phần tử trụ dương, và $\rho_n \le 1$.
:::

::: exercise exr:dls-arrow-fill {level=3}
Cho $A$ là ma trận mũi tên cấp $n$ với các phần tử khác không trên đường chéo và ở hàng và cột đầu tiên, và giả sử không có sự triệt tiêu nào xảy ra.

1. Chứng minh rằng phép khử không chọn trụ lấp đầy mọi số không của $A$, nên phần lấp đầy có $(n - 1)(n - 2)$ phần tử.
2. Chứng minh rằng sau khi đảo ngược thứ tự của các ẩn và các phương trình thì không có phần tử lấp đầy nào.
3. So sánh chi phí của hai phép phân tích.
4. Dùng @prop:dls-graph-elimination để giải thích cả hai kết quả trên đồ thị của $A$, đồ thị này là một hình sao.
:::

::: exercise exr:dls-lauchli {level=3}
Cho $A$ là ma trận Läuchli của @sec:dls-least-squares với $\epsilon > 0$.

1. Tìm các trị riêng của $A^{\mathsf T} A$, và chứng minh rằng $\kappa_2(A) = \sqrt{2 + \epsilon^{2}}/\epsilon$.
2. Chứng minh rằng $Ax = b$ với $b = (2, \epsilon, \epsilon)^{\mathsf T}$ có nghiệm chính xác $x = (1, 1)^{\mathsf T}$ với phần dư bằng không.
3. Chứng minh rằng $A^{\mathsf T} A$ được tính là suy biến với $\epsilon \le 2^{-27}$, và với $\epsilon = 10^{-6}$ thì có thể chờ đợi hệ phương trình chuẩn chỉ cho khoảng 4 chữ số đúng.
:::

::: exercise exr:dls-complete-growth {level=4 source=wilkinson1961}
Đọc cách Wilkinson suy ra cận tăng trưởng cho chọn trụ toàn phần. Ông viết các phần tử trụ $p_k$ theo các định thức của các khối còn lại và áp dụng bất đẳng thức Hadamard cho từng khối. Hãy làm lại lập luận đó, suy ra cận của @sec:dls-pivoting, và tính nó với $n = 10$, $100$ và $1{,}000$. Giải thích vì sao cận này tăng chậm hơn $2^{cn}$ với mọi $c > 0$.
:::

::: exercise exr:dls-mixed-refinement {level=4 source=higham2002}
Đọc phần phân tích tinh chỉnh lặp với độ chính xác hỗn hợp trong Chương 12 của sách Higham. Viết một chương trình Go phân tích $A$ trong độ chính xác đơn (`float32`), tính các phần dư trong độ chính xác kép và giải tìm các lượng hiệu chỉnh với các nhân tử có độ chính xác đơn. Thử nó trên các ma trận cấp 100 với $\kappa_2(A) = 10^{2}, 10^{4}, 10^{6}$ và $10^{8}$, và so sánh giới hạn và tốc độ hội tụ quan sát được với @thm:dls-refinement.
:::

::: exercise exr:dls-compute-growth {level=2 compute=true}
Dùng hàm `Growth` của gói `linsys` để đo hệ số tăng trưởng của chọn trụ một phần cho các ma trận ngẫu nhiên với các phần tử chuẩn tắc độc lập.

1. Lấy 20 ma trận cho mỗi cấp $n = 10, 50, 100, 200$ và $500$, và in ra giá trị trung bình và hệ số tăng trưởng lớn nhất với mỗi $n$.
2. Khớp $\rho_n \approx c n^{\alpha}$ với các giá trị trung bình bằng bình phương tối thiểu trên các lôgarit, và so sánh $\alpha$ với @fig:dls-growth.
3. So sánh hệ số tăng trưởng lớn nhất quan sát được với $n = 500$ với cận $2^{499}$.
:::

## Cùng trao đổi

- Một người bạn nói: "Chương trình của tôi kiểm tra $\lVert b - A\hat{x} \rVert$ sau mỗi lần giải, và nó luôn rất nhỏ, nên các nghiệm đều đúng." Bạn sẽ trả lời thế nào, và bạn sẽ thêm gì vào chương trình?
- Chọn trụ một phần có cận tăng trưởng $2^{n - 1}$, vô dụng với $n = 100$, thế nhưng mọi thư viện đều dùng nó. Đây là kỹ thuật tốt hay may mắn? Điều gì sẽ thuyết phục bạn theo hướng này hay hướng kia?
- Khi nào bạn sẽ chọn hệ phương trình chuẩn thay vì QR Householder cho một bài toán bình phương tối thiểu, và bạn sẽ kiểm tra gì trước tiên?
- Dự án nhỏ: viết một chương trình Cholesky thưa cho toán tử Laplace năm điểm trên một lưới $m \times m$. Nó chỉ nên lưu tam giác dưới, tìm mẫu của $L$ bằng phép khử trên đồ thị, rồi tính $L$ bằng số. So sánh phần lấp đầy và thời gian với thứ tự tự nhiên, thứ tự bậc nhỏ nhất và một thứ tự đánh số một hàng ở giữa lưới sau cùng, với $m = 20, 40$ và $80$.
