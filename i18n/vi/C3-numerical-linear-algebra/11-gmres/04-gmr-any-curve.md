---
title: Đường cong nào cũng có thể xảy ra
source: content/C3-numerical-linear-algebra/11-gmres/04-gmr-any-curve.md
source_hash: "5e58da27"
translator: agent
reviewed_by: ""
---

@prop:gmr-finite nói rằng các phần dư của GMRES không tăng. Định lý tiếp theo [@greenbaum1996] nói rằng đây là quy tắc duy nhất đúng với mọi ma trận: các trị riêng không đặt thêm giới hạn nào lên đường cong.

::: theorem thm:gmr-any-curve (Greenbaum, Pták và Strakoš) {lean="none: chứng minh dựng A và b từ một ma trận đồng hành và một cơ sở được chọn theo các chuẩn phần dư cho trước, một phép dựng dài chưa được làm ở đây"}
Cho $f_0 \ge f_1 \ge \dots \ge f_{n - 1} > 0$, và cho $\lambda_1, \dots, \lambda_n$ là các số thực khác không. Tồn tại một ma trận $A$ với các trị riêng $\lambda_1, \dots, \lambda_n$ và một vectơ $b$ sao cho GMRES trên $A x = b$ từ $x_0 = 0$ có $\lVert r_k \rVert = f_k$ với $k = 0, \dots, n - 1$.
:::

::: proof
Cho $g \in \mathbb{R}^n$ có các phần tử $g_j = (f_{j - 1}^2 - f_j^2)^{1/2}$ với $j < n$ và $g_n = f_{n - 1}$. Khi đó $\sum_{j > k} g_j^2 = f_k^2$. Cho $w_1, \dots, w_n$ là các cột của một ma trận trực giao $W$, và đặt $b = W g$.

Trước hết ta chỉ ra điều ta cần. Giả sử $A$ khả nghịch và $A^j b = w_j$ với $j = 1, \dots, n - 1$. Khi đó $A \mathcal{K}_k(A, b)$ được sinh bởi $w_1, \dots, w_k$ với $k < n$. Phần dư $b - A x$ với $x \in \mathcal{K}_k$ nhỏ nhất khi $A x$ là hình chiếu trực giao của $b$ lên bao tuyến tính đó. Vậy $r_k = \sum_{j > k} g_j w_j$ và $\lVert r_k \rVert = f_k$.

Bây giờ ta dựng $A$. Cho $\chi(z) = z^n + a_{n - 1} z^{n - 1} + \dots + a_0 = \prod_i (z - \lambda_i)$, nên $a_0 = (-1)^n \prod_i \lambda_i \ne 0$. Các vectơ $b, w_1, \dots, w_{n - 1}$ là một cơ sở của $\mathbb{R}^n$, vì $g_n \ne 0$. Định nghĩa $A$ trên cơ sở này bởi
$$ A b = w_1 , \qquad A w_j = w_{j + 1} \ (j < n - 1) , \qquad A w_{n - 1} = -a_0 b - \sum_{i = 1}^{n - 1} a_i w_i . $$
Khi đó $A^j b = w_j$ với $j < n$, và $A^n b = -a_0 b - \sum_{i \ge 1} a_i A^i b$, nên $\chi(A) b = 0$. Trong cơ sở $b, A b, \dots, A^{n - 1} b$, ma trận của $A$ là ma trận đồng hành của $\chi$, có đa thức đặc trưng là $\chi$. Vậy các trị riêng của $A$ là $\lambda_1, \dots, \lambda_n$, và $A$ khả nghịch.
:::

Chứng minh cho $A = W R K^{-1} W^{\mathsf T}$, trong đó $K = [g, e_1, \dots, e_{n - 1}]$ và $R$ là ma trận tam giác trên: ma trận đơn vị ở $n - 1$ cột đầu, rồi cột $-a_0 g - \sum_i a_i e_i$. Hàm Go `AnyCurve` nhân $e_j$ với $c^j$ cho một $c > 0$ nào đó, điều này không thay đổi gì trong số học chính xác nhưng giữ các số ở cỡ vừa phải.

@fig:gmr-any-curve cho thấy hai đường cong có cùng các trị riêng. Một đường ở mức 1 trong năm bước và ở mức $0.5$ trong bốn bước. Đường kia giảm như $0.3^k$. GMRES tái tạo cả hai đến $10^{-7}$. Trên $[1, 10]$, đa thức Chebyshev cho $\min_p \max_i \lvert p(\lambda_i) \rvert \le 2 \cdot 0.52^k$, bằng $0.0106$ tại $k = 8$. Ma trận thứ nhất có $\lVert r_8 \rVert = 0.5$, nên theo @thm:gmr-diagonalizable, $\kappa(X)$ của nó ít nhất là 47.

::: figure fig:gmr-any-curve {fig=c3-gmr-any-curve width=0.85}
Hai ma trận cấp 10 với các trị riêng $1, 2, \dots, 10$, được dựng như trong chứng minh của @thm:gmr-any-curve. Các vòng tròn rỗng đánh dấu các phần dư được cho trước, và các đường nối các phần dư mà GMRES tính được. Cả hai đạt 0 ở bước 10.
:::

Vậy một cận cho GMRES chỉ dùng các trị riêng không thể đúng với mọi ma trận. Nó phải dùng thêm $\kappa(X)$, hoặc một tập như $W(A)$ hay $\Lambda_\varepsilon(A)$ nhìn thấy được tính không chuẩn tắc. Định lý cũng cho phép $f_0 = \dots = f_{n - 1}$: GMRES có thể không tiến chút nào cho đến bước $n$. Arioli, Pták và Strakoš mô tả mọi cặp $A$, $b$ với một đường cong cho trước và các trị riêng cho trước [@arioli1998]. @sec:gmr-restart đưa ra một ma trận đơn giản làm được điều này.

::: check chk:gmr-any-curve
1. Vì sao $\lVert r_k \rVert = f_k$ khi $A \mathcal{K}_k(A, b)$ được sinh bởi $w_1, \dots, w_k$?
2. Vì sao $b, w_1, \dots, w_{n - 1}$ là một cơ sở?
3. Định lý nói gì về các cận chỉ dùng các trị riêng?
:::
