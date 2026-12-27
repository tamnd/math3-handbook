---
title: "Nhân suy biến"
source: content/N24-integral-equations/02-fredholm-determinant/02-fdet-degenerate.md
source_hash: "71d55bc7"
translator: agent
reviewed_by: ""
---

Một số phương trình tích phân ngay từ đầu đã là hệ hữu hạn. Trong phương trình
$$ u(x) - \lambda \int_0^1 (xy + x^2 y^2) \, u(y) \, dy = 1 $$ {#eq:fdet-degenerate-example}
tích phân là $c_1 x + c_2 x^2$ với hai số $c_1 = \int_0^1 y\,u(y)\,dy$ và $c_2 = \int_0^1 y^2 u(y)\,dy$. Vậy ta chỉ có hai ẩn.

::: definition def:fdet-degenerate (Nhân suy biến và giá trị đặc trưng)
Cho $[a, b]$ là một đoạn, và cho $k$ là một hàm liên tục trên $[a, b]^2$ với toán tử $(Ku)(x) = \int_a^b k(x, y) \, u(y) \, dy$.

1. Nhân $k$ là một **nhân suy biến** nếu có các hàm liên tục $a_1, \dots, a_N$ và $b_1, \dots, b_N$ trên $[a, b]$ với $k(x, y) = \sum_{i=1}^N a_i(x) \, b_i(y)$.
2. Một số $\lambda \in \mathbb{C}$ là một **giá trị đặc trưng** của $k$ nếu có một hàm liên tục $u \ne 0$ với $u = \lambda K u$.
:::

Một giá trị đặc trưng không bao giờ bằng 0, và $\lambda$ là một giá trị đặc trưng khi và chỉ khi $\mu = \frac1\lambda$ là một trị riêng của $K$. Phương trình của Fredholm có tham số đứng trước tích phân, nên định thức của ông cho thấy $\lambda$ chứ không cho thấy $\mu$.

::: proposition prop:fdet-degenerate (Một nhân suy biến là một ma trận) {lean="none: Mathlib có đẳng thức định thức cho các ma trận nhưng không có các toán tử tích phân với những nhân như vậy"}
Cho $k(x, y) = \sum_{i=1}^N a_i(x) \, b_i(y)$ với các hàm liên tục $a_i, b_i$ trên $[a, b]$, cho $g$ liên tục và $\lambda \in \mathbb{C}$. Đặt
$$ A = (A_{ij}) , \quad A_{ij} = \int_a^b b_i(y) \, a_j(y) \, dy , \qquad \beta_i = \int_a^b b_i(y) \, g(y) \, dy . $$

1. Nếu $u$ là một nghiệm liên tục của $u - \lambda K u = g$, thì vectơ $c$ với $c_i = \int_a^b b_i u$ là nghiệm của $(I - \lambda A) c = \beta$. Nếu $c$ là nghiệm của hệ này, thì $u = g + \lambda \sum_j c_j a_j$ là nghiệm của phương trình tích phân. Hai ánh xạ này giữa các nghiệm $u$ và các nghiệm $c$ là nghịch đảo của nhau.
2. Nếu $\det(I - \lambda A) \ne 0$, thì phương trình tích phân có đúng một nghiệm liên tục với mỗi $g$.
3. Nếu $\det(I - \lambda A) = 0$, thì $\lambda$ là một giá trị đặc trưng, và các nghiệm của $u = \lambda K u$ tạo thành một không gian có số chiều $\dim \ker (I - \lambda A)$.
:::

::: proof
Với mỗi $u$ liên tục, ta có $Ku = \sum_j c_j a_j$ với $c_j = \int b_j u$. Nếu $u = g + \lambda \sum_j c_j a_j$ với các $c_j$ này, hãy nhân với $b_i$ rồi lấy tích phân. Ta được $c_i = \beta_i + \lambda \sum_j A_{ij} c_j$, chính là hệ phương trình.

Ngược lại, cho $c$ là nghiệm của hệ và đặt $u = g + \lambda \sum_j c_j a_j$. Khi đó $\int b_i u = \beta_i + \lambda \sum_j A_{ij} c_j = c_i$. Vậy $Ku = \sum_j c_j a_j$, và $u = g + \lambda K u$.

Phép tính cuối cùng cũng cho thấy rằng $c \mapsto u \mapsto \big(\int b_i u\big)$ là ánh xạ đồng nhất. Phép tính thứ nhất cho thấy rằng $u \mapsto c \mapsto g + \lambda \sum_j c_j a_j = u$ là ánh xạ đồng nhất. Điều này chứng minh phần 1. Với $\lambda = 0$, phương trình tích phân và hệ đều có đúng một nghiệm. Phần 2 và phần 3 suy ra từ đại số tuyến tính, trong đó phần 3 dùng $g = 0$ và $\beta = 0$. Khi ấy hai ánh xạ là tuyến tính, nên chúng giữ nguyên số chiều, và $\lambda \ne 0$ vì $\det I = 1$.
:::

Số $\det(I - \lambda A)$ là định thức Fredholm đầu tiên của chương này. Đây là một đa thức của $\lambda$ có bậc không vượt quá $N$ và có giá trị 1 tại $\lambda = 0$. Các hàm $a_i, b_i$ không duy nhất, nhưng @sec:fdet-series chỉ ra rằng đa thức chỉ phụ thuộc vào $k$.

::: example ex:fdet-two-unknowns (Hai ẩn)
Với @eq:fdet-degenerate-example, lấy $a_1 = x$, $a_2 = x^2$ và $b_1 = y$, $b_2 = y^2$. Khi đó
$$ A = \begin{bmatrix} \frac13 & \frac14 \\ \frac14 & \frac15 \end{bmatrix} , \qquad \det(I - \lambda A) = 1 - \frac{8}{15} \lambda + \frac{1}{240} \lambda^2 . $$
Các không điểm là $\lambda = 64 \pm 4\sqrt{241}$, khoảng $1.9033$ và $126.0967$. Với $\lambda = 1$, định thức bằng $\frac{113}{240}$. Với $g = 1$ ta có $\beta = (\frac12, \frac13)$, và hệ có nghiệm $c = \big(\frac{116}{113}, \frac{250}{339}\big)$. Vậy
$$ u(x) = 1 + \frac{116}{113}\,x + \frac{250}{339}\,x^2 . $$
:::

::: example ex:fdet-no-characteristic (Hoàn toàn không có giá trị đặc trưng)
Lấy $k(x, y) = \sin x \cos y$ trên $[0, 2\pi]$. Ở đây $N = 1$ và $A_{11} = \int_0^{2\pi} \cos y \sin y \, dy = 0$. Vậy $\det(I - \lambda A) = 1$ với mọi $\lambda$, và $k$ không có giá trị đặc trưng nào. Với mỗi $\lambda$, phương trình $u - \lambda K u = g$ có một nghiệm duy nhất $u(x) = g(x) + \lambda \sin x \int_0^{2\pi} g(y) \cos y \, dy$.
:::

@fig:fdet-degenerate cho thấy lý do ta được một hệ nhỏ. Đó là một đẳng thức cho các ma trận, và ta dùng đẳng thức này nhiều lần.

::: figure fig:fdet-degenerate {fig=n24-fdet-degenerate width=0.82}
Sau khi thay tích phân bằng một tổng với $n$ nút, một nhân suy biến là tích của một ma trận cao có các cột $a_j(x_i)$ và một ma trận rộng có các hàng $b_i(x_j)$. Tích theo thứ tự ngược lại, chia cho $n$, là một ma trận nhỏ cỡ $N$, và ma trận này gần với $A$.
:::

::: lemma lem:fdet-sylvester (Hai thứ tự của một tích)
Cho $P$ là một ma trận $n \times N$ và $Q$ là một ma trận $N \times n$ với các phần tử phức. Khi đó $\det(I_n - PQ) = \det(I_N - QP)$.
:::

::: proof
Nhân ma trận khối $M = \begin{bmatrix} I_n & P \\ Q & I_N \end{bmatrix}$ theo hai cách:
$$ M \begin{bmatrix} I_n & 0 \\ -Q & I_N \end{bmatrix} = \begin{bmatrix} I_n - PQ & P \\ 0 & I_N \end{bmatrix} , \qquad \begin{bmatrix} I_n & 0 \\ -Q & I_N \end{bmatrix} M = \begin{bmatrix} I_n & P \\ 0 & I_N - QP \end{bmatrix} . $$
Thừa số nhân vào có định thức 1. Vậy $\det M$ bằng cả $\det(I_n - PQ)$ lẫn $\det(I_N - QP)$.
:::

::: pitfall pit:fdet-lambda-side (Vị trí của tham số)
Các sách về toán tử viết $(\mu I - K) u = g$, còn phương trình của Fredholm là $(I - \lambda K) u = g$. Hai phương trình trùng nhau khi $\mu = \frac1\lambda$, sai khác một thừa số ở vế phải. Nếu có vô hạn trị riêng $\mu_j$, thì chúng tiến gần đến 0. Khi đó các giá trị đặc trưng $\lambda_j$ tiến ra vô cùng, giống như các không điểm của một hàm nguyên.
:::

::: check chk:fdet-degenerate
1. Tìm ma trận $A$ và $\det(I - \lambda A)$ cho $k(x, y) = 1 + xy$ trên $[-1, 1]$.
2. Viết $k(x, y) = \cos(x - y)$ trên $[0, 2\pi]$ thành một nhân suy biến, và tìm các giá trị đặc trưng của nhân ấy cùng với số chiều của các không gian nghiệm.
3. Với nhân $xy$ trên $[0, 1]$ và $\lambda = 3$, tìm một hàm liên tục $g$ sao cho $u - \lambda K u = g$ không có nghiệm.
:::
