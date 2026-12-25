---
title: "Bài tập"
source: content/C4-optimization/09-interior-point/exercises.md
source_hash: "07cdcb73"
translator: agent
reviewed_by: ""
---

::: exercise exr:ipm-penalty-numbers {level=1}
Cực tiểu hóa $x^2$ với ràng buộc $x = 1$ bằng hàm phạt bậc hai @eq:ipm-penalty. Tìm điểm cực tiểu $x_\rho$ của $P_\rho$ và giá trị của nó với $\rho = 1$ và $\rho = 100$. Chứng minh rằng $\rho \, h(x_\rho) \to \nu^*$. Cần $\rho$ lớn đến đâu để có $\lvert x_\rho - 1 \rvert < 10^{-6}$?
:::

::: exercise exr:ipm-central-path-interval {level=1}
Với bài toán "cực tiểu hóa $x$ trên $[0, 1]$", kiểm tra công thức của $x^*(t)$ trong @sec:ipm-barrier. Tại $t = 2$, tính $x^*(2)$ và các nhân tử $\lambda^*(2)$ của @thm:ipm-central-path-gap, và kiểm tra rằng $q(\lambda^*(2)) = x^*(2) - 1$.
:::

::: exercise exr:ipm-triangle-barrier {level=1}
Cho $T$ là tam giác $x \ge 0$, $y \ge 0$, $x + y \le 1$. Tìm tâm giải tích của $T$ và ma trận Hesse của hàm chắn của nó tại đó. Tìm các trục của elip trong @sec:ipm-self-concordance tại tâm này.
:::

::: exercise exr:ipm-penalty-multiplier-limit {level=2}
Cực tiểu hóa $x_1 + x_2$ với ràng buộc $x_1^2 + x_2^2 = 2$. Tìm nghiệm và $\nu^*$. Chứng minh rằng mọi điểm dừng của $P_\rho$ có dạng $(u, u)$ với $4 \rho u (u^2 - 1) = -1$. Với nghiệm $u$ gần $-1$, chứng minh rằng $\rho \, h = -1/(2u)$, và rằng đại lượng này dần tới $\nu^*$ khi $\rho \to \infty$.
:::

::: exercise exr:ipm-multipliers-error {level=2}
Cho $f(x) = \frac12 x^{\mathsf T} Q x$ với $Q$ xác định dương, và $h(x) = \langle a, x \rangle - 1$ với $a \ne 0$. Đặt $\beta = a^{\mathsf T} Q^{-1} a$. Chứng minh rằng $\nu^* = -1/\beta$, và rằng phương pháp nhân tử cho $\nu_{k+1} - \nu^* = (\nu_k - \nu^*)/(1 + \rho \beta)$. So sánh với ví dụ của @sec:ipm-augmented.
:::

::: exercise exr:ipm-log-self-concordant {level=2}
Chứng minh rằng $-\log x$ thỏa mãn @eq:ipm-self-concordant với dấu bằng. Chứng minh rằng $e^x$ không tự tương hợp trên $\mathbb{R}$, và rằng $x \log x - \log x$ tự tương hợp trên $(0, \infty)$.
:::

::: exercise exr:ipm-logdet-self-concordant {level=2}
Cho $X$ xác định dương và $V$ đối xứng, và cho $\mu_1, \dots, \mu_n$ là các trị riêng của $X^{-1/2} V X^{-1/2}$. Chứng minh rằng $-\log \det (X + sV) = -\log \det X - \sum_i \log (1 + s \mu_i)$. Suy ra rằng $-\log \det$ lồi và tự tương hợp trên các ma trận xác định dương.
:::

::: exercise exr:ipm-lp-path-gap {level=2}
Với bài toán "cực tiểu hóa $\langle c, x \rangle$ với ràng buộc $Ax \le b$" có các biến bù $s_i = b_i - a_i^{\mathsf T} x$, chứng minh rằng tại $x^*(t)$ vectơ $\lambda_i = 1/(t s_i)$ thỏa mãn $c + A^{\mathsf T} \lambda = 0$ và $\lambda > 0$. Chứng minh rằng vectơ này chấp nhận được cho bài toán đối ngẫu "cực đại hóa $-\langle b, \lambda \rangle$ với ràng buộc $A^{\mathsf T} \lambda + c = 0$, $\lambda \ge 0$", và rằng khe đối ngẫu là $\sum_i \lambda_i s_i = m/t$.
:::

::: exercise exr:ipm-lambda-max-dual {level=2}
Cho $A \in \mathbb{S}^n$. Viết bài toán "cực tiểu hóa $t$ với ràng buộc $tI - A \succeq 0$" dưới dạng @eq:ipm-sdp-dual, và chứng minh rằng bài toán đối ngẫu @eq:ipm-sdp của nó là "cực đại hóa $\operatorname{tr}(AX)$ với ràng buộc $\operatorname{tr} X = 1$, $X \succeq 0$". Chứng minh rằng cả hai giá trị đều bằng trị riêng lớn nhất của $A$, với $X = v v^{\mathsf T}$ cho một vectơ riêng đơn vị $v$.
:::

::: exercise exr:ipm-penalty-convergence-proof {level=3}
Chứng minh @thm:ipm-penalty-convergence. Viết $a_k = f(x_k)$ và $b_k = \frac12 \lVert h(x_k) \rVert^2$, so sánh $x_k$ và $x_{k+1}$ trong cả $P_{\rho_k}$ lẫn $P_{\rho_{k+1}}$, rồi cộng hai bất đẳng thức.
:::

