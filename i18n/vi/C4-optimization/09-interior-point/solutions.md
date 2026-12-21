---
title: "Lời giải"
source: content/C4-optimization/09-interior-point/solutions.md
source_hash: "1c46d71c"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:ipm-penalty
Điều kiện $2x + \nu = 0$ tại $x = 1$ cho $\nu^* = -2$. Với $x < 1$, hàm $x^2 + \rho (1 - x)$ có đạo hàm $2x - \rho$. Với $\rho = 1$ đạo hàm này triệt tiêu tại $x = \frac12$, đó là điểm cực tiểu, và điểm này không chấp nhận được. Với $\rho = 3$ dưới vi phân tại $x = 1$ là $2 + [-3, 3] = [-1, 5]$, tập này chứa $0$, nên $x = 1$ là điểm cực tiểu. Ngưỡng của @prop:ipm-exact-penalty là $\lvert \nu^* \rvert = 2$, và $1 < 2 < 3$.
:::

::: answer chk:ipm-augmented
Điều kiện $2x + \nu + \rho (x - 1) = 0$ cho $x = (\rho - \nu)/(2 + \rho)$, nên $h = x - 1 = -(\nu + 2)/(2 + \rho)$. Khi đó $\nu_{k+1} + 2 = (\nu_k + 2)\big(1 - \rho/(2 + \rho)\big) = (\nu_k + 2)/(1 + \rho/2)$. Với $\rho = 2$ sai số $2 \cdot 2^{-k}$ nhỏ hơn $10^{-6}$ khi $2^{k-1} > 10^6$, tức là sau $21$ vòng.
:::

::: answer chk:ipm-barrier
Bài toán tách được. Theo mỗi tọa độ, $t x - \log(1 - x) - \log(1 + x)$ có đạo hàm $t + 1/(1 - x) - 1/(1 + x)$, đạo hàm này triệt tiêu khi $t(1 - x^2) + 2x = 0$. Nghiệm trong $(-1, 1)$ là $x = (1 - \sqrt{1 + t^2})/t$, và $x^*(t)$ có giá trị này ở cả hai tọa độ. Tại $t = 1$ giá trị đó là $1 - \sqrt 2 \approx -0.414$, nên $f(x^*(1)) = 2 - 2\sqrt 2 \approx -0.828$. Với $p^* = -2$ khoảng cách là $1.172 \le 4$. Với $t$ lớn, $\sqrt{1 + t^2} = t + 1/(2t) + O(t^{-3})$, nên $x = -1 + 1/t + O(t^{-2})$.
:::

::: answer chk:ipm-self-concordance
Ở đây $f'' = 1/x^2 + 1/(1 - x)^2$ và $f''' = -2/x^3 + 2/(1 - x)^3$. Tại $x = \frac14$, $f'' = 16 + \frac{16}{9} = \frac{160}{9} \approx 17.78$ và $\lvert f''' \rvert = 128 - \frac{128}{27} \approx 123.3$, còn $2 f''^{3/2} \approx 149.9$. Khoảng là $\lvert y - \frac14 \rvert < 3/\sqrt{160} \approx 0.237$, tức là $(0.013, 0.487)$, và khoảng này nằm trong $(0, 1)$.
:::

::: answer chk:ipm-path-following
Điểm xuất phát chấp nhận được: $x_1 + x_2 = 1$ và $A^{\mathsf T} y + s = (-1 + 2, -1 + 3) = c$. Các tích là $(1, \frac32)$, nên $\mu = \frac54$ và $\lVert XSe - \mu e \rVert / \mu = \frac{\sqrt 2}{4} / \frac54 \approx 0.283 \le 0.4$. Ở đây $\sigma = 1 - 0.4/\sqrt 2 \approx 0.717$ và $\mu_{10} = \frac54 \sigma^{10} \approx 0.045$. Các phương trình là $x_1 + x_2 = 1$, $s_1 = 1 - y$, $s_2 = 2 - y$ và $x_1 (1 - y) = x_2 (2 - y) = \mu$. Vậy $y < 1$ là nghiệm của $\mu/(1 - y) + \mu/(2 - y) = 1$, và khi $\mu \to 0$ điểm này tiến tới $x = (1, 0)$, $y = 1$.
:::

