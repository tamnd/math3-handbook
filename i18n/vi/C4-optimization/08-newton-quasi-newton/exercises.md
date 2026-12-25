---
title: "Bài tập"
source: content/C4-optimization/08-newton-quasi-newton/exercises.md
source_hash: "6e3e9401"
translator: agent
reviewed_by: ""
---

::: exercise exr:qnwt-one-step {level=1}
Cho $f(x) = x^4 - 3x$. Thực hiện một bước Newton từ $x_0 = 1$, và so sánh $x_1$ với điểm cực tiểu $x^* = (3/4)^{1/3}$. Có $f(x_1) < f(x_0)$ không? Điều gì hỏng khi xuất phát từ $x_0 = 0$? Theo dõi các điểm lặp đầu tiên từ $x_0 = -1$.
:::

::: exercise exr:qnwt-quadratic-one-step {level=1}
Cho $f(x) = \frac12 x^{\mathsf T} A x - b^{\mathsf T} x$ với $A$ đối xứng xác định dương. Chứng minh rằng một bước Newton từ một $x_0$ bất kỳ rơi đúng vào $x^* = A^{-1} b$. Vì sao điều này không mâu thuẫn với các cận dưới của Chương 7?
:::

::: exercise exr:qnwt-decrement-quadratic {level=1}
Với $f$ của @exr:qnwt-quadratic-one-step, chứng minh rằng độ giảm Newton là $\lambda(x) = \lVert Ax - b \rVert_{A^{-1}}$, trong đó $\lVert v \rVert_{A^{-1}}^2 = v^{\mathsf T} A^{-1} v$, và rằng $\lambda(x)^2/2 = f(x) - f^*$.
:::

::: exercise exr:qnwt-sqrt-diverge {level=2}
Cho $f(x) = \sqrt{1 + x^2}$. Chứng minh rằng phương pháp Newton cho $x_{k+1} = -x_k^3$. Với những $x_0$ nào thì nó hội tụ, phân kỳ, hay đi theo chu trình? Bậc hội tụ là bao nhiêu? Phương pháp Newton tắt dần của @alg:qnwt-damped-newton với $\alpha = 1/4$ và $\beta = 1/2$ làm gì khi xuất phát từ $x_0 = 2$?
:::

::: exercise exr:qnwt-bfgs-positive-b {level=2}
Cho $B_k$ đối xứng xác định dương và $s_k^{\mathsf T} y_k > 0$. Chứng minh từ @eq:qnwt-bfgs-b, không dùng dạng nghịch đảo, rằng $B_{k+1}$ xác định dương. Dùng bất đẳng thức Cauchy-Schwarz cho tích trong $u^{\mathsf T} B_k v$. Chứng minh thêm rằng $s_k^{\mathsf T} y_k > 0$ là cần thiết cho mọi $B_{k+1}$ xác định dương với $B_{k+1} s_k = y_k$.
:::

::: exercise exr:qnwt-secant-one-dim {level=2}
Trong một biến, chứng minh rằng một phương pháp tựa Newton với các bước đơn vị và phương trình cát tuyến @eq:qnwt-secant chính là phương pháp cát tuyến (@def:nle-secant) áp dụng cho $f'$. Với những điều kiện nào trên $f$ thì @thm:nle-secant-order cho bậc $(1 + \sqrt5)/2$?
:::

::: exercise exr:qnwt-sr1 {level=2}
Cập nhật đối xứng hạng một là $B_{k+1} = B_k + \dfrac{v v^{\mathsf T}}{v^{\mathsf T} s_k}$ với $v = y_k - B_k s_k$ và $v^{\mathsf T} s_k \ne 0$.

1. Chứng minh rằng nó thỏa mãn phương trình cát tuyến @eq:qnwt-secant.
2. Chứng minh rằng nó là cập nhật duy nhất dạng $B_k + c\, u u^{\mathsf T}$ thỏa mãn phương trình đó.
3. Tìm một ví dụ một biến với $b_k > 0$ và $s_k y_k > 0$ cho $b_{k+1} = y_k/s_k$, và một ví dụ hai biến với $B_k = I$ và $s_k^{\mathsf T} y_k > 0$ trong đó $B_{k+1}$ không xác định dương.
:::

::: exercise exr:qnwt-gn-exp {level=2}
Với mô hình $x_1 e^{x_2 t}$ của @sec:qnwt-gauss-newton, viết $J(x)$. Chứng minh rằng bước Gauss-Newton từ $(1, 0)$ khớp đường hồi quy của các $y_i$ theo các $t_i$. Với dữ liệu của `TestExpFit`, tìm $J^{\mathsf T} J$, $J^{\mathsf T} r$ và $x_1$. Từ $(1, -1)$, vì sao mô hình tuyến tính dự đoán dữ liệu kém đến vậy?
:::

::: exercise exr:qnwt-affine-decrement {level=2}
Cho $g(y) = f(Ay + b)$ với $A$ khả nghịch, như trong @prop:qnwt-affine-invariance, và cho $x = Ay + b$.

1. Chứng minh rằng độ giảm Newton là bất biến: $\lambda_g(y) = \lambda_f(x)$.
2. Chứng minh rằng phép tìm kiếm theo đường của @alg:qnwt-damped-newton chọn cùng một bước $t$ cho $g$ tại $y$ như cho $f$ tại $x$, nên phương pháp Newton tắt dần cũng bất biến afin.
3. Phép thử dừng $\lVert \nabla f(x) \rVert \le \varepsilon$ có bất biến không? Với những $A$ nào thì $\lVert \nabla g(y) \rVert = \lVert \nabla f(x) \rVert$ với mọi $f$?
:::

