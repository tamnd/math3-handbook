---
title: Lời giải
source: content/N4-ordinary-differential-equations/04-dependence/solutions.md
source_hash: "04389401"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:dep-gronwall
1. @thm:dep-gronwall với $\alpha = 2$ và $\beta = 3$ cho $u(t) \le 2e^{3t}$, nên $u(1) \le 2e^3 \approx 40.2$.
2. Giả thiết là $u(t) \le 0 + \int_0^t (u(s) + 1) \, ds$, nên $C = 0$, $L = 1$ và $\varepsilon = 1$, và $u(t) \le e^t - 1$.
3. $u(t) = C e^{L(t - a)}$ thỏa giả thiết với dấu bằng và bằng với chặn.
:::

::: answer chk:dep-continuous
1. Theo @eq:dep-two-starts khoảng cách không quá $10^{-6} e^6 \approx 4.0 \cdot 10^{-4}$.
2. Theo @eq:dep-continuous với các điểm xuất phát bằng nhau, không quá $10^{-3}(e^2 - 1) \approx 6.4 \cdot 10^{-3}$.
3. Gần đầu mút của khoảng cực đại, các nghiệm qua các điểm gần đó có thể dừng sớm hơn, như với $x' = x^2$. Một khoảng compact cho một ống compact, một hằng số Lipschitz trên ống đó và một thừa số hữu hạn $e^{L(t_1 - t_0)}$.
:::

::: answer chk:dep-variational
1. Ở đây $f'(x) = 2x$, nên $X' = \frac{2}{1 - t} X$ với $X(0) = 1$. Nghiệm là $X(t) = (1 - t)^{-2}$ trên $(-\infty, 1)$.
2. $X(t) = e^{(t - t_0) A}$ với ma trận hằng $A = D\mathbf{f}(\mathbf{x}^*)$.
3. Ma trận $A(t)$ chỉ phụ thuộc vào nghiệm đã biết $\mathbf{x}$, và ẩn $X$ chỉ xuất hiện qua tích $A(t)X$.
:::

::: answer chk:dep-differentiable
1. $z = \partial_\mu e^{\mu t} = t e^{\mu t}$. Ở đây $D_x f = \mu$ và $D_\mu f = x = e^{\mu t}$, và $z' = e^{\mu t} + \mu t e^{\mu t} = \mu z + x$, với $z(0) = 0$.
2. Không. Hàm $x^{1/3}$ không khả vi tại $0$, thậm chí không Lipschitz địa phương ở đó. Qua $0$ có nhiều nghiệm, nên không có dòng gần $0$.
3. Bước 1 cần một $\rho$ chung cho mọi $t \in [t_0, t_1]$ và mọi điểm của một quả cầu quanh $\mathbf{x}(t)$, và Bước 2 cần $A_k \to A$ đều theo $t$. Tính liên tục cho một $\rho$ với mỗi $t$, chứ không phải một giá trị chung cho mọi $t$.
:::

::: answer chk:dep-liouville
1. $\operatorname{tr} A = -3$, nên $\det e^{tA} = e^{-3t}$ theo @eq:dep-det-exp.
2. Độ phân kỳ là $\partial y/\partial x + \partial(x - x^3 - y)/\partial y = -1$, nên dòng không bảo toàn diện tích. Theo @prop:dep-volume ảnh của hình vuông đơn vị tại $t = 2$ có diện tích $e^{-2} \approx 0.135$.
3. Theo @eq:dep-liouville nó là hàm mũ của một số thực.
:::

::: answer chk:dep-one-step
1. Cấp là $2$. Theo @eq:dep-global-error chặn giảm theo hệ số $10^2 = 100$.
2. Chặn @eq:dep-global-error với $p = 1$, $C = 2$ và $\Lambda = 2$ là $\frac{2h}{2}(e^2 - 1) = (e^2 - 1)h \approx 6.4h$.
3. Nó so sánh các giá trị cuối của các lần chạy với $n$, $2n$ và $4n$ bước. Nếu sai số xấp xỉ $\mathbf{C}h^p$ thì hai hiệu có tỉ số $2^p$, và nghiệm chính xác triệt tiêu.
:::

