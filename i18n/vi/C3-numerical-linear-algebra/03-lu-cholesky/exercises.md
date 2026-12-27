---
title: Bài tập
source: content/C3-numerical-linear-algebra/03-lu-cholesky/exercises.md
source_hash: "29225b69"
translator: agent
reviewed_by: ""
---

::: exercise exr:luc-two-by-two {level=1}
Cho $A = \begin{pmatrix} 4 & 3 \\ 6 & 3 \end{pmatrix}$.

1. Tìm các nhân tử LU của $A$ không chọn trụ.
2. Tìm $P$, $L$ và $U$ với $P A = L U$ bằng chọn trụ một phần.
3. Giải $A x = b$ với $b = (7, 9)$ bằng các nhân tử của phần 2.
:::

::: exercise exr:luc-blocked-cost {level=1}
Cho $n = k b$, và đếm số flop của LU khối nhìn sang phải ở @sec:luc-lu tới bậc chính. Xét bước bắt đầu với một khối đang xử lý cấp $m$. Dải cột có $m$ hàng và $b$ cột, phép giải cho $U_{12}$ có $m - b$ vế phải, và phép cập nhật là một tích với chiều trong $b$.

1. Chứng minh rằng tổng cộng các dải cột tốn khoảng $\frac{1}{2} n^{2} b$ flop, và các phép giải tốn khoảng chừng ấy.
2. Chứng minh rằng các phép cập nhật tốn $\frac{2}{3} n^{3} - n^{2} b$ flop, sai khác các số hạng bậc $n b^{2}$.
3. Chỉ các dải cột chạy ở cấp 2. Chứng minh rằng tỉ lệ flop nằm ngoài cấp 3 khoảng $3b/(4n)$, và tính nó với $n = 1000$ và $b = 64$.
:::

::: exercise exr:luc-schur-three {level=1}
Cho $A = \begin{pmatrix} 4 & 2 & 2 \\ 2 & 5 & 1 \\ 2 & 1 & 6 \end{pmatrix}$.

1. Tính phần bù Schur của $a_{11}$ trong $A$.
2. Tính phần bù Schur của khối đầu $A_{11}$ cấp 2.
3. Kiểm tra rằng phần bù Schur của phần tử $(1, 1)$ trong phần 1 bằng số của phần 2, và tính $\det A$ theo hai cách bằng @prop:luc-schur-det.
:::

::: exercise exr:luc-blas-levels {level=1}
Đếm số flop và số các số được di chuyển, đọc một lần và ghi một lần, cho mỗi phép toán. Nêu cấp BLAS của nó.

1. Tích trong $x^{\mathsf T} y$ của hai vectơ độ dài $n$.
2. Phép cập nhật $A_{22} \leftarrow A_{22} - L_{21} U_{12}$ của LU khối, với $A_{22}$ cỡ $n \times n$, $L_{21}$ cỡ $n \times b$ và $U_{12}$ cỡ $b \times n$.
3. Chứng minh rằng tỉ số của phần 2 là $n b/(n + b)$, và tính nó với $n = 1000$ và $b = 64$.
:::

::: exercise exr:luc-small-pivot {level=2}
Cho $A_\varepsilon = \begin{pmatrix} \varepsilon & 1 \\ 1 & 0 \end{pmatrix}$ với $0 < \varepsilon < 1$.

1. Tìm phân tích LDLᵀ của $A_\varepsilon$ với các trụ cấp 1 và không đổi chỗ. Sự tăng trưởng của nó ra sao khi $\varepsilon \to 0$?
2. Trường hợp nào của @def:luc-bunch-kaufman áp dụng cho $A_\varepsilon$ khi $\varepsilon < \alpha$?
3. Chạy một bước chọn trụ Bunch-Kaufman trên $\begin{pmatrix} 0 & 1 & 2 \\ 1 & 0 & 3 \\ 2 & 3 & 0 \end{pmatrix}$. Tìm trụ, phần bù Schur, và kiểm tra $\det A$ bằng nó.
:::