::: answer chk:ipm-primal-dual
Ở đây $r_p = 1 - 2 = -1$, $r_d = (1, 2) - (1, 1) = (0, 1)$ và $\mu = 1$. Với $x = s = e$ hàng thứ ba trở thành $\Delta x_j + \Delta s_j = -1$, và hàng thứ hai cho $\Delta s = (-\Delta y, 1 - \Delta y)$. Vậy $\Delta x = (-1 + \Delta y, -2 + \Delta y)$, và $\Delta x_1 + \Delta x_2 = -1$ cho $\Delta y = 1$, $\Delta x = (0, -1)$ và $\Delta s = (-1, 0)$. Bước đầy đủ cho $x = (1, 0)$, $y = 1$, $s = (0, 1)$, điểm này chấp nhận được cho cả hai bài toán với $\langle x, s \rangle = 0$, nên nó là điểm tối ưu. Do đó $\mu_a = 0$ và $\sigma = 0$. Số hạng $\Delta X^a \Delta S^a e$ bằng $0$, nên bước hiệu chỉnh trùng với bước afin. Bước 7 dừng ở $0.99$ quãng đường, tại $x = (1, 0.01)$, $s = (0.01, 1)$ và $y = 0.99$, với $\mu = 0.01$ và $r_p = -0.01$.
:::

::: answer chk:ipm-conic
Ma trận này có các trị riêng $t + 1$ và $t - 1$, nên nó nửa xác định dương đúng khi $t \ge 1$, và giá trị nhỏ nhất của $t$ là $1 = \lambda_{\max}(A)$. Ma trận $X = \frac12 \left[\begin{smallmatrix} 1 & 1 \\ 1 & 1 \end{smallmatrix}\right] = v v^{\mathsf T}$ với $v = (1, 1)/\sqrt 2$ có $\operatorname{tr} X = 1$ và $\operatorname{tr}(AX) = 1$. Với mỗi $t$ chấp nhận được, $t - \operatorname{tr}(AX) = \operatorname{tr}\big((tI - A) X\big) \ge 0$, nên $t \ge 1$, và $X$ chứng nhận giá trị đó.
:::

::: answer chk:ipm-link-c3
Ở đây $D = \operatorname{diag}(\frac14, \frac16)$, $A D A^{\mathsf T} = \frac{5}{12}$, $r_c = \mu e - XSe = (\frac14, -\frac14)$, và vế phải là $-A S^{-1} r_c = -(\frac18 - \frac1{12}) = -\frac1{24}$. Vậy $\Delta y = -\frac1{10}$, $\Delta s = -A^{\mathsf T} \Delta y = (0.1, 0.1)$ và $\Delta x = S^{-1}(r_c - X \Delta s) = (0.1, -0.1)$. Điểm mới $x = (0.6, 0.4)$, $s = (2.1, 3.1)$ có các tích $(1.26, 1.24)$, nên $\mu$ vẫn là $1.25$ và độ gần giảm từ $0.283$ xuống $0.011$.
:::

## Bài tập

::: solution exr:ipm-penalty-numbers
$P_\rho(x) = x^2 + \frac\rho2 (x - 1)^2$ có đạo hàm $2x + \rho(x - 1)$, nên $x_\rho = \rho/(2 + \rho)$: bằng $\frac13$ với $\rho = 1$ và bằng $\frac{50}{51} \approx 0.980$ với $\rho = 100$. Ước lượng $\rho (x_\rho - 1) = -2\rho/(2 + \rho)$ tiến tới $\nu^* = -2$. Vì $1 - x_\rho = 2/(2 + \rho)$, sai số nhỏ hơn $10^{-6}$ khi $\rho > 2 \cdot 10^6 - 2$.
:::

