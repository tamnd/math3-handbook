---
title: "Phương pháp phạt bậc hai"
source: content/C4-optimization/09-interior-point/01-ipm-penalty.md
source_hash: "d35b74f6"
translator: agent
reviewed_by: ""
---

Xét bài toán @eq:kkt-problem chỉ với các ràng buộc đẳng thức: cực tiểu hóa $f(x)$ với ràng buộc $h(x) = 0$, trong đó $h = (h_1, \dots, h_p)$ ánh xạ $\mathbb{R}^n$ vào $\mathbb{R}^p$. Một phương pháp phạt bỏ ràng buộc đi và thay vào đó tính một cái giá cho việc vi phạm ràng buộc.

::: definition def:ipm-quadratic-penalty (Hàm phạt bậc hai)
Với $\rho > 0$, hàm phạt bậc hai của bài toán là
$$ P_\rho(x) = f(x) + \frac{\rho}{2} \lVert h(x) \rVert^2 . $$ {#eq:ipm-penalty}
**Phương pháp phạt bậc hai** cực tiểu hóa $P_\rho$ với một dãy giá trị tăng của $\rho$, mỗi lần bắt đầu từ điểm cực tiểu trước đó. Một bất đẳng thức $g_i(x) \le 0$ thêm số hạng $\frac{\rho}{2} \max(0, g_i(x))^2$.
:::

::: lean def:ipm-quadratic-penalty
:::

::: algorithm alg:ipm-penalty (Phương pháp phạt bậc hai) {lean="none: thủ tục làm việc với các số dấu phẩy động, và Mathlib không có đặc tả cho kết quả của nó"}
Đầu vào: $f$ và $h$ cùng các đạo hàm của chúng, một điểm xuất phát $x_0$, một tham số phạt đầu tiên $\rho_0 > 0$, một hệ số $\kappa > 1$ và một số vòng $N$.
1. đặt $x = x_0$ và $\rho = \rho_0$
2. với $k = 0, 1, \dots, N - 1$:
3. | cực tiểu hóa $P_\rho$ bằng Newton tắt dần (@alg:qnwt-damped-newton) từ $x$, và đặt $x$ bằng điểm cực tiểu
4. | đặt $\nu = \rho \, h(x)$, ước lượng của các nhân tử
5. | đặt $\rho = \kappa \rho$
6. trả về $x$ và $\nu$
:::

Cho $f(x, y) = x^2 + y^2$ và $h(x, y) = x + y - 1$. Nghiệm là $(\frac12, \frac12)$, và điều kiện Lagrange $2x + \nu = 0$ tại đó cho nhân tử $\nu^* = -1$. Theo tính đối xứng, điểm cực tiểu của $P_\rho$ có $x = y$, và $2x + \rho (2x - 1) = 0$ cho $x_\rho = y_\rho = \rho / (2 + 2\rho)$. Giá trị này bằng $0.25$, $0.4545$, $0.4950$ và $0.4995$ với $\rho = 1$, $10$, $100$ và $1000$, và mỗi lần cực tiểu hóa chỉ cần một bước Newton, vì $P_\rho$ là hàm bậc hai (`TestPenaltyExample`). Ước lượng $\rho \, h(x_\rho) = -\rho / (1 + \rho)$ tiến tới $\nu^* = -1$. @fig:ipm-penalty cho thấy các đường mức.

::: figure fig:ipm-penalty {fig=c4-ipm-penalty width=1}
Các đường mức $P_\rho = \min P_\rho + d$ với $d = 0.02$, $0.08$ và $0.2$ của hàm phạt của $x^2 + y^2$ với ràng buộc $x + y = 1$, với $\rho = 1$, $10$ và $100$. Điểm đen là điểm cực tiểu $x_\rho = y_\rho = \rho/(2 + 2\rho)$, và điểm rỗng là nghiệm $(\frac12, \frac12)$ trên đường thẳng màu xám. Ma trận Hesse có trị riêng $2 + 2\rho$ theo hướng cắt ngang đường thẳng và $2$ theo hướng dọc nó, nên các elip mỏng dần khi $\rho$ tăng.
:::

## Sự hội tụ

::: theorem thm:ipm-penalty-convergence (Sự hội tụ của phương pháp phạt) {lean="none: Mathlib không có kết quả hội tụ cho các phương pháp phạt, và chứng minh cả ba phần đều dài"}
Cho $f$ và $h$ liên tục, và cho $x^*$ là một điểm cực tiểu toàn cục của $f$ trên tập $\{ h = 0 \}$. Cho $0 < \rho_0 < \rho_1 < \dots$ với $\rho_k \to \infty$, và cho $x_k$ là một điểm cực tiểu toàn cục của $P_{\rho_k}$.

1. Các giá trị $P_{\rho_k}(x_k)$ và $f(x_k)$ tăng theo $k$, chúng không vượt quá $f(x^*)$, và $\lVert h(x_k) \rVert$ giảm.
2. Mọi điểm giới hạn của $(x_k)$ là một điểm cực tiểu toàn cục của $f$ trên $\{ h = 0 \}$.
:::

Kế hoạch chứng minh có ba bước, và @exr:ipm-penalty-convergence-proof yêu cầu các chi tiết.

1. So sánh $x_k$ và $x_{k+1}$ trong $P_{\rho_k}$ và trong $P_{\rho_{k+1}}$, rồi cộng hai bất đẳng thức. Điều này cho phần 1, trừ cận trên.
2. Vì $h(x^*) = 0$, ta có $f(x_k) + \frac{\rho_k}{2} \lVert h(x_k) \rVert^2 \le P_{\rho_k}(x^*) = f(x^*)$.
3. Dọc theo một dãy con $x_k \to \bar x$, bước 2 cho $\lVert h(x_k) \rVert^2 \le 2 (f(x^*) - f(x_k)) / \rho_k \to 0$, nên $h(\bar x) = 0$, và $f(\bar x) \le f(x^*)$.

Trong thực hành $x_k$ là một điểm dừng, không phải một điểm cực tiểu toàn cục. Khi đó ước lượng ở bước 4 của @alg:ipm-penalty cho các nhân tử.

::: proposition prop:ipm-penalty-multiplier (Hàm phạt ước lượng các nhân tử) {lean="none: giới hạn của các nhân tử cần một lập luận dài với hạng của ma trận Jacobi"}
Cho $f$ và $h$ thuộc lớp $C^1$, với ma trận Jacobi $J(x)$ của $h$. Cho $\rho_k \to \infty$, $\nabla P_{\rho_k}(x_k) = 0$ và $x_k \to \bar x$, trong đó $J(\bar x)$ có hạng $p$. Khi đó $\nu_k = \rho_k h(x_k)$ hội tụ tới một vectơ $\nu^*$, và
$$ h(\bar x) = 0 , \qquad \nabla f(\bar x) + J(\bar x)^{\mathsf T} \nu^* = 0 . $$
:::

::: proof
Gradient của @eq:ipm-penalty cho $\nabla f(x_k) + J(x_k)^{\mathsf T} \nu_k = 0$. Ma trận $J(\bar x) J(\bar x)^{\mathsf T}$ khả nghịch, nên theo tính liên tục $J(x_k) J(x_k)^{\mathsf T}$ khả nghịch với $k$ lớn. Nhân với $J(x_k)$ rồi giải:
$$ \nu_k = - \big( J(x_k) J(x_k)^{\mathsf T} \big)^{-1} J(x_k) \nabla f(x_k) \to - \big( J(\bar x) J(\bar x)^{\mathsf T} \big)^{-1} J(\bar x) \nabla f(\bar x) = \nu^* . $$
Giới hạn của phương trình gradient là $\nabla f(\bar x) + J(\bar x)^{\mathsf T} \nu^* = 0$. Vì $(\nu_k)$ bị chặn, $h(x_k) = \nu_k / \rho_k \to 0$.
:::

Vậy $\bar x$ thỏa mãn các điều kiện @eq:kkt-conditions với nhân tử $\nu^*$, và $h(x_k)$ xấp xỉ $\nu^* / \rho_k$. Để đáp ứng ràng buộc với dung sai $\varepsilon$, phương pháp cần $\rho$ cỡ $\lVert \nu^* \rVert / \varepsilon$. Một $\rho$ lớn có cái giá của nó.

::: proposition prop:ipm-penalty-conditioning (Tham số phạt lớn gây điều kiện xấu) {lean="none: các cận giá trị riêng cần lý thuyết phổ của ma trận đối xứng ở một dạng dài để dùng"}
Cho $H$ là một ma trận đối xứng cỡ $n \times n$, cho $J$ là một ma trận cỡ $p \times n$ có hạng $p < n$ với giá trị kỳ dị nhỏ nhất $s_p > 0$, và cho $\rho > 0$. Cho $\lambda_1 \ge \dots \ge \lambda_n$ là các trị riêng của $H + \rho J^{\mathsf T} J$. Khi đó $\lambda_p \ge \rho s_p^2 - \lVert H \rVert$, và $\lambda_{p+1}, \dots, \lambda_n$ nằm trong $[-\lVert H \rVert, \lVert H \rVert]$.
:::

::: proof
Cho $R(v)$ là thương Rayleigh của $H + \rho J^{\mathsf T} J$. Trên không gian hàng của $J$, có số chiều $p$, ta có $\lVert Jv \rVert \ge s_p \lVert v \rVert$, nên $R(v) \ge -\lVert H \rVert + \rho s_p^2$. Trên không gian không của $J$, có số chiều $n - p$, ta có $R(v) = v^{\mathsf T} H v / \lVert v \rVert^2 \le \lVert H \rVert$. Định lý Courant-Fischer (@thm:man-courant-fischer) biến hai cận này thành $\lambda_p \ge \rho s_p^2 - \lVert H \rVert$ và $\lambda_{p+1} \le \lVert H \rVert$. Cuối cùng $\lambda_n \ge -\lVert H \rVert$, vì $\rho J^{\mathsf T} J$ nửa xác định dương.
:::

Ma trận Hesse của $P_\rho$ là $\nabla^2 f + \sum_j \rho h_j \nabla^2 h_j + \rho J^{\mathsf T} J$. Hai số hạng đầu của nó tạo thành ma trận Hesse của hàm Lagrange tại $\nu = \rho h$, ma trận này vẫn bị chặn theo @prop:ipm-penalty-multiplier. Vậy $p$ trị riêng tăng như $\rho$ còn các trị riêng khác vẫn bị chặn, và số điều kiện tăng ít nhất như $\rho$. Trong ví dụ, các trị riêng là $2 + 2\rho$ và $2$. Phương pháp Newton bất biến afin (@prop:qnwt-affine-invariance), nên nó không bị chậm lại, nhưng mỗi hệ Newton mất khoảng $\log_{10} \rho$ chữ số. Phương pháp hạ gradient chậm đi $\rho$ lần.

## Hàm phạt chính xác

Một hàm phạt không trơn tránh được $\rho$ lớn.

::: definition def:ipm-exact-penalty (Hàm phạt $\ell_1$)
Hàm phạt $\ell_1$ của @eq:kkt-problem là
$$ f(x) + \rho \Big( \sum_{j=1}^p \lvert h_j(x) \rvert + \sum_{i=1}^m \max(0, g_i(x)) \Big) . $$
Nó là một **hàm phạt chính xác**: theo @prop:ipm-exact-penalty, một $\rho$ hữu hạn làm cho một nghiệm của bài toán trở thành một điểm cực tiểu của hàm này.
:::

::: lean def:ipm-exact-penalty
:::

::: proposition prop:ipm-exact-penalty (Một tham số phạt hữu hạn là chính xác)
Cho $f$ lồi, cho $h(x) = Ax - b$, và cho $x^*$ cực tiểu hóa hàm Lagrange $f + \langle \nu^*, h \rangle$ với $h(x^*) = 0$. Nếu $\rho \ge \lVert \nu^* \rVert_\infty$ thì $x^*$ cực tiểu hóa $f + \rho \lVert h \rVert_1$. Nếu $\rho > \lVert \nu^* \rVert_\infty$ thì mọi điểm cực tiểu của $f + \rho \lVert h \rVert_1$ đều chấp nhận được, và do đó là nghiệm của bài toán.
:::

::: proof
Với mọi $x$, $f(x) + \langle \nu^*, h(x) \rangle \ge f(x^*)$, và $\lvert \langle \nu^*, h(x) \rangle \rvert \le \lVert \nu^* \rVert_\infty \lVert h(x) \rVert_1$. Do đó
$$ f(x) + \rho \lVert h(x) \rVert_1 \ge f(x^*) + (\rho - \lVert \nu^* \rVert_\infty) \lVert h(x) \rVert_1 \ge f(x^*) . $$
Nếu $\rho > \lVert \nu^* \rVert_\infty$ và $h(x) \ne 0$, số hạng ở giữa lớn hơn $f(x^*)$, nên $x$ không phải là một điểm cực tiểu.
:::

::: lean prop:ipm-exact-penalty
:::

Trong ví dụ, $\nu^* = -1$. Với $\rho < 1$ điểm cực tiểu của $x^2 + y^2 + \rho \lvert x + y - 1 \rvert$ là $(\frac\rho2, \frac\rho2)$, và với $\rho \ge 1$ nó là nghiệm $(\frac12, \frac12)$. Cái giá phải trả là một điểm gãy tại nghiệm, nơi phương pháp Newton không áp dụng được. Mục tiếp theo giữ hàm phạt trơn và thêm số hạng nhân tử của chứng minh trên.

::: check chk:ipm-penalty
Cực tiểu hóa $x^2$ với ràng buộc $x = 1$. Tìm $\nu^*$. Tìm điểm cực tiểu của $x^2 + \rho \lvert x - 1 \rvert$ với $\rho = 1$ và với $\rho = 3$, rồi so sánh với @prop:ipm-exact-penalty.
:::