::: exercise exr:luc-schur-spd-converse {level=2}
Cho $A = \begin{pmatrix} A_{11} & A_{12} \\ A_{21} & A_{22} \end{pmatrix}$ đối xứng với $A_{11}$ xác định dương, và cho $S$ là phần bù Schur của $A_{11}$.

1. Viết $A = M \operatorname{diag}(A_{11}, S) M^{\mathsf T}$ với một ma trận $M$ tam giác dưới đơn vị theo khối.
2. Chứng minh rằng $A$ xác định dương khi và chỉ khi $S$ xác định dương.
3. Chứng minh điều tương tự với “nửa xác định dương” thay cho “xác định dương” cho $S$ và $A$.
:::

::: exercise exr:luc-wilkinson-four {level=2}
Cho $W_4$ là ma trận Wilkinson cấp 4 từ @thm:luc-wilkinson-matrix.

1. Chạy phép khử với chọn trụ một phần bằng tay và chứng minh rằng hệ số tăng trưởng là 8.
2. Chạy chọn trụ kiểu quân xe. Trong mỗi lần quét, lấy phần tử đầu tiên có giá trị tuyệt đối lớn nhất, và chỉ chuyển tới một phần tử lớn hơn ngặt. Những phần tử nào là hai trụ đầu tiên, và hệ số tăng trưởng là bao nhiêu?
3. Chạy chọn trụ toàn phần với cùng quy tắc cho các trường hợp bằng nhau, và so sánh ba hệ số tăng trưởng.
:::

::: exercise exr:luc-alpha {level=2}
1. Chứng minh rằng $\alpha = (1 + \sqrt{17})/8$ là nghiệm dương của $4\alpha^{2} - \alpha - 1 = 0$.
2. Chứng minh rằng với $0 < \alpha < 1$, phương trình này tương đương với $(1 + 1/\alpha)^{2} = 1 + 2/(1 - \alpha)$.
3. Giải thích vì sao cách chọn $\alpha$ này làm cho cận của @thm:luc-bunch-kaufman-growth là nhỏ nhất mà chứng minh có thể cho.
:::

::: exercise exr:luc-schur-inverse {level=2}
Cho $A$ và $A_{11}$ khả nghịch, và cho $S$ là phần bù Schur của $A_{11}$ trong $A$.

1. Chứng minh rằng $S$ khả nghịch.
2. Chứng minh rằng khối $(2, 2)$ của $A^{-1}$ là $S^{-1}$.
3. Viết ba khối còn lại của $A^{-1}$ theo $A_{11}^{-1}$, $A_{12}$, $A_{21}$ và $S^{-1}$.
:::

::: exercise exr:luc-lean-lu {level=2 lean=true}
Kiểm tra các nhân tử của @exr:luc-two-by-two trong Lean trên $\mathbb{Q}$. Phát biểu thứ nhất là phép phân tích không chọn trụ, và phát biểu thứ hai là phép phân tích với phép đổi hàng của chọn trụ một phần.

```lean
import Mathlib

theorem lu_four_three :
    !![(4 : ℚ), 3; 6, 3] = !![(1 : ℚ), 0; 3 / 2, 1] * !![(4 : ℚ), 3; 0, -3 / 2] := by
  sorry

theorem lu_four_three_pivot :
    !![(0 : ℚ), 1; 1, 0] * !![(4 : ℚ), 3; 6, 3] = !![(1 : ℚ), 0; 2 / 3, 1] * !![(6 : ℚ), 3; 0, 1] := by
  sorry
```
:::

::: lean exr:luc-lean-lu
:::

::: exercise exr:luc-refinement-steps {level=2}
Dùng @thm:luc-mixed-refinement với $c = \eta/(1 - \eta)$ và $\beta = \varphi/(1 - \eta) + \psi$.