::: solution exr:ipm-central-path-interval
Nhân $t - 1/x + 1/(1 - x) = 0$ với $x(1 - x)$ để được $t x^2 - (t + 2) x + 1 = 0$. Tích hai nghiệm là $1/t$ và tổng của chúng là $1 + 2/t$, nên một nghiệm nằm trong $(0, 1)$ và nghiệm kia lớn hơn $1$, và $x^*(t)$ là nghiệm nhỏ hơn. Tại $t = 2$, $x^*(2) = (4 - \sqrt 8)/4 = 1 - \frac{\sqrt 2}{2} \approx 0.293$. Với $g_1 = -x$ và $g_2 = x - 1$, ta có $\lambda_1 = 1/(2 x^*) = 1 + \frac{\sqrt 2}{2}$ và $\lambda_2 = 1/(2(1 - x^*)) = \frac{\sqrt 2}{2}$. Hàm đối ngẫu là $q(\lambda) = \inf_x \big( (1 - \lambda_1 + \lambda_2) x - \lambda_2 \big)$, hàm này bằng $-\lambda_2$ vì $1 - \lambda_1 + \lambda_2 = 0$. Vậy $q = -\frac{\sqrt 2}{2} = x^*(2) - 1 = f(x^*(2)) - 2/t$.
:::

::: solution exr:ipm-triangle-barrier
Gradient của $-\log x - \log y - \log(1 - x - y)$ triệt tiêu khi $1/x = 1/y = 1/(1 - x - y)$, nên tâm là $(\frac13, \frac13)$. Mọi biến bù đều bằng $\frac13$, và @prop:ipm-barrier-convex cho $\nabla^2 \varphi = 9 \big( e_1 e_1^{\mathsf T} + e_2 e_2^{\mathsf T} + (1, 1)(1, 1)^{\mathsf T} \big) = \left[\begin{smallmatrix} 18 & 9 \\ 9 & 18 \end{smallmatrix}\right]$. Các trị riêng của nó là $27$ theo hướng $(1, 1)$ và $9$ theo hướng $(1, -1)$, nên hình elip có các bán trục $1/\sqrt{27} \approx 0.19$ và $\frac13$ theo các hướng này.
:::

::: solution exr:ipm-penalty-multiplier-limit
Nghiệm là $(-1, -1)$, và tại đó $(1, 1) + \nu (2x_1, 2x_2) = 0$ cho $\nu^* = \frac12$. Với $h = x_1^2 + x_2^2 - 2$, gradient của $P_\rho$ là $(1, 1) + 2\rho h \, (x_1, x_2)$. Vậy $h \ne 0$ tại một điểm dừng, và $x_1 = x_2 = u = -1/(2\rho h)$. Khi đó $h = 2u^2 - 2$, từ đó suy ra $1 + 4\rho u (u^2 - 1) = 0$, và $\rho h = -1/(2u)$. Khi $\rho \to \infty$, $u(u^2 - 1) = -1/(4\rho) \to 0$, nên nghiệm gần $-1$ tiến tới $-1$, và $\rho h \to \frac12 = \nu^*$.
:::

::: solution exr:ipm-multipliers-error
Từ $Q x^* + \nu^* a = 0$ và $\langle a, x^* \rangle = 1$ ta được $x^* = -\nu^* Q^{-1} a$ và $\nu^* = -1/\beta$. Điểm cực tiểu của $L_\rho(\cdot, \nu)$ thỏa $Qx + (\nu + \rho h) a = 0$, nên $h = \langle a, x \rangle - 1 = -(\nu + \rho h)\beta - 1$, và $h = -(1 + \nu \beta)/(1 + \rho \beta)$. Khi đó
$$ \nu_+ - \nu^* = \nu + \frac1\beta - \frac{\rho (1 + \nu \beta)}{1 + \rho \beta} = \frac{1 + \nu \beta}{\beta (1 + \rho \beta)} = \frac{\nu - \nu^*}{1 + \rho \beta} . $$
Trong ví dụ của @sec:ipm-augmented, $Q = 2I$ và $a = (1, 1)$, nên $\beta = 1$, $\nu^* = -1$ và hệ số là $1/(1 + \rho)$.
:::