::: answer chk:dep-step-control
1. Phương pháp Heun có $p = 2$, nên sai số của hai bước khoảng $3 \cdot 10^{-6}/(2^2 - 1) = 10^{-6}$.
2. Nó bị loại, vì $\mathrm{est} > \mathrm{tol}$. Hệ số là $0.9 \cdot 32^{-1/5} = 0.9/2 = 0.45$, nên bộ giải thử bước $0.45h$ từ cùng điểm đó.
3. Các bước bị giới hạn bởi tính ổn định, chứ không phải bởi độ chính xác. Với phần tuyến tính $-50y$ một bước nhân một sai số với $R(-50h)$, và $|R(-50h)| \le 1$ đòi hỏi $50h \le 3.3$, nên $h \le 0.066$.
:::

::: answer chk:dep-sensitive
1. Với $x = y = \sqrt{72}$ và $z = 27$: $x' = 10 \cdot 0 = 0$, $y' = \sqrt{72}(28 - 27) - \sqrt{72} = 0$ và $z' = 72 - \tfrac83 \cdot 27 = 0$.
2. Sai số $10^{-6} e^{0.9t}$ đạt $0.1$ khi $t = \ln(10^5)/0.9 \approx 12.8$. Với $10^{-12}$ thời gian là $\ln(10^{11})/0.9 \approx 28.1$. Thêm sáu chữ số chỉ cho thêm khoảng $15$ đơn vị thời gian.
3. Không. Dòng của phép quay là một phép quay của mặt phẳng, nên $\lVert \varphi_t(\boldsymbol{\eta}) - \varphi_t(\boldsymbol{\xi}) \rVert = \lVert \boldsymbol{\eta} - \boldsymbol{\xi} \rVert$ với mọi $t \ge 0$. Với một $\delta > 0$ cho trước, lấy $\varepsilon = \delta$: mọi $\boldsymbol{\eta}$ với $\lVert \boldsymbol{\eta} - \boldsymbol{\xi} \rVert < \varepsilon$ luôn cách $\varphi_t(\boldsymbol{\xi})$ một khoảng nhỏ hơn $\delta$, nên không có $\delta$ nào có tính chất của @def:dep-sensitive.
:::

## Bài tập

::: solution exr:dep-gronwall-2u
@thm:dep-gronwall với $\alpha = 1$ và $\beta = 2$ cho $u(t) \le e^{2t}$. Hàm $u = e^{2t}$ cho dấu bằng, vì $1 + \int_0^t 2e^{2s} \, ds = e^{2t}$. Hàm $u = 0$ thỏa giả thiết, vì $0 \le 1$. Định lý chỉ cho một chặn trên.
:::

::: solution exr:dep-variational-square
Dọc theo $x(t) = \xi/(1 - t\xi)$ phương trình biến phân là $X' = 2x(t) X = \frac{2\xi}{1 - t\xi} X$, $X(0) = 1$. Vì $\int_0^t \frac{2\xi}{1 - s\xi} \, ds = -2\log(1 - t\xi)$ nên $X(t) = (1 - t\xi)^{-2}$. Tính trực tiếp, $\partial_\xi \frac{\xi}{1 - t\xi} = \frac{(1 - t\xi) + t\xi}{(1 - t\xi)^2} = (1 - t\xi)^{-2}$, cùng một hàm, trên khoảng mà nghiệm tồn tại.
:::

::: solution exr:dep-divergence
1. $\operatorname{div} = \partial y/\partial x + \partial(-x^3)/\partial y = 0$. Dòng bảo toàn diện tích, như với mọi phương trình $x'' = g(x)$.
2. $\operatorname{div} = (1 - y) + (-1 + x) = x - y$. Nó khác $0$, nên dòng không bảo toàn diện tích: gần các điểm với $x > y$ diện tích tăng và gần các điểm với $x < y$ diện tích giảm.
3. $\operatorname{div} = -1 - 2 = -3$. Diện tích co lại theo hệ số $e^{-3t}$.
:::