1. Chứng minh rằng $\lVert e_k \rVert \le c^{k} \lVert e_0 \rVert + \beta (1 - c^{k})/(1 - c)$.
2. Cho $\eta = 0.05$, $\lVert e_0 \rVert = 10^{-3}$, $\varphi = 10^{-15}$ và $\psi = 10^{-16}$, tất cả đều tương đối so với $\lVert x \rVert$. Tìm giới hạn của cận, và $k$ nhỏ nhất để cận nhỏ hơn $10^{-14}$.
3. Trong @fig:luc-refinement, mỗi bước với $\kappa = 10^{6}$ thu được một thừa số khoảng $2 \cdot 10^{-4}$, mặc dù $u_f \kappa_2(A) \approx 0.06$. Nêu một lý do vì sao cận là bi quan.
:::

::: exercise exr:luc-hager-sign {level=3}
Cho $B = D C D$, trong đó $D = \operatorname{diag}(d_1, \dots, d_n)$ với $d_i = \pm 1$ và $C$ có các phần tử dương. Viết $d = (d_1, \dots, d_n)$. Chạy @alg:luc-hager trong số học chính xác.

1. Chứng minh rằng tại một đỉnh $x = e_j$, phương pháp tính được $\lvert z_l \rvert = \lVert B e_l \rVert_1$ với mọi $l$. Suy ra rằng nó dừng tại $e_j$ khi và chỉ khi cột $j$ có chuẩn 1 lớn nhất, và nếu không thì nó chuyển tới một cột như vậy và dừng ở đó.
2. Giả sử vectơ đầu tiên $y = B x$, với $x = (1/n, \dots, 1/n)$, có các dấu $\pm d$. Chứng minh rằng phương pháp trả về $\lVert B \rVert_1$ sau nhiều nhất hai bước. Chứng minh rằng điều này đúng khi $D = I$.
3. Cho $B = \begin{pmatrix} 3 & -1 \\ -1 & 3 \end{pmatrix}$. Chứng minh rằng phương pháp dừng ở bước đầu tiên với $\gamma = 2$, trong khi $\lVert B \rVert_1 = 4$. Tính $\lVert B v \rVert_1 / \lVert v \rVert_1$ cho vectơ bổ sung $v = (1, -2)$ của Higham.
:::

::: exercise exr:luc-blocked-order {level=3}
Xét LU khối nhìn sang phải của @sec:luc-lu với chọn trụ một phần bên trong mỗi dải cột, và dạng tích ngoài không chia khối với chọn trụ một phần. Giả sử số học dấu phẩy động không có phép nhân cộng hợp nhất.

1. Chứng minh rằng khi dải cột gồm các cột $k$ tới $e - 1$ được phân tích, các cột của nó chứa cùng các số như trong dạng không chia khối sau bước $k - 1$. Suy ra rằng cả hai dạng chọn cùng các trụ.
2. Chứng minh rằng mỗi phần tử $(i, j)$ nhận cùng các phép trừ $- l_{it} u_{tj}$ trong cả hai dạng, theo thứ tự $t = 1, 2, \dots$, và mỗi phép trừ tác động lên cùng các số.
3. Kết luận rằng cả hai dạng cho cùng các nhân tử tới từng bit. Điều gì có thể thay đổi nếu trình biên dịch hợp nhất một tích và một phép trừ trong một dạng nhưng không trong dạng kia?
:::

::: exercise exr:luc-rook-search {level=3}
1. Cho $B$ là ma trận hai đường chéo trên cấp 4 với $b_{ii} = 2i - 1$ và $b_{i, i + 1} = 2i$. Chạy phép tìm kiếm kiểu quân xe của @def:luc-rook ở bước đầu tiên, tính lần quét đầu tiên của cột 1 là một lần quét. Chứng minh rằng nó cần 8 lần quét.
2. Chứng minh rằng phép tìm kiếm ở một bước với khối đang xử lý cấp $m$ cần nhiều nhất $2m$ lần quét.
3. Suy ra rằng chọn trụ kiểu quân xe cần nhiều nhất khoảng $\frac{2}{3} n^{3}$ phép so sánh cho một ma trận cấp $n$. Nêu trường hợp cấp $n$ của ma trận ở phần 1 đạt $2n$ lần quét ở bước đầu tiên.
:::