::: solution exr:ipm-log-self-concordant
Với $-\log x$, $\phi'' = 1/x^2$ và $\lvert \phi''' \rvert = 2/x^3 = 2 \phi''^{3/2}$. Với $e^x$, $\phi''' / \phi''^{3/2} = e^{-x/2}$, đại lượng này lớn hơn $2$ khi $x < -2 \log 2$. Với $f(x) = x \log x - \log x$, $f'' = 1/x + 1/x^2$ và $f''' = -1/x^2 - 2/x^3$. Với $u = 1/x > 0$ điều kiện trở thành $u^2 (1 + 2u) \le 2 \big( u (1 + u) \big)^{3/2}$. Bình phương hai vế và chia cho $u^3$: $u (1 + 2u)^2 \le 4 (1 + u)^3$, tức là $0 \le 4 + 11u + 8u^2$, và điều này đúng.
:::

::: solution exr:ipm-logdet-self-concordant
$X + sV = X^{1/2} (I + s M) X^{1/2}$ với $M = X^{-1/2} V X^{-1/2}$, nên $\det(X + sV) = \det X \prod_i (1 + s \mu_i)$, và $X + sV$ xác định dương đúng khi mọi $1 + s \mu_i > 0$. Trên khoảng này $-\log \det(X + sV)$ bằng một hằng số cộng với tổng các hàm $-\log(1 + s \mu_i)$. Mỗi hàm đó là $-\log$ sau một phép thế afin, nên nó lồi và tự tương hợp, và tổng cũng vậy theo @prop:ipm-self-concordant-calculus. Vì điều này đúng trên mọi đường thẳng, $-\log \det$ lồi và tự tương hợp.
:::

::: solution exr:ipm-lp-path-gap
Ở đây $\nabla \varphi(x) = \sum_i a_i / s_i$, nên điều kiện $t c + \nabla \varphi(x^*(t)) = 0$ là $c + A^{\mathsf T} \lambda = 0$ với $\lambda_i = 1/(t s_i) > 0$. Hàm đối ngẫu là $q(\lambda) = \inf_x \big( \langle c + A^{\mathsf T} \lambda, x \rangle - \langle b, \lambda \rangle \big)$, hàm này bằng $-\langle b, \lambda \rangle$ khi $c + A^{\mathsf T} \lambda = 0$ và bằng $-\infty$ trong trường hợp ngược lại. Vậy $\lambda$ chấp nhận được đối ngẫu, và khe đối ngẫu là $\langle c, x \rangle + \langle b, \lambda \rangle = \langle \lambda, b - Ax \rangle = \sum_i \lambda_i s_i = m/t$.
:::

::: solution exr:ipm-lambda-max-dual
Lấy $m = 1$, $y = t$, $b = -1$, $C = -A$ và $A_1 = -I$. Khi đó @eq:ipm-sdp-dual là "cực đại hóa $-t$ với ràng buộc $tI - A \succeq 0$", và @eq:ipm-sdp là "cực tiểu hóa $-\operatorname{tr}(AX)$ với ràng buộc $\operatorname{tr} X = 1$, $X \succeq 0$". Điều kiện $tI - A \succeq 0$ nghĩa là $t \ge \lambda_{\max}$, nên giá trị thứ nhất là $-\lambda_{\max}$. Viết $X = \sum_k \mu_k v_k v_k^{\mathsf T}$ với $\mu_k \ge 0$ và $\sum_k \mu_k = 1$. Khi đó $\operatorname{tr}(AX) = \sum_k \mu_k v_k^{\mathsf T} A v_k \le \lambda_{\max}$, với dấu bằng khi $X = v v^{\mathsf T}$, trong đó $v$ là một vectơ riêng đơn vị ứng với $\lambda_{\max}$. Vậy cả hai giá trị đều là $\lambda_{\max}$, sai khác dấu do cách phát biểu bài toán.
:::

::: solution exr:ipm-penalty-convergence-proof
Tính cực tiểu của $x_k$ và của $x_{k+1}$ cho $a_k + \rho_k b_k \le a_{k+1} + \rho_k b_{k+1}$ và $a_{k+1} + \rho_{k+1} b_{k+1} \le a_k + \rho_{k+1} b_k$. Cộng hai bất đẳng thức được $(\rho_{k+1} - \rho_k)(b_{k+1} - b_k) \le 0$, nên $b_{k+1} \le b_k$. Khi đó bất đẳng thức thứ nhất cho $a_{k+1} - a_k \ge \rho_k (b_k - b_{k+1}) \ge 0$. Ngoài ra $P_{\rho_{k+1}}(x_{k+1}) \ge P_{\rho_k}(x_{k+1}) \ge P_{\rho_k}(x_k)$, và $f(x_k) \le P_{\rho_k}(x_k) \le P_{\rho_k}(x^*) = f(x^*)$. Đó là phần 1. Với phần 2, giả sử $x_k \to \bar x$ theo một dãy con. Khi đó $\rho_k b_k \le f(x^*) - a_k \le f(x^*) - a_0$, nên $b_k \to 0$ và $h(\bar x) = 0$ theo tính liên tục. Ngoài ra $f(\bar x) = \lim a_k \le f(x^*)$, nên điểm chấp nhận được $\bar x$ là một điểm cực tiểu toàn cục.
:::

::: solution exr:ipm-central-path-gap-proof
Như trong chứng minh của @prop:ipm-relaxed-kkt, $x = x^*(t)$ cực tiểu hóa hàm lồi $t f + \varphi$ trên $\{ Ax = b \}$ đúng khi $t \nabla f(x) + \nabla \varphi(x) = -A^{\mathsf T} w$ với một $w$ nào đó. Chia cho $t$ và dùng gradient của @prop:ipm-barrier-convex: $\nabla f + \sum_i \lambda_i^*(t) \nabla g_i + A^{\mathsf T} \nu = 0$ với $\nu = w/t$. Hàm Lagrange $f + \sum_i \lambda_i^*(t) g_i + \langle \nu, Ax - b \rangle$ lồi theo $x$, vì $\lambda^*(t) > 0$, và gradient của nó triệt tiêu tại $x^*(t)$. Vậy $x^*(t)$ cực tiểu hóa hàm này, và $q(\lambda^*(t), \nu) = f(x^*(t)) + \sum_i \lambda_i^*(t) g_i(x^*(t)) = f(x^*(t)) - m/t$, vì $Ax^*(t) = b$ và mỗi số hạng $\lambda_i^* g_i$ bằng $-1/t$. Đối ngẫu yếu cho $q \le p^*$.
:::

::: solution exr:ipm-newton-stays-near-proof
Bổ đề: đặt $P = \{ j : u_j v_j \ge 0 \}$ và gọi $M$ là tập các chỉ số còn lại. Vì $\langle u, v \rangle \ge 0$, ta có $\sum_M \lvert u_j v_j \rvert \le \sum_P u_j v_j$. Vậy
$$ \lVert UVe \rVert^2 \le \Big( \sum_P u_j v_j \Big)^2 + \Big( \sum_M \lvert u_j v_j \rvert \Big)^2 \le 2 \Big( \sum_P u_j v_j \Big)^2 \le 2 \Big( \frac14 \sum_P (u_j + v_j)^2 \Big)^2 \le \frac18 \lVert u + v \rVert^4 . $$
Mệnh đề: $A \Delta x = 0$ và $\Delta s = -A^{\mathsf T} \Delta y$ cho $\langle \Delta x, \Delta s \rangle = -\langle A \Delta x, \Delta y \rangle = 0$. Nhân hàng thứ ba $S \Delta x + X \Delta s = r_c$ với $(XS)^{-1/2}$: $u + v = (XS)^{-1/2} r_c$ với $u = D^{-1/2} \Delta x$ và $v = D^{1/2} \Delta s$. Ở đây $\langle u, v \rangle = 0$ và $u_j v_j = \Delta x_j \Delta s_j$. Vậy $\lVert \Delta X \Delta S e \rVert \le 2^{-3/2} \lVert (XS)^{-1/2} r_c \rVert^2 \le 2^{-3/2} \lVert r_c \rVert^2 / \min_j x_j s_j$. Bây giờ $r_c = -(XSe - \mu e) - (1 - \sigma) \mu e$, hai phần này trực giao vì $\langle e, XSe \rangle = n \mu$, và $\lVert r_c \rVert^2 \le (\theta^2 + n (1 - \sigma)^2) \mu^2$. Cuối cùng $x_j s_j \ge \mu - \lVert XSe - \mu e \rVert \ge (1 - \theta) \mu$.
:::

::: solution exr:ipm-short-step-proof
Giả sử điểm hiện tại nằm trong $\mathcal{N}_2(0.4)$. Các hàng với $r_p = 0$ và $r_d = 0$ giữ $Ax = b$ và $A^{\mathsf T} y + s = c$ với mọi độ dài bước. Với bước $\alpha \Delta$,
$$ x_j(\alpha) s_j(\alpha) = (1 - \alpha) x_j s_j + \alpha \sigma \mu + \alpha^2 \Delta x_j \Delta s_j . $$
Tại $\alpha = 1$ tổng theo $j$ là $n \sigma \mu$, vì $\langle \Delta x, \Delta s \rangle = 0$, nên $\mu_+ = \sigma \mu$ và $X_+ S_+ e - \mu_+ e = \Delta X \Delta S e$. Với $\theta = 0.4$ và $n(1 - \sigma)^2 = 0.16$, @prop:ipm-newton-stays-near cho $\lVert \Delta X \Delta S e \rVert \le 0.32 \mu / (2^{3/2} \cdot 0.6) \le 0.1886 \mu$. Vì $\sigma \ge 0.6$, đại lượng này không vượt quá $0.24 \mu \le \theta \mu_+$. Với $\alpha \in [0, 1]$ công thức trên cho $x_j(\alpha) s_j(\alpha) \ge (1 - \alpha) 0.6 \mu + 0.6 \alpha \mu - 0.1886 \mu > 0$. Vậy không thành phần nào của $x(\alpha)$ hay $s(\alpha)$ chạm tới $0$, và theo tính liên tục $x_+ > 0$ và $s_+ > 0$. Bằng quy nạp, mọi điểm lặp nằm trong $\mathcal{N}_2(0.4)$ và $\mu_k = \sigma^k \mu_0$. Cuối cùng $\log \sigma < -0.4/\sqrt n$, nên $\mu_k < \mu_0 e^{-0.4 k/\sqrt n} \le \varepsilon$ khi $k \ge 2.5 \sqrt n \log(\mu_0/\varepsilon)$.
:::

::: solution exr:ipm-frisch
1. Chia cho $\mu$ không làm thay đổi điểm cực đại, và cực đại hóa $\frac1\mu \langle c, x \rangle - \varphi(x)$ chính là cực tiểu hóa $t \langle -c, x \rangle + \varphi(x)$ với $t = 1/\mu$. 2. Tại $x^*(t) \approx 1/t$ đạo hàm cấp hai $1/x^2 + 1/(1 - x)^2$ xấp xỉ $t^2$. Một bước gradient cần độ dài cỡ $1/t^2$, nếu không nó sẽ vượt quá điểm cực tiểu, và độ dài phù hợp thay đổi dọc theo đường. Phương pháp Newton chia cho đạo hàm cấp hai, và nó bất biến afin (@prop:qnwt-affine-invariance), nên độ dài bước $1$ dùng được gần mỗi điểm của đường. 3. Một câu trả lời hợp lý: năm 1955 mỗi bước đòi giải một hệ tuyến tính bằng tay hoặc trên một máy tính thời kỳ đầu. Ngoài ra, khi đó chưa có quy tắc cho độ dài bước và cho tốc độ mà $\mu$ được phép giảm. Lý thuyết của @sec:ipm-self-concordance và @sec:ipm-path-following cho các quy tắc như vậy cùng với các cận, và phân tích Cholesky thưa của mục Liên hệ làm cho mỗi bước trở nên rẻ.
:::

::: solution exr:ipm-fiacco-mccormick
1. Trên $(-\infty, 0)$ hàm $u \mapsto -1/u$ có các đạo hàm $1/u^2 > 0$ và $-2/u^3 > 0$, nên nó lồi và tăng, và mỗi $-1/g_i$ lồi theo @prop:cvxf-composition. 2. Ở đây $B(x) = 1/x + 1/(1 - x)$, và $x_r$ là nghiệm của $1 - r/x^2 + r/(1 - x)^2 = 0$. Vậy $x_r^2 = r / \big( 1 + r/(1 - x_r)^2 \big)$. Với $r$ nhỏ nghiệm này nhỏ, nên $x_r^2 = r (1 + O(r))$ và $x_r \approx \sqrt r$. Điểm cực tiểu của $x + r \varphi$ là $x^*(1/r) \approx r$. 3. Gradient của $-1/g_i$ là $\nabla g_i / g_i^2$, nên điều kiện dừng của $f + rB$ là $\nabla f + \sum_i \lambda_i \nabla g_i = 0$ với $\lambda_i = r / g_i^2 > 0$. Như trong @thm:ipm-central-path-gap, $\lambda$ chấp nhận được đối ngẫu và khe đối ngẫu là $-\sum_i \lambda_i g_i = r B(x_r)$. Trong ví dụ này khe đó xấp xỉ $r/\sqrt r = \sqrt r$, và nói chung nó không biết trước được. Hàm logarit cho khe đối ngẫu đúng bằng $m r$, tuyến tính theo $r$ và không phụ thuộc vào bài toán.
:::

::: solution exr:ipm-diet-compute
Từ $x = s = e$ phương pháp cần $6$ bước. Các giá trị của $\mu$ là các giá trị trong @sec:ipm-primal-dual. Các phần dư $\lVert r_p \rVert$ và $\lVert r_d \rVert$ bằng $4.12$ và $2.83$ lúc đầu, khoảng $0.29$ và $0.51$ sau một bước, rồi giảm cùng với $\mu$. Tham số $\sigma$ bằng $7.8 \cdot 10^{-3}$ ở bước đầu và nhỏ hơn $10^{-6}$ về sau. Các độ dài bước là $\alpha_p = 0.929$ và $\alpha_d = 0.821$ ở bước đầu, $0.982$ và $0.987$ ở bước thứ hai, và $0.99$ từ đó trở đi. Từ $x = s = 10e$ phương pháp cần $8$ bước. Với hệ số $0.9$ nó cần $10$ bước từ $e$ và $12$ bước từ $10e$, vì ở giai đoạn cuối $\mu$ chỉ giảm khoảng $10$ lần mỗi bước. Phương pháp bước ngắn xuất phát từ điểm trung tâm với $\mu = 1$ cần $94$ bước (`TestShortStep`).
:::

::: solution exr:ipm-barrier-counts-compute
Với bài toán của `TestBarrierCounts`, khi việc định tâm dừng tại $\frac12 \lambda^2 \le 10^{-5}$, số lần định tâm và số bước Newton là:

| $\kappa$ | lần định tâm | bước Newton |
| --- | --- | --- |
| $2$ | $28$ | $70$ |
| $10$ | $10$ | $61$ |
| $50$ | $6$ | $40$ |
| $100$ | $6$ | $48$ |

Với $\kappa = 10$ các lần định tâm lần lượt cần $4$, $10$, $8$, $7$, $7$ rồi $5$ bước, và với $\kappa = 100$ chúng cần $4$, $11$, $12$, $7$, $7$ và $7$ bước. Tổng số bước gần như không đổi trên một khoảng rộng của $\kappa$, và $\kappa = 50$ tốt nhất ở đây. Một $\kappa$ lớn tiết kiệm số lần định tâm, nhưng mỗi lần định tâm tốn thêm vài bước. Cận của @thm:ipm-self-concordant-newton cho phép $375$ bước cho mỗi đơn vị của khoảng cách ban đầu trong một lần định tâm, nhiều hơn rất nhiều so với mọi số trong bảng.
:::

::: solution exr:ipm-lean-neg-log
Đổi dấu một hàm lõm chặt cho ta một hàm lồi ngặt, nên `strictConcaveOn_log_Ioi.neg` chứng minh được điều này.
```lean
import Mathlib
theorem ipm_neg_log_strictConvex :
    StrictConvexOn ℝ (Set.Ioi 0) (fun x : ℝ => -Real.log x) := by
  exact strictConcaveOn_log_Ioi.neg
```
:::
