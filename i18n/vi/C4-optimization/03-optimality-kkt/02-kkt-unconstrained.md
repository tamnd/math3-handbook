---
title: "Bài toán không có ràng buộc"
source: content/C4-optimization/03-optimality-kkt/02-kkt-unconstrained.md
source_hash: "c0572bb1"
translator: agent
reviewed_by: ""
---

Với $m = p = 0$, tập chấp nhận được là toàn bộ $\mathbb{R}^n$. N2, Chương 7 đã cho các phép thử cho trường hợp này. Mục này phát biểu lại chúng dưới dạng các điều kiện cần và đủ, là dạng mà phần còn lại của chương mở rộng.

## Điều kiện bậc một và bậc hai

Quy tắc Fermat (@thm:fermat-rn) nói rằng tại một điểm cực tiểu địa phương $x^*$ của một hàm khả vi $f$, gradient bằng không. Khi đó điểm này là một [[critical-point|điểm tới hạn]]. Đạo hàm bậc hai cho nhiều thông tin hơn.

::: proposition prop:kkt-second-order-unconstrained (Điều kiện bậc hai khi không có ràng buộc) {lean="none: Mathlib không có điều kiện cấp hai cho điểm cực tiểu của hàm nhiều biến"}
Cho $f \colon \mathbb{R}^n \to \mathbb{R}$ thuộc lớp $C^2$.

1. Nếu $x^*$ là một điểm cực tiểu địa phương, thì $\nabla f(x^*) = 0$ và $\nabla^2 f(x^*)$ là nửa xác định dương.
2. Nếu $\nabla f(x^*) = 0$ và $\nabla^2 f(x^*)$ là xác định dương, thì $x^*$ là một điểm cực tiểu địa phương ngặt.
:::

::: proof
1. Gradient bằng không theo quy tắc Fermat. Cố định $d \in \mathbb{R}^n$ và đặt $\varphi(t) = f(x^* + t d)$. Khi đó $\varphi$ có một cực tiểu địa phương tại $0$, với $\varphi'(0) = \langle \nabla f(x^*), d \rangle = 0$ và $\varphi''(0) = d^{\mathsf T} \nabla^2 f(x^*) d$. Theo công thức Taylor, $\varphi(t) = \varphi(0) + \frac12 \varphi''(0) t^2 + o(t^2)$. Nếu $\varphi''(0) < 0$, thì $\varphi(t) < \varphi(0)$ với $t \ne 0$ nhỏ, điều này không thể xảy ra. Vậy $d^{\mathsf T} \nabla^2 f(x^*) d \ge 0$ với mọi $d$.
2. Đây là phần 1 của @thm:second-derivative-test-rn.
:::

Ma trận Hesse là đối xứng, nên theo định lý phổ (@thm:spectral-real) nó có một cơ sở trực chuẩn gồm các vectơ riêng $q_1, \dots, q_n$ với các trị riêng thực $\lambda_1 \le \dots \le \lambda_n$. Trong cơ sở này, $d^{\mathsf T} \nabla^2 f(x^*) d = \sum_k \lambda_k c_k^2$ với $d = \sum_k c_k q_k$. Vậy ma trận Hesse là nửa xác định dương khi và chỉ khi $\lambda_1 \ge 0$, và là xác định dương khi và chỉ khi $\lambda_1 > 0$. Nếu $\lambda_1 < 0 < \lambda_n$, thì $f$ giảm từ $x^*$ theo $q_1$ và tăng theo $q_n$, và $x^*$ là một điểm yên ngựa.

Hai điều kiện để lại một khoảng trống: một ma trận Hesse nửa xác định dương nhưng suy biến. Ở đó phép thử không cho kết luận. Tại $x = 0$, các hàm $x^4$, $-x^4$ và $x^3$ đều có $f' = 0$ và $f'' = 0$. Hàm thứ nhất có một cực tiểu ngặt, hàm thứ hai một cực đại ngặt, và hàm thứ ba không có cực trị nào. Các đạo hàm bậc cao hơn hoặc một lập luận trực tiếp phải quyết định.

::: example ex:kkt-quadratic (Một hàm bậc hai)
Cho $f(x) = \frac12 x^{\mathsf T} A x - b^{\mathsf T} x$ với $A$ đối xứng. Khi đó $\nabla f(x) = Ax - b$ và $\nabla^2 f = A$. Nếu $A$ xác định dương, điểm tới hạn duy nhất $x^* = A^{-1} b$ là điểm cực tiểu toàn cục, vì $f$ lồi ngặt. Nếu $A$ có một trị riêng âm $\lambda$ với vectơ riêng $q$, thì $f(tq) = \frac12 \lambda t^2 - t \, b^{\mathsf T} q \to -\infty$, nên $p^* = -\infty$. Nếu $A$ nửa xác định dương và suy biến, một điểm cực tiểu tồn tại khi và chỉ khi $b$ nằm trong không gian cột của $A$.
:::

## Hàm Rosenbrock

Hàm
$$ f(x, y) = (1 - x)^2 + 100 (y - x^2)^2 $$ {#eq:kkt-rosenbrock}
của H. Rosenbrock [@rosenbrock1960] là một bài toán thử chuẩn cho các phương pháp của Chương 6 đến Chương 8. Gradient của nó là
$$ \nabla f(x, y) = \big( -2(1 - x) - 400 x (y - x^2) , \ 200 (y - x^2) \big) . $$
Tọa độ thứ hai chỉ bằng không trên parabol $y = x^2$, và ở đó tọa độ thứ nhất là $-2(1 - x)$. Vậy $(1, 1)$ là điểm tới hạn duy nhất. Nó là điểm cực tiểu toàn cục, vì $f \ge 0 = f(1, 1)$. Ma trận Hesse tại đó có các hàng $(802, -400)$ và $(-400, 200)$, với các trị riêng xấp xỉ $1001.6$ và $0.3994$. Cả hai đều dương, như phần 2 của @prop:kkt-second-order-unconstrained cần, nhưng tỉ số của chúng xấp xỉ $2508$.

Tỉ số của các trị riêng là số điều kiện $\kappa$ của Chương 2. Các đường mức gần $(1, 1)$ là các elip dài gấp khoảng $50$ lần bề rộng, và xa $(1, 1)$ chúng uốn cong theo parabol, như @fig:kkt-rosenbrock cho thấy. Gradient hướng ngang qua thung lũng, không dọc theo nó. Vậy các điều kiện của mục này tìm ra điểm cực tiểu ngay bằng đại số, nhưng một phương pháp chỉ đi theo $-\nabla f$ sẽ di chuyển chậm dọc theo thung lũng. Chương 6 đo xem chậm đến mức nào.

::: figure fig:kkt-rosenbrock {fig=c4-kkt-rosenbrock width=0.75}
Các đường mức của hàm Rosenbrock @eq:kkt-rosenbrock với các giá trị $0.5$, $2$, $8$, $32$ và $128$, với parabol $y = x^2$ vẽ nét đứt. Các đường mức dài và uốn cong quanh parabol, và điểm cực tiểu $(1, 1)$ nằm ở đáy của thung lũng cong.
:::

::: check chk:kkt-unconstrained
Tìm các điểm tới hạn của $f(x, y) = x^3 - 3x + y^2$, và quyết định loại của mỗi điểm bằng các trị riêng của ma trận Hesse. Điểm cực tiểu địa phương có là toàn cục không?
:::
