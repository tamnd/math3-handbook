---
title: Thuật toán
source: content/C3-numerical-linear-algebra/11-gmres/02-gmr-algorithm.md
source_hash: "dfb0951c"
translator: agent
reviewed_by: ""
---

C1 đã định nghĩa GMRES với điểm xuất phát $x_0 = 0$ (@def:itm-gmres). Từ một điểm xuất phát tổng quát $x_0$ với phần dư $r_0 = b - A x_0$, bước $k$ của GMRES lấy vectơ $x_k \in x_0 + \mathcal{K}_k(A, r_0)$ có phần dư $\lVert r_k \rVert = \lVert b - A x_k \rVert$ nhỏ nhất. Trong chương này $A$ là một ma trận thực khả nghịch cỡ $n \times n$ và chuẩn là chuẩn 2.

## Bài toán bình phương tối thiểu nhỏ

Chạy quá trình Arnoldi (@alg:arn-arnoldi) từ $v_1 = r_0 / \beta$, $\beta = \lVert r_0 \rVert$. Một vectơ của $x_0 + \mathcal{K}_k$ có dạng $x = x_0 + V_k y$ với $y \in \mathbb{R}^k$. Hệ thức Arnoldi $A V_k = V_{k + 1} \tilde{H}_k$ (@thm:arn-arnoldi-relation) và $r_0 = \beta V_{k + 1} e_1$ cho
$$ b - A x = r_0 - A V_k y = V_{k + 1} \bigl( \beta e_1 - \tilde{H}_k y \bigr) . $$ {#eq:gmr-residual}
Các cột của $V_{k + 1}$ trực chuẩn, nên $\lVert b - A x \rVert = \lVert \beta e_1 - \tilde{H}_k y \rVert$. Bài toán cỡ $n$ trở thành một bài toán bình phương tối thiểu cỡ $(k + 1) \times k$.

GMRES giải bài toán này bằng các phép quay Givens. Cho $G_j$ là phép quay trong các tọa độ $j$ và $j + 1$ với côsin $c_j$ và sin $s_j$,
$$ \begin{pmatrix} c_j & s_j \\ -s_j & c_j \end{pmatrix} , \qquad c_j^2 + s_j^2 = 1 . $$
Ở bước $k$, các phép quay $G_1, \dots, G_{k - 1}$ của các bước trước tác động lên cột mới của $\tilde{H}_k$. Sau đó $G_k$ được chọn để đưa phần tử $h_{k + 1, k}$ của cột đó về không. Các phép quay đó cũng tác động lên $\beta e_1$. Đặt $\gamma_1 = \beta$. @fig:gmr-givens cho thấy các mẫu với $k = 4$.

::: figure fig:gmr-givens {fig=c3-gmr-givens width=0.85}
Các phép quay ở bước 4. Các phần tử được tô màu là khác không. $G_1, G_2, G_3$ đã được chọn ở các bước trước và tác động lên cột cuối mới. $G_4$ tác động lên các hàng 4 và 5 (nét đứt) và đưa $h_{5, 4}$ về không. Phần tử cuối của vế phải là $\gamma_5$, và $\lvert \gamma_5 \rvert$ là chuẩn của phần dư.
:::

::: proposition prop:gmr-givens-residual (Phần dư từ các phép quay) {lean="none: phát biểu nói về từng bước các phép quay Givens của thuật toán GMRES, và Mathlib không có phép quay Givens, cũng không có quá trình Arnoldi"}
Đặt $Q_k = G_k \cdots G_1$. Khi đó $Q_k \tilde{H}_k = \begin{pmatrix} R_k \\ 0 \end{pmatrix}$ với $R_k$ tam giác trên, và $Q_k \beta e_1 = (g_1, \dots, g_k, \gamma_{k + 1})^{\mathsf T}$, trong đó
$$ g_k = c_k \gamma_k , \qquad \gamma_{k + 1} = -s_k \gamma_k . $$
Nếu $R_k$ khả nghịch thì vectơ GMRES là $x_k = x_0 + V_k R_k^{-1} (g_1, \dots, g_k)^{\mathsf T}$ và
$$ \lVert r_k \rVert = \lvert \gamma_{k + 1} \rvert = \beta \, \lvert s_1 s_2 \cdots s_k \rvert . $$ {#eq:gmr-sines}
:::

::: proof
Các phép quay $G_1, \dots, G_{k - 1}$ làm cho $k - 1$ cột đầu thành tam giác trên, bằng quy nạp theo $k$. Chúng không chạm đến hàng $k + 1$, nên cột mới có phần tử $h_{k + 1, k}$ ở hàng đó và một phần tử $\rho$ nào đó ở hàng $k$. Với $c_k = \rho / \sqrt{\rho^2 + h_{k + 1, k}^2}$ và $s_k = h_{k + 1, k} / \sqrt{\rho^2 + h_{k + 1, k}^2}$, phép quay $G_k$ đưa phần tử ở hàng $k + 1$ về không. Vectơ $Q_{k - 1} \beta e_1$ có phần tử $\gamma_k$ ở hàng $k$ và không ở hàng $k + 1$, nên $G_k$ đổi chúng thành $c_k \gamma_k$ và $-s_k \gamma_k$.

$Q_k$ trực giao, nên $\lVert \beta e_1 - \tilde{H}_k y \rVert^2 = \lVert g - R_k y \rVert^2 + \gamma_{k + 1}^2$ với $g = (g_1, \dots, g_k)^{\mathsf T}$. Số hạng thứ nhất bằng không tại $y = R_k^{-1} g$, và $\gamma_{k + 1}$ không phụ thuộc vào $y$. Công thức tích suy ra từ $\gamma_{k + 1} = -s_k \gamma_k$ bằng quy nạp.
:::

Vậy GMRES biết $\lVert r_k \rVert$ sau mỗi bước mà không cần lập $x_k$, và nó lập $x_k$ một lần, ở cuối. Mỗi bước tốn một phép nhân với $A$, khoảng $4 n k$ phép toán cho Gram-Schmidt cải biên, và $O(k)$ cho các phép quay. Sau $k$ bước, khối lượng công việc vào khoảng $2 n k^2$ ngoài các phép nhân, và bộ nhớ là $k + 1$ vectơ độ dài $n$.

::: algorithm alg:gmr-gmres (GMRES với các phép quay)
1. $r_0 \leftarrow b - A x_0$, $\gamma_1 \leftarrow \lVert r_0 \rVert$, $v_1 \leftarrow r_0 / \gamma_1$
2. với $k = 1, 2, \dots$
3. | một bước của @alg:arn-arnoldi: cột $k$ của $\tilde{H}_k$ và $v_{k + 1}$
4. | áp dụng $G_1, \dots, G_{k - 1}$ cho cột $k$, rồi chọn $G_k$ đưa $h_{k + 1, k}$ về không
5. | $g_k \leftarrow c_k \gamma_k$, $\ \gamma_{k + 1} \leftarrow -s_k \gamma_k$
6. | nếu $\lvert \gamma_{k + 1} \rvert \le \mathrm{tol} \cdot \lVert b \rVert$ hoặc $h_{k + 1, k} = 0$, thoát khỏi vòng lặp
7. giải $R_k y = (g_1, \dots, g_k)^{\mathsf T}$ bằng phép thế ngược, $x_k \leftarrow x_0 + V_k y$
:::

Hàm Go `GMRES` của `examples/C3/gmres` theo đúng các dòng này. Quá trình Arnoldi dừng khi $h_{k + 1, k} = 0$. Với GMRES đây là một sự kiện tốt.

::: proposition prop:gmr-breakdown (Đổ vỡ cho nghiệm) {lean="none: chứng minh dùng hệ thức Arnoldi trong trường hợp h_(k+1,k) = 0, thm:arn-arnoldi-relation, cũng chưa được phát biểu"}
Nếu $h_{k + 1, k} = 0$ thì $x_k$ là nghiệm của $A x = b$.
:::

::: proof
Khi đó $A V_k = V_k H_k$. Nếu $H_k y = 0$ thì $A V_k y = 0$, nên $y = 0$, vì $A$ khả nghịch và $V_k$ có các cột trực chuẩn. Vậy $H_k$ khả nghịch. $G_1, \dots, G_{k - 1}$ tác động lên các hàng 1 đến $k$ và làm $H_k$ thành tam giác với phần tử chéo cuối $\rho$, nên $\rho \ne 0$, $s_k = 0$, và $\lVert r_k \rVert = 0$ theo @eq:gmr-sines.
:::

Trong dấu phẩy động, phần dư thật $b - A x_k$ có thể khác $\lvert \gamma_{k + 1} \rvert$, nên một chương trình kiểm tra nó một lần ở cuối, với thêm một phép nhân. @sec:gmr-bicg cho biết hai số này giữ gần nhau đến mức nào.

::: check chk:gmr-algorithm
1. Vì sao $\lVert b - A x \rVert = \lVert \beta e_1 - \tilde{H}_k y \rVert$ với $x = x_0 + V_k y$?
2. $\lvert s_k \rvert = 1$ có nghĩa gì với phần dư ở bước $k$?
3. Vì sao $h_{k + 1, k} = 0$ cho nghiệm đúng?
:::