::: solution exr:dep-linear-lambda
Nghiệm là $(\xi e^{-t}, \eta e^{\lambda t})$, với đạo hàm $\begin{bmatrix} e^{-t} & 0 \\ 0 & e^{\lambda t} \end{bmatrix}$ theo $(\xi, \eta)$, và đạo hàm $\mathbf{z} = (0, t\eta e^{\lambda t})$ theo $\lambda$. Trong @eq:dep-parameter-variational, $D_{\mathbf{x}} \mathbf{f} = \begin{bmatrix} -1 & 0 \\ 0 & \lambda \end{bmatrix}$ và $D_\lambda \mathbf{f} = (0, y)$. Vậy $z_1' = -z_1$, $z_1(0) = 0$ cho $z_1 = 0$, và $z_2' = \lambda z_2 + \eta e^{\lambda t}$, $z_2(0) = 0$, có nghiệm $z_2 = t\eta e^{\lambda t}$, vì $z_2' = \eta e^{\lambda t} + \lambda t \eta e^{\lambda t}$.
:::

::: solution exr:dep-initial-time
Với mỗi $s$ gần $0$, nghiệm qua $(t_0 + s, \mathbf{x}(t_0 + s; t_0, \boldsymbol{\xi}))$ là cùng một nghiệm, theo tính duy nhất:
$$ \mathbf{x}\big(t; t_0 + s, \mathbf{x}(t_0 + s; t_0, \boldsymbol{\xi})\big) = \mathbf{x}(t; t_0, \boldsymbol{\xi}) . $$
Vế phải không phụ thuộc vào $s$. Vế trái thuộc lớp $C^1$ theo $s$, theo @thm:dep-differentiable áp dụng cho hệ ôtônôm với $\tau' = 1$. Lấy đạo hàm tại $s = 0$ bằng quy tắc dây chuyền:
$$ \frac{\partial \mathbf{x}}{\partial t_0}(t; t_0, \boldsymbol{\xi}) + X(t) \, \mathbf{f}(t_0, \boldsymbol{\xi}) = \mathbf{0} , $$
vì đạo hàm của $\mathbf{x}(t_0 + s; t_0, \boldsymbol{\xi})$ theo $s$ tại $0$ là $\mathbf{f}(t_0, \boldsymbol{\xi})$, và đạo hàm theo giá trị ban đầu là $X(t)$. Với $x' = tx$ nghiệm là $\xi e^{(t^2 - t_0^2)/2}$. Đạo hàm của nó theo $t_0$ là $-t_0 \xi e^{(t^2 - t_0^2)/2}$, và $X(t) = e^{(t^2 - t_0^2)/2}$, $f(t_0, \xi) = t_0 \xi$, đúng như công thức nói.
:::

::: solution exr:dep-volume-rate
Đặt $v(t) = \operatorname{vol} \varphi_t(D)$. Theo tính chất nhóm $\varphi_{t + s}(D) = \varphi_s(\varphi_t(D))$ khi cả hai vế xác định, nên theo @prop:dep-volume áp dụng cho tập compact $\varphi_t(D)$,
$$ v(t + s) = \int_{\varphi_t(D)} \exp\Big( \int_0^s \operatorname{div} \mathbf{f}(\varphi_r(\boldsymbol{\eta})) \, dr \Big) \, d\boldsymbol{\eta} . $$
Với $|s|$ nhỏ hàm dưới dấu tích phân là $1 + s \operatorname{div} \mathbf{f}(\boldsymbol{\eta}) + R(s, \boldsymbol{\eta})$ với $|R(s, \boldsymbol{\eta})| \le \epsilon(s) |s|$, trong đó $\epsilon(s) \to 0$ đều trên tập compact $\varphi_t(D)$, nhờ tính liên tục đều của $\operatorname{div} \mathbf{f}$ và của dòng ở đó. Vậy $\big(v(t + s) - v(t)\big)/s \to \int_{\varphi_t(D)} \operatorname{div} \mathbf{f}$.
:::

::: solution exr:dep-rk4-lipschitz
Đặt $d = \lVert \mathbf{u} - \mathbf{v} \rVert$, và cho $\mathbf{s}_i$ và $\tilde{\mathbf{s}}_i$ là các hệ số góc từ $\mathbf{u}$ và $\mathbf{v}$. Khi đó $\lVert \mathbf{s}_1 - \tilde{\mathbf{s}}_1 \rVert \le Ld$, và
$$ \lVert \mathbf{s}_2 - \tilde{\mathbf{s}}_2 \rVert \le L\big(d + \tfrac12 h Ld\big) , \quad \lVert \mathbf{s}_3 - \tilde{\mathbf{s}}_3 \rVert \le Ld\big(1 + \tfrac12 hL + \tfrac14 h^2L^2\big) , \quad \lVert \mathbf{s}_4 - \tilde{\mathbf{s}}_4 \rVert \le Ld\big(1 + hL + \tfrac12 h^2L^2 + \tfrac14 h^3L^3\big) . $$
Tổng có trọng số $\tfrac16(1 \cdot \mathbf{s}_1 + 2\mathbf{s}_2 + 2\mathbf{s}_3 + \mathbf{s}_4)$ cho
$$ \tfrac16 Ld \big( 6 + 3hL + h^2L^2 + \tfrac14 h^3L^3 \big) = Ld \big( 1 + \tfrac12 hL + \tfrac16 h^2L^2 + \tfrac1{24} h^3L^3 \big) . $$
:::

