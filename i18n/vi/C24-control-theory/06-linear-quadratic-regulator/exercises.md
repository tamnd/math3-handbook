---
title: Bài tập
source: content/C24-control-theory/06-linear-quadratic-regulator/exercises.md
source_hash: "72396ac9"
translator: agent
reviewed_by: ""
---

Trong các bài tập ở thời gian liên tục, các điều khiển là các hàm trong $L^2([0, T], \mathbb{R}^m)$ với một thời hạn $T$, như trong @sec:lqrg-finite, và các hàm trong $L^2_{\mathrm{loc}}([0, \infty), \mathbb{R}^m)$ với khoảng $[0, \infty)$, như trong @sec:lqrg-infinite.

::: exercise exr:lqrg-scalar-horizon {level=1}
Cho $x' = x + u$ với $q = 3$, $r = 1$ và $S = 0$ trên $[0, T]$. Với $\tau = T - t$, chỉ ra rằng nghiệm của @eq:lqrg-riccati là $p = 3 (1 - e^{-4\tau}) / (1 + 3 e^{-4\tau})$. Tìm luật điều khiển tối ưu và giới hạn của nó khi $T \to \infty$.
:::

::: exercise exr:lqrg-price-of-law {level=1}
Với bộ tích phân kép và $\rho = 1$, dùng @lem:lqrg-lyapunov để tìm chi phí của luật điều khiển $u = -x_1 - 2 x_2$ từ mỗi điểm xuất phát. So sánh chi phí đó từ $x(0) = (1, 0)$ với chi phí nhỏ nhất $\sqrt2$.
:::

::: exercise exr:lqrg-integrator {level=1}
Cho $x' = u$ với $q = 4$ và $r = 1$ trên $[0, \infty)$. Tìm $p$, độ lợi tối ưu và vòng kín.
:::

::: exercise exr:lqrg-fibonacci {level=1}
Cho $x_{k+1} = x_k + u_k$ với $q = r = 1$. Chỉ ra rằng $\mathcal{F}(p) = (1 + 2p)/(1 + p)$. Tính $\mathcal{F}^k(0)$ với $k = 1, \dots, 4$, rồi tìm giới hạn của chúng, độ lợi tối ưu và vòng kín.
:::