::: exercise exr:ipm-central-path-gap-proof {level=3}
Chứng minh @thm:ipm-central-path-gap cho bài toán @eq:ipm-problem có thêm ràng buộc $Ax = b$, trong đó $x^*(t)$ cực tiểu hóa $t f + \varphi$ trên $\{ Ax = b \}$. Chứng minh rằng tồn tại một $\nu$ sao cho $(\lambda^*(t), \nu)$ có giá trị đối ngẫu $f(x^*(t)) - m/t$.
:::

::: exercise exr:ipm-newton-stays-near-proof {level=3}
Chứng minh @prop:ipm-newton-stays-near. Trước hết chứng minh rằng $\lVert UVe \rVert \le 2^{-3/2} \lVert u + v \rVert^2$ với các vectơ có $\langle u, v \rangle \ge 0$: chia các chỉ số theo dấu của $u_j v_j$, và dùng $u_j v_j \le \frac14 (u_j + v_j)^2$.
:::

::: exercise exr:ipm-short-step-proof {level=3}
Chứng minh @thm:ipm-short-step. Để chứng minh $x_+ > 0$ và $s_+ > 0$, viết các tích $x_j(\alpha) s_j(\alpha)$ của bước $\alpha \Delta$ với $\alpha \in [0, 1]$ như một đa thức bậc hai theo $\alpha$, và chứng minh rằng chúng luôn dương.
:::

::: exercise exr:ipm-frisch {level=4 source=frisch1955}
Năm 1955 R. Frisch đề xuất giải quy hoạch tuyến tính bằng thế vị lôgarit, tức là hàm mục tiêu cộng một bội của $\sum_i \log (b_i - a_i^{\mathsf T} x)$ [@frisch1955].

1. Với bài toán "cực đại hóa $\langle c, x \rangle$ với ràng buộc $Ax \le b$", chứng minh rằng điểm cực đại của $\langle c, x \rangle + \mu \sum_i \log (b_i - a_i^{\mathsf T} x)$ là điểm $x^*(1/\mu)$ của đường trung tâm của bài toán "cực tiểu hóa $-\langle c, x \rangle$".
2. Frisch di chuyển theo gradient của thế vị. Với bài toán "cực tiểu hóa $x$ trên $[0, 1]$", chứng minh rằng đạo hàm cấp hai của $t x + \varphi(x)$ tại $x^*(t)$ xấp xỉ $t^2$ khi $t$ lớn. Một bước gradient cần độ dài bước nào ở đó, và vì sao phương pháp Newton không cần lựa chọn như vậy?
3. Vì sao phương pháp này không thay thế được phương pháp đơn hình năm 1955, và phần nào của chương này đã gỡ bỏ trở ngại đó?
:::

::: exercise exr:ipm-fiacco-mccormick {level=4 source=fiacco1968}
A. Fiacco và G. McCormick nghiên cứu các dãy bài toán không ràng buộc trong cuốn sách năm 1968 của họ [@fiacco1968], với hàm chắn nghịch đảo $B(x) = -\sum_i 1/g_i(x)$ cũng như với lôgarit.

1. Chứng minh rằng $B$ lồi trên $\{ g_i < 0 \}$ khi mỗi $g_i$ lồi.
2. Với bài toán "cực tiểu hóa $x$ trên $[0, 1]$", cho $x_r$ cực tiểu hóa $x + r B(x)$. Chứng minh rằng $x_r \approx \sqrt r$ khi $r \to 0$, trong khi điểm cực tiểu của $x + r \varphi(x)$ xấp xỉ $r$.
3. Chứng minh rằng $r / g_i(x_r)^2$ ước lượng các nhân tử, và giải thích vì sao lôgarit cho cận tốt hơn cho khe đối ngẫu.
:::

::: exercise exr:ipm-diet-compute {level=2 compute=true}
Chạy @alg:ipm-primal-dual trên bài toán khẩu phần của Chương 5 ở dạng chuẩn từ $x = s = e$, $y = 0$. In ra ở mỗi bước $\mu$, $\lVert r_p \rVert$, $\lVert r_d \rVert$, $\sigma$, $\alpha_p$ và $\alpha_d$. Lặp lại từ $x = s = 10 e$, và với hệ số $0.9$ thay cho $0.99$ ở bước 7. Số bước thay đổi thế nào? Sau đó chạy phương pháp bước ngắn từ điểm trung tâm với $\mu = 1$, và so sánh.
:::

::: exercise exr:ipm-barrier-counts-compute {level=2 compute=true}
Lấy một quy hoạch tuyến tính ngẫu nhiên "cực tiểu hóa $\langle c, x \rangle$ với ràng buộc $Ax \le b$" với $m = 100$ bất đẳng thức theo $n = 50$ biến và một điểm chấp nhận được ngặt đã biết. Chạy phương pháp hàm chắn @alg:ipm-barrier từ $t_0 = 1$ đến khe đối ngẫu $10^{-6}$ với $\kappa = 2$, $10$, $50$ và $100$. Đếm số lần định tâm và số bước Newton, và vẽ khe đối ngẫu $m/t$ theo tổng số bước Newton. Giá trị $\kappa$ nào tốt nhất, và kết quả này so với cận của @thm:ipm-self-concordant-newton như thế nào?
:::

::: exercise exr:ipm-lean-neg-log {level=2 lean=true}
Hàm chắn của $(0, \infty)$ lồi ngặt. Chứng minh điều đó trong Lean từ tính lõm ngặt của lôgarit, `strictConcaveOn_log_Ioi`.
```lean
import Mathlib
theorem ipm_neg_log_strictConvex :
    StrictConvexOn ℝ (Set.Ioi 0) (fun x : ℝ => -Real.log x) := by
  sorry
```
:::

::: lean exr:ipm-lean-neg-log
:::