::: solution exr:dep-euler-local
Nghiệm chính xác là $e^t$, nên $\tau(t, h) = e^{t + h} - e^t - he^t = e^t(e^h - 1 - h)$, xấp xỉ $\tfrac12 e^t h^2$. Phương pháp cho $y_k = (1 + h)^k$, và tại $t = 1$, $k = N = 1/h$, nên sai số là $e - (1 + h)^{1/h}$. Vì $\tfrac1h \log(1 + h) = 1 - \tfrac12 h + O(h^2)$ nên $(1 + h)^{1/h} = e \cdot e^{-h/2 + O(h^2)} = e - \tfrac12 eh + O(h^2)$. Với $h = 0.01$ sai số là $0.01347$ và $\tfrac12 eh = 0.01359$. @thm:dep-global-error với $\Lambda = 1$ và $C = \tfrac12 e^{1 + h}$ cho khoảng $\tfrac12 e(e - 1) h \approx 2.3h$, lớn hơn giá trị thật $1.36h$ chưa tới $2$ lần.
:::

::: solution exr:dep-heun-global
$\Phi(t, y, h) = \tfrac12\big(-y - (y - hy)\big) = -y(1 - \tfrac12 h)$, nên $\Lambda = 1 - \tfrac12 h \le 1$, và ta có thể lấy $\Lambda = 1$. Nghiệm chính xác là $e^{-t}$, và $\tau(t, h) = e^{-t}\big(e^{-h} - 1 + h - \tfrac12 h^2\big)$. Theo định lý Taylor $|e^{-h} - 1 + h - \tfrac12 h^2| \le \tfrac16 h^3$, nên $|\tau| \le \tfrac16 h^3$, với $p = 2$ và $C = \tfrac16$. Chặn tại $t = 1$ là $\tfrac{h^2}{6}(e - 1) \approx 2.9 \cdot 10^{-3}$ với $h = 0.1$. Phương pháp cho $y_{10} = 0.905^{10} = 0.368541$, và $e^{-1} = 0.367879$, nên sai số thật là $6.6 \cdot 10^{-4}$, khoảng một phần tư của chặn.
:::

::: solution exr:dep-damped
Hệ $x' = v$, $v' = -kx - cv$ có ma trận $\begin{bmatrix} 0 & 1 \\ -k & -c \end{bmatrix}$ với vết $-c$. Theo @eq:dep-det-exp, $\det D\varphi_t = e^{-ct}$. Đĩa có diện tích $e^{-0.5 \cdot 4} = e^{-2} \approx 0.135$ tại $t = 4$, với mọi $k$. Độ cứng $k$ thay đổi hình dạng của ảnh nhưng không thay đổi diện tích của nó.
:::

::: solution exr:dep-second-variation
Theo @cor:dep-ck, $x$ thuộc lớp $C^2$ theo $(t, \xi)$, và các đạo hàm riêng hỗn hợp giao hoán. Lấy đạo hàm $X' = f'(x) X$ theo $\xi$: $Y' = f''(x) X \cdot X + f'(x) Y$. Giá trị ban đầu $X(0; \xi) = 1$ không phụ thuộc vào $\xi$, nên $Y(0) = 0$. Với $f(x) = x^2$, $Y = \partial_\xi (1 - t\xi)^{-2} = 2t(1 - t\xi)^{-3}$. Đạo hàm của nó theo $t$ là $\frac{2 + 4t\xi}{(1 - t\xi)^4}$, và $2xY + 2X^2 = \frac{4t\xi}{(1 - t\xi)^4} + \frac{2}{(1 - t\xi)^4}$, cùng một biểu thức.
:::

