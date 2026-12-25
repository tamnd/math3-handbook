---
title: "Phương pháp Newton cho bài toán cực tiểu"
source: content/C4-optimization/08-newton-quasi-newton/01-qnwt-newton.md
source_hash: "8ad065df"
translator: agent
reviewed_by: ""
---

Cho $f \colon \mathbb{R}^n \to \mathbb{R}$ khả vi liên tục hai lần. Phương pháp hạ gradient thay $f$ gần $x_k$ bằng mặt phẳng tiếp xúc của nó cộng với một cái bát cố định $\frac{1}{2t} \lVert p \rVert^2$. Phương pháp Newton dùng chính cái bát mà $f$ có tại $x_k$, cho bởi [[hessian-matrix|ma trận Hesse]].

## Bước Newton

Theo công thức Taylor cấp hai, gần $x_k$ hàm $f(x_k + p)$ gần với mô hình bậc hai
$$ m_k(p) = f(x_k) + \nabla f(x_k)^{\mathsf T} p + \frac12 p^{\mathsf T} \nabla^2 f(x_k) p . $$ {#eq:qnwt-model}
Sai số là $o(\lVert p \rVert^2)$. Nếu $\nabla^2 f(x_k)$ xác định dương thì mô hình lồi ngặt, và điểm cực tiểu của nó là điểm tại đó $\nabla f(x_k) + \nabla^2 f(x_k) p = 0$.

::: definition def:qnwt-newton-step (Bước Newton)
Cho $\nabla^2 f(x_k)$ xác định dương. **Bước Newton** tại $x_k$ là nghiệm $p_k$ của hệ tuyến tính
$$ \nabla^2 f(x_k) \, p = - \nabla f(x_k) , $$ {#eq:qnwt-newton-system}
tức là điểm cực tiểu của mô hình @eq:qnwt-model. **Phương pháp Newton cho bài toán cực tiểu** bắt đầu tại $x_0$ và đặt $x_{k+1} = x_k + p_k$ với $k = 0, 1, 2, \dots$
:::

::: lean def:qnwt-newton-step
:::

Vậy đây là [[newton-method|phương pháp Newton]] của N1 (@alg:newton) và N2 (@alg:newton-rn) áp dụng cho $\nabla f = 0$, mà ma trận Jacobi của nó là ma trận Hesse. Với một biến, bước là $x_{k+1} = x_k - f'(x_k) / f''(x_k)$. Bài toán cực tiểu thêm ba điều: ma trận Hesse đối xứng, nó xác định dương gần một điểm cực tiểu ngặt (@prop:kkt-second-order-unconstrained), và các giá trị của $f$ có thể đánh giá một bước.

Ví dụ, cho $f(x) = x - \log x$ trên $x > 0$. Khi đó $f'(x) = 1 - 1/x$ và $f''(x) = 1/x^2$, nên $f$ lồi ngặt với điểm cực tiểu $x^* = 1$. Tại $x_0 = 0.5$ ta có $f'(0.5) = -1$ và $f''(0.5) = 4$, nên mô hình là $f(0.5) - (x - 0.5) + 2 (x - 0.5)^2$. Điểm cực tiểu của nó là $x_1 = 0.5 + \frac14 = 0.75$. @fig:qnwt-model cho thấy mô hình và hàm.

::: figure fig:qnwt-model {fig=c4-qnwt-model width=0.8}
Hàm $f(x) = x - \log x$ (nét liền) và mô hình bậc hai $m_0$ của nó tại $x_0 = 0.5$ (nét đứt). Hai đường cong tiếp xúc tới cấp hai tại $x_0$. Mô hình cong lên nhanh hơn, nên điểm cực tiểu $x_1 = 0.75$ của nó nằm giữa $x_0$ và điểm cực tiểu $x^* = 1$ của $f$. Giá trị $f(x_1) \approx 1.038$ nằm dưới $f(x_0) \approx 1.193$.
:::

Nếu $f(x) = \frac12 x^{\mathsf T} A x - b^{\mathsf T} x$ với $A$ xác định dương thì mô hình là chính xác, và một bước Newton từ bất kỳ điểm nào cũng rơi đúng vào $x^* = A^{-1} b$. Trên thung lũng @eq:gdes-valley, một bước này thay cho khoảng $\kappa$ bước gradient cho mỗi chữ số.

## Tính bất biến afin

Phương pháp hạ gradient phụ thuộc vào hệ tọa độ: với $z = \sqrt{\kappa} \, y$ thung lũng trở thành cái bát tròn $\frac12 (x^2 + z^2)$, mà phương pháp hạ gradient giải trong một bước. Phương pháp Newton không thấy một phép đổi như vậy.

::: proposition prop:qnwt-affine-invariance (Tính bất biến afin) {lean="none: chứng minh cần quy tắc dây chuyền cho ma trận Hesse, mà Mathlib không cho ở dạng ma trận"}
Cho $A$ là một ma trận khả nghịch cỡ $n \times n$, $b \in \mathbb{R}^n$ và $g(y) = f(Ay + b)$. Cho $y_0 \in \mathbb{R}^n$ và $x_0 = A y_0 + b$. Nếu các điểm lặp Newton $x_k$ của $f$ từ $x_0$ được xác định, thì các điểm lặp Newton $y_k$ của $g$ từ $y_0$ cũng được xác định, và $x_k = A y_k + b$ với mọi $k$.
:::

::: proof
Theo quy tắc dây chuyền, $\nabla g(y) = A^{\mathsf T} \nabla f(Ay + b)$ và $\nabla^2 g(y) = A^{\mathsf T} \nabla^2 f(Ay + b) A$. Cho $x_k = A y_k + b$, và viết $H = \nabla^2 f(x_k)$ và $p_k = -H^{-1} \nabla f(x_k)$. Khi đó $A^{\mathsf T} H A$ xác định dương, vì $(Az)^{\mathsf T} H (Az) > 0$ với $z \ne 0$. Bước Newton của $g$ tại $y_k$ là
$$ q_k = - (A^{\mathsf T} H A)^{-1} A^{\mathsf T} \nabla f(x_k) = - A^{-1} H^{-1} \nabla f(x_k) = A^{-1} p_k . $$
Vậy $A y_{k+1} + b = A y_k + b + A q_k = x_k + p_k = x_{k+1}$. Khẳng định suy ra bằng quy nạp theo $k$.
:::

Bước gradient của $g$ trở thành $-t A A^{\mathsf T} \nabla f(x_k)$ trong tọa độ của $f$, một bước khác trừ khi $A$ trực giao. Vậy số điều kiện $\kappa$ của Chương 6 không đóng vai trò gì với phương pháp Newton. Định lý dưới đây vẫn dùng các chuẩn, và chúng phụ thuộc vào hệ tọa độ; @sec:qnwt-damped quay lại điểm này.

## Hội tụ bậc hai

Chuẩn của một ma trận dưới đây là chuẩn toán tử $\lVert H \rVert = \max_{\lVert v \rVert = 1} \lVert H v \rVert$. Với $H$ đối xứng, nó là giá trị $\lvert \lambda \rvert$ lớn nhất trên các trị riêng $\lambda$ của $H$.

::: theorem thm:qnwt-local-quadratic (Hội tụ bậc hai địa phương) {lean="none: Mathlib không có kết quả hội tụ cho phương pháp Newton nhiều biến"}
Cho $\mu > 0$ và $L > 0$, cho $x^* \in \mathbb{R}^n$, và cho $f$ thuộc lớp $C^2$ trên một tập mở chứa hình cầu đóng $\bar B = \{ x : \lVert x - x^* \rVert \le \mu / (2L) \}$. Giả sử $\nabla f(x^*) = 0$, $\nabla^2 f(x^*) \succeq \mu I$, và
$$ \lVert \nabla^2 f(x) - \nabla^2 f(y) \rVert \le L \lVert x - y \rVert \qquad \text{for all } x, y \in \bar B . $$
Nếu $x_k \in \bar B$ thì $\nabla^2 f(x_k) \succeq \frac{\mu}{2} I$, bước Newton tại $x_k$ được xác định, và
$$ \lVert x_{k+1} - x^* \rVert \le \frac{L}{\mu} \lVert x_k - x^* \rVert^2 . $$ {#eq:qnwt-quadratic}
Vậy nếu $x_0 \in \bar B$ thì mọi $x_k$ nằm trong $\bar B$, và $\frac{L}{\mu} \lVert x_k - x^* \rVert \le \big( \frac{L}{\mu} \lVert x_0 - x^* \rVert \big)^{2^k} \le 2^{-2^k}$.
:::

Kế hoạch chứng minh có hai bước, và @exr:qnwt-local-quadratic-proof yêu cầu các chi tiết. Viết $e = x_k - x^*$ và $A_k = \nabla^2 f(x_k)$.

1. Với một vectơ đơn vị $v$, cận Lipschitz cho $v^{\mathsf T} A_k v \ge v^{\mathsf T} \nabla^2 f(x^*) v - L \lVert e \rVert \ge \mu - \frac{\mu}{2}$. Vậy $A_k \succeq \frac{\mu}{2} I$, và $\lVert A_k^{-1} \rVert \le 2/\mu$.
2. Vì $\nabla f(x^*) = 0$, định lý cơ bản của giải tích dọc theo đoạn thẳng từ $x^*$ tới $x_k$ cho
$$ x_{k+1} - x^* = e - A_k^{-1} \nabla f(x_k) = A_k^{-1} \int_0^1 \big( A_k - \nabla^2 f(x^* + s e) \big) e \, ds . $$
Chuẩn của hàm dưới dấu tích phân không quá $L (1 - s) \lVert e \rVert^2$, và tích phân của nó là $\frac{L}{2} \lVert e \rVert^2$. Cùng với bước 1, điều này cho @eq:qnwt-quadratic. Phần còn lại suy ra bằng quy nạp, vì $\frac{L}{\mu} \lVert e \rVert \le \frac12$ trong $\bar B$.

Với $n = 1$, đây là @thm:newton-quadratic của N1 cho phương trình $f' = 0$, với $m = \mu/2$ và $M_2 = L$; @thm:bder-newton của N3 là phiên bản trong không gian Banach. Phương pháp có [[order-of-convergence|bậc hội tụ]] $2$: gần $x^*$, số chữ số đúng tăng khoảng gấp đôi sau mỗi bước.

Với $f(x) = x - \log x$, bước là $x_{k+1} = x_k - (1 - 1/x_k) x_k^2 = 2 x_k - x_k^2$. Vậy
$$ 1 - x_{k+1} = (1 - x_k)^2 $$
một cách chính xác. Từ $x_0 = 0.5$ các điểm lặp là $0.75$, $0.9375$, $0.99609375$, $0.9999847412109375$, và sai số $1 - x_k$ là $0.5^{2^k}$ (`TestXMinusLog`). @fig:qnwt-quadratic vẽ sai số này.

::: figure fig:qnwt-quadratic {fig=c4-qnwt-quadratic width=0.8}
Sai số $1 - x_k$ trên thang lôgarit với $f(x) = x - \log x$ từ $x_0 = 0.5$. Với phương pháp Newton, $\log_{10} (1 - x_k)$ là $-0.6$, $-1.2$, $-2.4$, $-4.8$, $-9.6$ tại $k = 1, \dots, 5$. Phương pháp hạ gradient với bước $\frac14 = 1/L$, trong đó $L = 4$ chặn $f''$ trên $[0.5, \infty)$, nhân sai số với một hệ số gần $\frac34$ mỗi bước và vẫn ở mức $0.0076$ tại $k = 12$.
:::

Định lý này thận trọng. Ở đây $\mu = f''(1) = 1$ và $L = \max \lvert f''' \rvert = 2/(1 - r)^3$ trên $[1 - r, 1 + r]$, nên $r = \mu/(2L)$ cho $r \approx 0.152$. Nhưng công thức chính xác cho thấy sự hội tụ từ mọi $x_0 \in (0, 2)$.

## Các thất bại ở xa điểm cực tiểu

Ở xa $x^*$, mô hình có thể là một chỉ dẫn kém, theo ba cách. Thứ nhất, nếu ma trận Hesse không xác định dương thì nghiệm của @eq:qnwt-newton-system có thể là một điểm cực đại hoặc một [[saddle-point|điểm yên ngựa]] của mô hình. @sec:qnwt-modified đưa ra một ví dụ và sửa ma trận Hesse.

Thứ hai, phương pháp có thể phân kỳ ngay cả khi $f$ lồi ngặt. Với $f(x) = \sqrt{1 + x^2}$, ánh xạ Newton là $x \mapsto -x^3$, nên từ $\lvert x_0 \rvert > 1$ các điểm lặp tăng không bị chặn (@exr:qnwt-sqrt-diverge). Ở xa $0$, mô hình là một cái bát phẳng có đáy ở rất xa.

Thứ ba, một bước có thể làm tăng $f$ ngay cả khi mọi ma trận Hesse trên đường đi đều xác định dương. Phương pháp Newton thuần trên hàm Rosenbrock từ $(-1.2, 1)$ cho các giá trị
$$ 24.2, \; 4.73, \; 1411.8, \; 0.056, \; 0.313, \; 1.85 \cdot 10^{-11}, \; 3.4 \cdot 10^{-20} . $$
Bước thứ hai nhảy từ $x_1 = (-1.175, 1.381)$ ra khỏi thung lũng tới $x_2 = (0.763, -3.175)$. Sau đó phương pháp hồi phục nhờ may mắn, và $x_6$ nằm cách $(1, 1)$ không quá $10^{-8}$ (`TestPureRosenbrock`). Một phép tìm kiếm theo đường trên các giá trị của $f$ ngăn cú nhảy này, và @sec:qnwt-damped thêm một phép như vậy.

## Chi phí của một bước

Một bước Newton cần gradient, $n(n + 1)/2$ phần tử khác nhau của ma trận Hesse, và nghiệm của @eq:qnwt-newton-system. [[cholesky-factorization|Phân tích Cholesky]] $\nabla^2 f(x_k) = L_k L_k^{\mathsf T}$ (@def:cholesky-factorization) giải hệ với khoảng $n^3/3$ phép toán và hai lần giải hệ tam giác. Phép phân tích này cũng kiểm tra giả thiết: nó thất bại đúng khi ma trận không xác định dương. Hàm `Pure` trong `examples/C4/newton/` dùng nó. Với $n$ lớn, chi phí này quá cao, và các phương pháp tựa Newton của @sec:qnwt-bfgs giảm nó xuống bậc $n^2$ mỗi bước.

::: check chk:qnwt-newton
Cho $f(x, y) = x^4 + y^2$. Tính bước Newton từ $(1, 1)$ và các điểm lặp $x_k$. Chứng tỏ rằng chúng hội tụ về điểm cực tiểu $0$ chỉ một cách tuyến tính, và nêu giả thiết của @thm:qnwt-local-quadratic không được thỏa mãn.
:::