::: exercise exr:lqrg-monotone {level=2}
Cho dữ liệu là hằng và $S = 0$. Cho $P$ là nghiệm của @eq:lqrg-riccati trên $[0, T]$, đặt $F(t) = A - G P(t)$ với $G = B R^{-1} B^{\mathsf T}$, và cho $\Psi$ là nghiệm của $\Psi'(t) = -\Psi(t) F(t)$ với $\Psi(T) = I$. Chỉ ra rằng $W = P'$ là nghiệm của $-W' = F^{\mathsf T} W + W F$ với $W(T) = -Q$, và rằng $P'(t) = -\Psi(t)^{\mathsf T} Q \Psi(t)$. Suy ra $P(t) \succeq P(t')$ với $t \le t'$. Chỉ ra thêm rằng $\Psi(t) x(t) = x(T)$ với mỗi nghiệm của $x' = F x$.
:::

::: exercise exr:lqrg-jordan {level=2}
Cho $H \in \mathbb{R}^{2n \times 2n}$ là một ma trận Hamilton. Theo @prop:lqrg-pairs, $H$ đồng dạng với $-H^{\mathsf T}$. Chỉ ra rằng với mỗi trị riêng $\lambda$ và mỗi $j \ge 1$, số khối cỡ $j$ của $\lambda$ trong dạng Jordan của $H$ bằng số khối cỡ $j$ của $-\lambda$.
:::

::: exercise exr:lqrg-cross-term {level=2}
Cho $(A, B)$ ổn định hóa được, và cho chi phí là $\int_0^\infty (x^{\mathsf T} Q x + 2 x^{\mathsf T} N u + u^{\mathsf T} R u) \, dt$, trong đó $R \succ 0$ và ma trận có các khối $Q$, $N$, $N^{\mathsf T}$, $R$ là nửa xác định dương. Đặt $u = v - R^{-1} N^{\mathsf T} x$. Chỉ ra rằng phép đặt này cho một bài toán của @sec:lqrg-infinite theo $v$, rồi viết phương trình Riccati và luật điều khiển tối ưu cho $u$.
:::

::: exercise exr:lqrg-tracking {level=2}
Cho $x' = x + u$, và cho giá trị đích là hằng số $r = 2$. Tìm điều khiển hằng $u_r$ giữ $x = 2$. Chỉ ra rằng chi phí $\int_0^\infty ((x - 2)^2 + u^2) \, dt$ là vô hạn với mỗi điều khiển có $x(t) \to 2$. Tìm luật điều khiển làm cực tiểu $\int_0^\infty ((x - 2)^2 + (u - u_r)^2) \, dt$.
:::

::: exercise exr:lqrg-free-mode {level=2}
Cho $A = \operatorname{diag}(1, -1)$, $B = I_2$, $R = I_2$ và $Q = \operatorname{diag}(0, 1)$. Tìm mọi nghiệm đối xứng của @eq:lqrg-are. @thm:lqrg-infinite cho nghiệm nào, và nghiệm nào là nghiệm ổn định hóa? Điều kiện nào của @thm:lqrg-detectable không thỏa mãn?
:::

::: exercise exr:lqrg-half {level=2}
Cho $(A, B)$ ổn định hóa được, $Q \succ 0$ và $K$ là độ lợi tối ưu. Chỉ ra rằng $A + \frac12 B K$ là ma trận Hurwitz. Kiểm tra điều này trên ví dụ của @ex:lqrg-margin-sharp với $q > 0$, và tìm độ dự trữ biên độ ở đó.
:::

::: exercise exr:lqrg-compute {level=2 compute=true}
Dùng gói Go của chương này.

1. Chạy phương pháp Kleinman cho cây chổi của @ex:lqrg-broom với $\rho = 1$, xuất phát từ các độ lợi của @ex:stbz-cart-gains cho các nghiệm $-1, -1, -2, -2$. In chuẩn Frobenius của $P_i - P$ với $i = 0, \dots, 5$, và kiểm tra rằng số chữ số đúng tăng gấp đôi.
2. Với @ex:lqrg-descent-scalar, chạy phương pháp hạ gradient từ $k_0 = -2.5$ với các độ dài bước $\eta = 0.001, 0.002, \dots$. Tìm độ dài bước đầu tiên trên lưới này mà với nó một phần tử lặp $k_j$ rời khỏi $\mathcal{S}$. Với $\eta = 0.05$, so sánh tỉ số của hai sai số gần $k^*$ với $1/(1 - \eta C''(k^*))^2$.
:::

::: exercise exr:lqrg-one-step {level=2}
Cho $x_{k+1} = 2 x_k + u_k$ với $q = r = 1$, thời hạn $N = 1$ và chi phí cuối $s x_1^2$ với $s \ge 0$. Cực tiểu hóa trực tiếp $x_0^2 + u_0^2 + s x_1^2$, và kiểm tra kết quả bằng @prop:lqrg-discrete-finite. Điều gì xảy ra khi $s \to \infty$?
:::

::: exercise exr:lqrg-largest {level=3}
Cho $P$ là một nghiệm ổn định hóa của @eq:lqrg-are và $X$ là một nghiệm đối xứng bất kỳ. Đặt $D = P - X$ và $A_P = A - G P$. Chỉ ra rằng $A_P^{\mathsf T} D + D A_P = -D G D$, và suy ra $X \preceq P$. Vậy nghiệm ổn định hóa là nghiệm đối xứng lớn nhất. Kiểm tra điều này trên @exr:lqrg-free-mode.
:::

::: exercise exr:lqrg-discount {level=3}
Cho $(A, B)$ ổn định hóa được và $\delta > 0$, và cho chi phí là $\int_0^\infty e^{-\delta t} (x^{\mathsf T} Q x + u^{\mathsf T} R u) \, dt$. Đặt $z = e^{-\delta t/2} x$ và $v = e^{-\delta t/2} u$. Chỉ ra rằng bài toán trở thành bài toán của @sec:lqrg-infinite với $A - \frac{\delta}{2} I$ thay cho $A$. Với $x' = x + u$ và $q = r = 1$, tìm luật điều khiển tối ưu, và tìm các số $\delta$ mà với chúng $u = 0$ có chi phí hữu hạn.
:::

::: exercise exr:lqrg-sdp {level=3}
Cho $(A, B)$ ổn định hóa được và $(Q, A)$ phát hiện được, và cho $P$ là nghiệm của @thm:lqrg-infinite.

1. Cho $R \succ 0$, và cho $M$ đối xứng. Chỉ ra rằng ma trận khối có các khối $M$, $N$, $N^{\mathsf T}$, $R$ là nửa xác định dương khi và chỉ khi $M - N R^{-1} N^{\mathsf T} \succeq 0$.
2. Cho $X$ đối xứng sao cho ma trận khối $\begin{bmatrix} A^{\mathsf T} X + X A + Q & X B \\ B^{\mathsf T} X & R \end{bmatrix}$ là nửa xác định dương. Chỉ ra rằng $X \preceq P$.
3. Suy ra $P$ là nghiệm của bài toán quy hoạch nửa xác định: cực đại hóa $\operatorname{tr} X$ trên các $X$ này.
:::

::: exercise exr:lqrg-convex-gains {level=3}
Cho $(A, b)$ điều khiển được với một đầu vào.

1. Với $n = 2$, chỉ ra rằng tập các độ lợi $K$ mà $A + bK$ là ma trận Hurwitz là tập lồi. Gợi ý: @thm:stbz-ackermann làm cho các hệ số của đa thức đặc trưng là các hàm afin của $K$.
2. Với $n = 3$, dùng các đa thức $s^3 + s^2 + s + 0.99$ và $s^3 + 3 s^2 + 3 s + 8.9$ để chỉ ra rằng tập này không nhất thiết lồi.
:::

::: exercise exr:lqrg-lean-square {level=2 lean=true}
Trong Lean với Mathlib, chứng minh phép đưa về bình phương đủ cho một biến trạng thái: nếu $r \ne 0$ và $2ap - p^2 b^2 / r + q = 0$ thì $q x^2 + r u^2 + 2 p x (a x + b u) = r (u + b p x / r)^2$ với mọi số thực $x$ và $u$. Đây là đồng nhất thức nằm sau @eq:lqrg-square-are với $n = 1$. Dùng `field_simp`, `ring` và `linear_combination`.
:::

## Thảo luận

- Chi phí cân bằng giữa vị trí và lực chỉ bằng một số $\rho$. Bạn sẽ chọn $\rho$ thế nào cho một chiếc xe thật, và bạn sẽ đo gì trước tiên?
- Luật điều khiển tối ưu cho một thời hạn vô hạn chịu được mọi hệ số nhân độ lợi lớn hơn $\frac12$. Những sai số nào của một hệ thật không thuộc loại này?
- Phương pháp hạ gradient tìm được độ lợi mà không cần mô hình, nhưng mỗi bước cần các lần chạy của hệ. Khi nào thì tốt hơn nếu ta nhận dạng $A$ và $B$ trước rồi giải phương trình Riccati?