::: solution exr:dep-order-compute
Phép thử `TestOrderRoot` của gói `rk` thực hiện cả hai phép tính. Với con lắc, $n = 50, 100, 200, 400$ cho các cấp đo được $3.873$, $3.944$, $3.973$ và $3.987$, dần tới $4$. Với $y' = \sqrt{t}$ mọi $n$ đều cho $1.500$. Trường không khả vi tại $t = 0$, nên điều kiện cấp của @def:dep-order không thỏa. Ở bước đầu tiên số gia chính xác là $\tfrac23 h^{3/2}$, còn phương pháp cho $\tfrac16 h \big(0 + 4\sqrt{h/2} + \sqrt{h}\big) \approx 0.638\, h^{3/2}$. Vậy riêng bước đầu tiên đã gây ra một sai số khoảng $0.029\, h^{3/2}$, và sai số toàn cục có cấp $h^{3/2}$.
:::

::: solution exr:dep-lean
Khẳng định thứ nhất là chặn của Mathlib với $\delta = 1$, $K = 2$ và $\varepsilon = 0$; `gronwallBound_ε0` tính chặn ra $e^{2x}$. Khẳng định thứ hai áp dụng `discrete_gronwall` với các dãy hằng $c_k = h$ và $b_k = C$. Tệp đã được kiểm tra với Mathlib.

```lean
open Set Real
theorem dep_gronwall (f f' : ℝ → ℝ) (b : ℝ)
    (hf : ContinuousOn f (Icc 0 b))
    (hf' : ∀ x ∈ Ico 0 b, HasDerivWithinAt f (f' x) (Ici x) x)
    (h0 : ‖f 0‖ ≤ 1) (hb : ∀ x ∈ Ico 0 b, ‖f' x‖ ≤ 2 * ‖f x‖) :
    ∀ x ∈ Icc 0 b, ‖f x‖ ≤ exp (2 * x) := by
  intro x hx
  have h := norm_le_gronwallBound_of_norm_deriv_right_le (δ := 1) (K := 2) (ε := 0)
    hf hf' h0 (fun y hy => by simpa using hb y hy) x hx
  simpa [gronwallBound_ε0] using h

theorem dep_discrete (u : ℕ → ℝ) (h C : ℝ) (hh : 0 ≤ h) (hC : 0 ≤ C) (u0 : u 0 = 0)
    (hu : ∀ n, u (n + 1) ≤ (1 + h) * u n + C) (n : ℕ) :
    u n ≤ n * C * exp (n * h) := by
  have := discrete_gronwall (u := u) (c := fun _ => h) (b := fun _ => C) (n₀ := 0)
    (by simp [u0]) (fun k _ => hu k) (fun _ _ => hh) (fun _ _ => hC) (Nat.zero_le n)
  simpa [u0, Finset.sum_const, Nat.card_Ico, nsmul_eq_mul] using this
```
:::

::: solution exr:dep-gronwall-zero
@thm:dep-gronwall với $\alpha = 0$ cho $u \le 0$, nên $u = 0$. Về tính duy nhất, cho $\mathbf{x}$ và $\mathbf{y}$ là nghiệm của cùng một bài toán trên $[t_0, t_1]$. Các đồ thị của chúng tạo thành một tập con compact của $U$, và @lem:exu-compact-lipschitz cho một hằng số $L$ trên đó. Các phương trình tích phân cho $\lVert \mathbf{x}(t) - \mathbf{y}(t) \rVert \le \int_{t_0}^t L \lVert \mathbf{x}(s) - \mathbf{y}(s) \rVert \, ds$, nên $\mathbf{x} = \mathbf{y}$ trên $[t_0, t_1]$. Khoảng bên trái được xử lý như vậy sau khi đảo chiều thời gian.
:::