::: exercise exr:luc-complete-conjecture {level=4 source=higham2002}
Với chọn trụ toàn phần trên các ma trận thực, người ta đã phỏng đoán rằng $\rho_n \le n$, và phỏng đoán này đứng vững hơn hai mươi năm.

1. Một ma trận Hadamard $H$ cấp $n$ có các phần tử $\pm 1$ và $H^{\mathsf T} H = n I$. Chứng minh rằng trụ cuối cùng của phép khử trên $H$ là $\pm n$ với mọi cách chọn các phép đổi hàng và đổi cột mà với chúng phép khử chạy tới cùng, chẳng hạn chọn trụ toàn phần, sao cho $\rho_n \ge n$ với $H$. Kiểm tra các trường hợp $n = 2$ và $n = 4$.
2. Đọc Mục 9.4 của [@higham2002] và bài báo [@gould1991] được trích dẫn ở đó. Giải thích một ma trận cấp 13 với $\rho_{13} > 13$ đã được tìm ra như thế nào, và vì sao một kết quả tìm được trong số học dấu phẩy động cần một phép kiểm tra thêm.
3. So sánh độ lớn của các phản ví dụ đã biết với cận $f(n)$ của Wilkinson ở @eq:luc-complete-bound với $n = 13$.
:::

::: exercise exr:luc-benoit {level=4 source=benoit1924}
Ghi chú năm 1924 [@benoit1924] giải một hệ phương trình tuyến tính có ít phương trình hơn ẩn, như trong phép bình sai một cuộc đo đạc trắc địa.

1. Cho $A$ cỡ $m \times n$ với $m < n$ và hạng $m$. Chứng minh rằng nghiệm của $A x = b$ có chuẩn 2 nhỏ nhất là $x = A^{\mathsf T} y$, trong đó $A A^{\mathsf T} y = b$.
2. Chứng minh rằng $A A^{\mathsf T}$ đối xứng xác định dương, và viết các bước của phương pháp Cholesky giải $A A^{\mathsf T} y = b$.
3. Đếm số phép nhân tới bậc chính: việc lập $A A^{\mathsf T}$ có dùng tính đối xứng của nó, phương pháp Cholesky trên nó, và phép khử bỏ qua tính đối xứng. Chi phí nào trội khi $m$ nhỏ hơn $n$ nhiều, và chi phí nào trội khi $m = n$?
:::

::: exercise exr:luc-growth-compute {level=3 compute=true}
Viết một chương trình chạy LU với chọn trụ một phần, kiểu quân xe và toàn phần trên các ma trận ngẫu nhiên có các phần tử chuẩn tắc tiêu chuẩn.

1. Với $n = 10, 20, 50, 100, 200, 500$ và $1000$, tính hệ số tăng trưởng trung bình của mỗi chiến lược trên ít nhất 10 ma trận, ít hơn với các $n$ lớn nhất.
2. Khớp một đường thẳng cho $\log \rho_n$ theo $\log n$ với mỗi chiến lược, và so sánh các hệ số góc với @fig:luc-growth-random và với các tốc độ $n^{2/3}$ và $n^{1/2}$ của Trefethen và Schreiber.
3. Ghi lại số lần quét trung bình trên mỗi bước của chọn trụ kiểu quân xe, và so sánh chi phí của nó với chi phí của chọn trụ một phần.
:::

## Cùng trao đổi

- Chọn trụ một phần có sự tăng trưởng trong trường hợp xấu nhất là $2^{n - 1}$, nhưng LAPACK dùng nó theo mặc định. Một phương pháp có trường hợp xấu nhất là hàm mũ và trường hợp điển hình nhỏ có chấp nhận được không? Thảo luận với @fig:luc-growth-wilkinson và @fig:luc-growth-random.
- Một bộ ước lượng số điều kiện có thể sai một thừa số lớn, như @exr:luc-hager-sign cho thấy. Một thư viện có nên báo cáo một ước lượng mà nó không thể bảo đảm không?