::: exercise exr:qnwt-local-quadratic-proof {level=3}
Chứng minh @thm:qnwt-local-quadratic.
:::

::: exercise exr:qnwt-damped-proof {level=3}
Chứng minh @thm:qnwt-damped.
:::

::: exercise exr:qnwt-wolfe-exists-proof {level=3}
Chứng minh @thm:qnwt-wolfe-exists.
:::

::: exercise exr:qnwt-two-loop-proof {level=3}
Chứng minh @prop:qnwt-two-loop.
:::

::: exercise exr:qnwt-four-papers {level=4 source=broyden1970}
Năm 1970 C. Broyden, R. Fletcher, D. Goldfarb và D. Shanno mỗi người công bố cập nhật @eq:qnwt-bfgs-h [@broyden1970; @fletcher1970; @goldfarb1970; @shanno1970].

1. Goldfarb suy ra nó bằng một lập luận biến phân. Phát biểu bài toán thay đổi ít nhất có nghiệm là $H_{k+1}$, và kiểm tra rằng @eq:qnwt-bfgs-h thỏa mãn $H_{k+1} y_k = s_k$.
2. Broyden và Fletcher nghiên cứu các họ cập nhật hạng hai. Chứng minh rằng $\phi B^{\mathrm{DFP}} + (1 - \phi) B^{\mathrm{BFGS}}$ thỏa mãn phương trình cát tuyến với mỗi $\phi$, trong đó
$$ B^{\mathrm{DFP}} = (I - \sigma_k y_k s_k^{\mathsf T}) B_k (I - \sigma_k s_k y_k^{\mathsf T}) + \sigma_k y_k y_k^{\mathsf T} , \qquad \sigma_k = \frac{1}{y_k^{\mathsf T} s_k} , $$
là cập nhật của Davidon, Fletcher và Powell. Giá trị nào của $\phi$ cho mỗi cập nhật trong hai cập nhật?
3. Shanno chọn cập nhật theo số điều kiện của các ma trận. Vì sao một $H_k$ có số điều kiện tốt là điều mong muốn?
:::

::: exercise exr:qnwt-levenberg {level=4 source=levenberg1944}
K. Levenberg [@levenberg1944] làm tắt dần bước Gauss-Newton, và D. Marquardt [@marquardt1963] đưa ra một quy tắc để thay đổi độ tắt dần.

1. Chứng minh rằng $\lVert J d(\lambda) + r \rVert$ tăng theo $\lambda$ với bước @eq:qnwt-lm.
2. Chứng minh rằng góc giữa $d(\lambda)$ và $-\nabla f$ giảm từ góc của bước Gauss-Newton về $0$ khi $\lambda$ tăng.
3. Marquardt thay $I$ bởi $D = \operatorname{diag}(J^{\mathsf T} J)$. Chứng minh rằng bước với $D$ không thay đổi khi các biến được co giãn, $x = S z$ với $S$ chéo và khả nghịch.
:::

::: exercise exr:qnwt-rosenbrock-counts {level=2 compute=true}
Trên hàm Rosenbrock @eq:kkt-rosenbrock xuất phát từ $(-1.2, 1)$, đếm số bước cần để đạt $\lVert \nabla f \rVert < 10^{-8}$ bằng:

1. phương pháp hạ gradient với tìm kiếm quay lui (@alg:gdes-backtracking) với $t_0 = 1$, $\beta = 1/2$ và $c = 10^{-4}$;
2. BFGS (@alg:qnwt-bfgs) với các hằng số Wolfe $c_1 = 10^{-4}$ và $c_2 = 0.9$;
3. phương pháp Newton tắt dần (@alg:qnwt-damped-newton) với $\alpha = 10^{-4}$ và $\beta = 1/2$;
4. phương pháp vùng tin cậy (@alg:qnwt-trust-region) với $\Delta_0 = 1$, $\Delta_{\max} = 10$ và $\eta = 0.1$.

Đếm thêm số lần tính giá trị của $f$ cho BFGS và phương pháp Newton tắt dần. Phương pháp nào nhanh nhất về thời gian trên máy của bạn, và vì sao câu trả lời có thể khác thứ tự của số bước?
:::

::: exercise exr:qnwt-lbfgs-memory {level=2 compute=true}
Chạy L-BFGS (@alg:qnwt-lbfgs) với bộ nhớ $m = 3$, $10$ và $30$ trên bài toán hồi quy logistic của @sec:qnwt-lbfgs, từ $w = 0$ đến $\lVert \nabla f \rVert < 10^{-6}$. Bài toán có $N = 2000$ mẫu, $10\,000$ đặc trưng với $20$ phần tử khác không trên mỗi mẫu, và $\lambda = 10^{-3}$. Ghi lại số bước, số lần tính giá trị của $f$ và thời gian. So sánh với phương pháp hạ gradient với tìm kiếm quay lui, và giải thích vì sao một bộ nhớ lớn hơn tiết kiệm số bước nhưng không phải lúc nào cũng tiết kiệm thời gian.
:::

::: exercise exr:qnwt-lean-newton-linear {level=2 lean=true}
Với $f(x) = ax - b$ và $a \ne 0$, một bước Newton cho phương trình $f(x) = 0$ rơi đúng vào nghiệm $b/a$ từ mọi $x$. Chứng minh điều đó trong Lean với `field_simp` và `ring`.
```lean
import Mathlib
theorem qnwt_newton_linear (a b x : ℝ) (ha : a ≠ 0) :
    x - (a * x - b) / a = b / a := by
  sorry
```
:::

::: lean exr:qnwt-lean-newton-linear
:::