::: solution exr:dep-abel
Hệ cho $(y, y')$ có ma trận $A(t) = \begin{bmatrix} 0 & 1 \\ -q & -p \end{bmatrix}$, với $\operatorname{tr} A = -p$. Ma trận $X = \begin{bmatrix} y_1 & y_2 \\ y_1' & y_2' \end{bmatrix}$ là nghiệm của $X' = AX$, và $\det X = w$. @lem:dep-det cho $w(t) = w(t_0) \exp\big(-\int_{t_0}^t p\big)$. Hàm mũ không bao giờ bằng $0$, nên $w$ triệt tiêu tại một điểm khi và chỉ khi $w(t_0) = 0$, và khi đó nó triệt tiêu ở mọi nơi.
:::

::: solution exr:dep-variable-steps
Như trong chứng minh của @thm:dep-global-error, $e_{k+1} \le (1 + h_k \Lambda) e_k + C h_k^{p+1} \le (1 + h_k\Lambda) e_k + C h^p h_k$. Ta khẳng định $e_k \le (Ch^p/\Lambda)(e^{\Lambda(t_k - t_0)} - 1)$. Điều này đúng với $k = 0$. Nếu nó đúng với $k$ thì
$$ e_{k+1} \le \frac{Ch^p}{\Lambda} \Big( (1 + h_k\Lambda)\big(e^{\Lambda(t_k - t_0)} - 1\big) + h_k \Lambda \Big) = \frac{Ch^p}{\Lambda} \Big( (1 + h_k\Lambda) e^{\Lambda(t_k - t_0)} - 1 \Big) , $$
và $1 + h_k \Lambda \le e^{h_k \Lambda}$ cho khẳng định với $k + 1$. Một bộ giải thích nghi chọn các bước thay đổi, và chặn chỉ phụ thuộc vào bước lớn nhất.
:::

::: solution exr:dep-gronwall-paper
Với $M > 0$, @cor:dep-gronwall-affine với $C = 0$, $L = M$ và $\varepsilon = A$ cho
$$ z(x) \le \frac{A}{M}\big(e^{M(x - x_0)} - 1\big) . $$
Vì $e^{s} - 1 = \int_0^s e^r \, dr \le s e^s$ với $s \ge 0$, biểu thức này không quá $A (x - x_0) e^{M(x - x_0)} \le A h e^{Mh}$, đó là bổ đề. Với $M = 0$ giả thiết cho trực tiếp $z(x) \le A(x - x_0) \le Ah$. Chặn của hệ quả tốt hơn, với hệ số $(1 - e^{-Mh})/(Mh) < 1$ tại $x = x_0 + h$.

Với một tham số, đặt $\mathbf{q} = (\mathbf{x}(t; \mu + \Delta\mu) - \mathbf{x}(t; \mu))/\Delta\mu$, và cho $\mathbf{z}$ là nghiệm của @eq:dep-parameter-variational. Các phương trình tích phân của chúng khác nhau một số hạng nhỏ khi $\Delta\mu$ nhỏ, như trong Bước 1 của chứng minh @thm:dep-differentiable. Vậy $z = \lVert \mathbf{q} - \mathbf{z} \rVert$ thỏa giả thiết của bổ đề với một $A$ nhỏ, và bổ đề làm cho nó nhỏ trên cả khoảng. Vậy đạo hàm theo tham số tồn tại và là nghiệm của phương trình biến phân.
:::

::: solution exr:dep-order-three
Với $b = (\tfrac14, 0, \tfrac34)$ và $c = (0, \tfrac13, \tfrac23)$: $\sum b_i = 1$, $\sum b_i c_i = \tfrac34 \cdot \tfrac23 = \tfrac12$, $\sum b_i c_i^2 = \tfrac34 \cdot \tfrac49 = \tfrac13$, và $\sum b_i a_{ij} c_j = b_3 a_{32} c_2 = \tfrac34 \cdot \tfrac23 \cdot \tfrac13 = \tfrac16$. Đây là bốn điều kiện cho cấp $3$. Nhưng $\sum b_i c_i^3 = \tfrac34 \cdot \tfrac8{27} = \tfrac29 \ne \tfrac14$, nên một điều kiện cho cấp $4$ không thỏa, và theo [@hairer1993, Section II.2] cấp đúng bằng $3$.

Với $y' = \lambda y$ và $z = h\lambda$ các hệ số góc là $\lambda y$, $\lambda y(1 + \tfrac13 z)$ và $\lambda y\big(1 + \tfrac23 z + \tfrac29 z^2\big)$. Vậy $R(z) = 1 + \tfrac14 z + \tfrac34 z\big(1 + \tfrac23 z + \tfrac29 z^2\big) = 1 + z + \tfrac12 z^2 + \tfrac16 z^3$, đa thức Taylor bậc $3$ của $e^z$.
:::
