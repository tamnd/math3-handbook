---
title: Lời giải
source: content/A2-advanced-linear-algebra/14-numerical-linear-algebra/solutions.md
source_hash: "12f17452"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:nla-floating
1. $\varepsilon_{\mathrm{mach}} = 2^{-23} \approx 1.2 \cdot 10^{-7}$ và $u = 2^{-24} \approx 6.0 \cdot 10^{-8}$.
2. $\gamma_3 = 3u / (1 - 3u) \approx 3.3 \cdot 10^{-16}$.
3. Ở đây $s = 2^{-52}$ và $\sum \lvert x_i y_i \rvert \approx 2$, nên chặn là $\lvert \hat{s} - s \rvert \le 2 \gamma_2 \approx 2^{-51} = 2s$. Nó cho phép một sai số tương đối bằng 2, nên nó không bảo đảm chữ số đúng nào. Trong trường hợp này tổng tính được thực ra là chính xác, nhưng nói chung sự triệt tiêu phá hủy độ chính xác tương đối.
:::

::: answer chk:nla-stability
1. Theo @eq:nla-rule sai số tương đối nhiều nhất vào khoảng $10^{8} \cdot 10 \cdot 1.1 \cdot 10^{-16} \approx 10^{-7}$, nên khoảng 7 chữ số đúng.
2. Bước 1 cộng hàng 1 vào các hàng 2 và 3, và bước 2 cộng hàng 2 vào hàng 3. Vậy $U = \begin{bmatrix} 1 & 0 & 1 \\ 0 & 1 & 2 \\ 0 & 0 & 4 \end{bmatrix}$ và $\rho_3 = 4$.
3. $Q(v + e) - Qv = Qe$, và $\lVert Qe \rVert_2^2 = e^{\mathsf T} Q^{\mathsf T} Q e = \lVert e \rVert_2^2$.
:::

::: answer chk:nla-qr-algorithm
1. Sáu phần tử $(i, j)$ với $i > j + 1$: $(3, 1)$, $(4, 1)$, $(5, 1)$, $(4, 2)$, $(5, 2)$ và $(5, 3)$.
2. Theo @eq:nla-qr-step ma trận mới là $Q^{\mathsf T} H Q$ với $Q$ trực giao, một phép đồng dạng.
3. Phần tử $(2, 1)$, co lại theo hệ số $9.9 / 10 = 0.99$ sau mỗi bước. Phần tử $(3, 2)$ co lại theo $1 / 9.9$.
:::

::: answer chk:nla-krylov
1. $A e_1 = e_2$ và $A^2 e_1 = e_3$, nên $\mathcal{K}_3(A, e_1) = \operatorname{span}\{e_1, e_2, e_3\}$.
2. $H_k = Q_k^{\mathsf T} A Q_k$ là đối xứng. Một ma trận đối xứng có các số không ở dưới đường chéo phụ dưới thì cũng có các số không ở trên đường chéo phụ trên.
3. Hệ số là $99/101 \approx 0.980$. Ta cần $2 \cdot 0.980^k \le 10^{-10}$, nên $k \approx \ln(2 \cdot 10^{10}) / 0.0198 \approx 1200$.
:::

::: answer chk:nla-randomized
1. 30 mẫu, với xác suất 1.
2. $QQ^{\mathsf T} A$ có hạng nhiều nhất là $\ell$, và theo @thm:eckart-young mọi ma trận $B$ có hạng nhiều nhất là $\ell$ đều có $\lVert A - B \rVert_2 \ge \sigma_{\ell + 1}$.
3. Các lũy thừa bậc năm: $1$, $0.9^5 \approx 0.590$ và $0.8^5 \approx 0.328$.
:::

## Bài tập

::: solution exr:nla-epsilon
1. Với `float32`, $\varepsilon_{\mathrm{mach}} = 2^{-23} \approx 1.2 \cdot 10^{-7}$ và $u = 2^{-24} \approx 6.0 \cdot 10^{-8}$, khoảng 7 chữ số thập phân. Với `bfloat16`, $\varepsilon_{\mathrm{mach}} = 2^{-7} \approx 7.8 \cdot 10^{-3}$ và $u \approx 3.9 \cdot 10^{-3}$, giữa 2 và 3 chữ số.
2. $1 + 2^{-53}$ nằm chính giữa $1$ và $1 + 2^{-52}$. Trường hợp hòa được làm tròn về số có chữ số cuối chẵn, tức là $1$. Vậy $\operatorname{fl}(1 + u) = 1$.
3. Không. Với mọi $x$ thỏa $u < x \le \varepsilon_{\mathrm{mach}}$, số $1 + x$ gần $1 + \varepsilon_{\mathrm{mach}}$ hơn là gần $1$, nên $\operatorname{fl}(1 + x) > 1$. Tập các $x$ như vậy không có phần tử nhỏ nhất; cận dưới lớn nhất của nó là $u$.
:::

::: solution exr:nla-hessenberg-3
Lấy $v = (3, 4) - (-5, 0) = (8, 4)$, hoặc $(2, 1)$ sau khi co giãn. Khi đó $P = I - 2 vv^{\mathsf T} / v^{\mathsf T} v = \begin{bmatrix} -3/5 & -4/5 \\ -4/5 & 3/5 \end{bmatrix}$, và $P(3, 4) = (-5, 0)$. Nhân các hàng 2 và 3 của $A$ với $P$ cho các hàng $(-5, -3/5, -11/5)$ và $(0, -4/5, 2/5)$. Sau đó các cột 2 và 3 được trộn bởi $P$:
$$ H = \begin{bmatrix} 1 & -2 & -1 \\ -5 & 53/25 & -21/25 \\ 0 & 4/25 & 22/25 \end{bmatrix} . $$
Phần tử $(3, 1)$ bằng 0, nên $H$ là ma trận Hessenberg trên, và vết của nó là $1 + 53/25 + 22/25 = 4$, bằng vết của $A$.
:::

::: solution exr:nla-wilkinson-matrix
Mọi ứng viên cho phần tử trụ đều có độ lớn 1, nên không có hàng nào bị đổi chỗ. Bước 1 cộng hàng 1 vào các hàng 2, 3 và 4, và cột cuối trở thành $(1, 2, 2, 2)$. Bước 2 cộng hàng 2 vào các hàng 3 và 4, và cột cuối trở thành $(1, 2, 4, 4)$. Bước 3 cộng hàng 3 vào hàng 4. Vậy
$$ U = \begin{bmatrix} 1 & 0 & 0 & 1 \\ 0 & 1 & 0 & 2 \\ 0 & 0 & 1 & 4 \\ 0 & 0 & 0 & 8 \end{bmatrix} , $$
$L$ có $-1$ ở mọi vị trí dưới đường chéo, và $\rho_4 = 8 = 2^3$.
:::

::: solution exr:nla-krylov-dim
$\mathcal{K}_1 = \operatorname{span}\{(1, 1, 0)\}$. Vì $Ab = (1, 2, 0)$, $\mathcal{K}_2$ là mặt phẳng $z = 0$. Vì $A^2 b = (1, 4, 0)$ nằm trong mặt phẳng đó, $\mathcal{K}_3 = \mathcal{K}_2$. Vectơ $b$ chỉ là tổ hợp của các vectơ riêng $e_1$ và $e_2$, và bao tuyến tính của chúng bất biến dưới $A$. Nghiệm $x = (1, \frac{1}{2}, 0)$ nằm trong $\mathcal{K}_2$, và theo @thm:nla-cg-optimal $x_2$ cực tiểu hóa sai số trên $\mathcal{K}_2$, nên $x_2 = x$.
:::

::: solution exr:nla-qr-by-hand
1. $H = QR$ với $Q = \frac{1}{\sqrt{5}} \begin{bmatrix} 1 & -2 \\ 2 & 1 \end{bmatrix}$ và $R = \frac{1}{\sqrt{5}} \begin{bmatrix} 5 & 4 \\ 0 & -3 \end{bmatrix}$. Khi đó $H' = RQ = \frac{1}{5} \begin{bmatrix} 13 & -6 \\ -6 & -3 \end{bmatrix}$. Phần tử $(2, 1)$ đã đi từ $2$ tới $-1.2$. Về lâu dài mỗi bước nhân nó với khoảng $\lvert -1 / 3 \rvert$.
2. $H - I = \begin{bmatrix} 0 & 2 \\ 2 & 0 \end{bmatrix} = QR$ với $Q = \begin{bmatrix} 0 & 1 \\ 1 & 0 \end{bmatrix}$ và $R = 2I$. Khi đó $RQ + I = H$. Dịch chuyển $1$ nằm chính giữa $3$ và $-1$, nên hệ số $\lvert \lambda_n - s \rvert / \lvert \lambda_{n - 1} - s \rvert$ bằng 1.
3. $H - 3I = \begin{bmatrix} -2 & 2 \\ 2 & -2 \end{bmatrix} = QR$ với $Q = \frac{1}{\sqrt{2}} \begin{bmatrix} -1 & 1 \\ 1 & 1 \end{bmatrix}$ và $R = \begin{bmatrix} 2\sqrt{2} & -2\sqrt{2} \\ 0 & 0 \end{bmatrix}$. Khi đó $RQ = \begin{bmatrix} -4 & 0 \\ 0 & 0 \end{bmatrix}$ và $H' = \begin{bmatrix} -1 & 0 \\ 0 & 3 \end{bmatrix}$. Vậy $h'_{21} = 0$ và $h'_{22} = 3$: một bước tìm được trị riêng.
:::

::: solution exr:nla-cg-two-steps
Bắt đầu với $r_0 = p_0 = (1, 2)$. Khi đó $A p_0 = (6, 7)$, $\alpha_0 = 5/20 = 1/4$, $x_1 = (1/4, 1/2)$ và $r_1 = (-1/2, 1/4)$, với $r_1^{\mathsf T} r_0 = 0$. Tiếp theo $\beta_0 = (5/16)/5 = 1/16$ và $p_1 = (-7/16, 3/8)$, với $p_1^{\mathsf T} A p_0 = -42/16 + 21/8 = 0$. Khi đó $A p_1 = (-11/8, 11/16)$, $\alpha_1 = (5/16)/(110/128) = 4/11$, và
$$ x_2 = \left( \tfrac{1}{4}, \tfrac{1}{2} \right) + \tfrac{4}{11} \left( -\tfrac{7}{16}, \tfrac{3}{8} \right) = \left( \tfrac{1}{11}, \tfrac{7}{11} \right) . $$
Thật vậy $A x_2 = (11/11, 22/11) = b$, và $r_2 = 0$.
:::

::: solution exr:nla-outer-product
Các tích $1 \cdot 1 = 1$ và $1 \cdot (1 + \varepsilon) = 1 + \varepsilon$ là chính xác. Tích $(1 + \varepsilon)^2 = 1 + 2\varepsilon + \varepsilon^2$ được làm tròn thành $1 + 2\varepsilon$, vì khoảng cách giữa các số gần 1 là $\varepsilon$ và $\varepsilon^2 < \varepsilon / 2$. Vậy
$$ \operatorname{fl}(x y^{\mathsf T}) = \begin{bmatrix} 1 & 1 + \varepsilon \\ 1 + \varepsilon & 1 + 2\varepsilon \end{bmatrix} , \qquad \det = 1 + 2\varepsilon - (1 + \varepsilon)^2 = -\varepsilon^2 \neq 0 . $$
Mỗi phần tử có sai số tương đối nhiều nhất là $u$, theo @eq:nla-model. Nhưng một ma trận $\hat{x} \hat{y}^{\mathsf T}$ có hạng nhiều nhất là 1, nên ma trận tính được không phải là tích ngoài chính xác của bất kỳ hai vectơ nào, dù có gần $x$ và $y$ hay không.
:::

::: solution exr:nla-ritz-bounds
Trong số học chính xác $T_k = Q_k^{\mathsf T} A Q_k$ là khối đầu cỡ $k \times k$ của $T_{k + 1}$. Theo @cor:man-interlacing các trị riêng của $T_k$ xen kẽ với các trị riêng của $T_{k + 1}$, nên $\theta^{(k)}_{\max} \le \theta^{(k + 1)}_{\max}$. Với bất đẳng thức thứ hai, $\theta^{(k)}_{\max}$ là giá trị lớn nhất của $y^{\mathsf T} T_k y / y^{\mathsf T} y$ theo @thm:rayleigh. Với $x = Q_k y$ ta có $x^{\mathsf T} x = y^{\mathsf T} y$ và $x^{\mathsf T} A x = y^{\mathsf T} T_k y$. Vậy $\theta^{(k)}_{\max}$ là một giá trị của thương Rayleigh của $A$, và giá trị này nhiều nhất là $\lambda_{\max}(A)$.
:::

::: solution exr:nla-qr-power
Với $k = 1$: $A = Q_1 R_1$, và $H_1 = R_1 Q_1 = Q_1^{\mathsf T} A Q_1$. Giả sử cả hai khẳng định đúng với $k - 1$. Khi đó $H_k = R_k Q_k = Q_k^{\mathsf T} H_{k - 1} Q_k = Q_k^{\mathsf T} \bar{Q}_{k - 1}^{\mathsf T} A \bar{Q}_{k - 1} Q_k = \bar{Q}_k^{\mathsf T} A \bar{Q}_k$. Với các lũy thừa, $A \bar{Q}_{k - 1} = \bar{Q}_{k - 1} H_{k - 1} = \bar{Q}_{k - 1} Q_k R_k$. Vậy
$$ A^k = A \bar{Q}_{k - 1} \bar{R}_{k - 1} = \bar{Q}_{k - 1} Q_k R_k \bar{R}_{k - 1} = \bar{Q}_k \bar{R}_k . $$
:::

::: solution exr:nla-rsvd-exact
Một lần chạy in ra $0.158$ với $\ell = 4$, $2.0 \cdot 10^{-15}$ với $\ell = 5$ và $1.5 \cdot 10^{-15}$ với $\ell = 8$. Với $\ell = 4$ ma trận $QQ^{\mathsf T} A$ có hạng nhiều nhất là 4, nên theo @thm:eckart-young sai số ít nhất là $\sigma_5 = 1/16$. Bốn mẫu ngẫu nhiên không tìm được không gian con tốt nhất có số chiều 4, nên sai số lớn hơn. Với $\ell = 5$, @prop:nla-range-exact nói rằng các mẫu sinh ra ảnh của $A$, và sai số chỉ là sai số làm tròn. Với $\ell = 8$ các mẫu thêm vào không bổ sung gì cho ảnh, và sai số vẫn ở mức làm tròn.
:::

::: hint exr:nla-tridiagonal
Nếu $A$ đối xứng thì $Q^{\mathsf T} A Q$ cũng vậy, và một ma trận Hessenberg đối xứng là ma trận ba đường chéo. Với bước QR, hãy dùng @eq:nla-qr-step và @thm:nla-qr-step cùng nhau. Chỉ lưu đường chéo và đường chéo phụ dưới, và đếm các phần tử mà mỗi phép quay thay đổi.
:::

::: hint exr:nla-shift-exact
$n - 1$ cột đầu tiên của $H - sI$ độc lập tuyến tính, vì các phần tử trên đường chéo phụ dưới đều khác không. Vậy các phép quay cho một $R$ có $n - 1$ phần tử đường chéo đầu tiên khác không, và $\det R = 0$ buộc $r_{nn} = 0$. Khi đó hàng cuối của $R$, và của $RQ$, bằng 0.
:::

::: hint exr:nla-lanczos-from-arnoldi
Trong phương pháp Arnoldi $h_{ij} = q_i^{\mathsf T} A q_j$. Vì $H_k$ đối xứng và ba đường chéo, $h_{ij} = 0$ khi $i < j - 1$, và $h_{j - 1, j} = h_{j, j - 1} = \beta_{j - 1}$.
:::

::: hint exr:nla-cg-chebyshev
Ánh xạ $\lambda \mapsto (\lambda_{\max} + \lambda_{\min} - 2\lambda)/(\lambda_{\max} - \lambda_{\min})$ biến $[\lambda_{\min}, \lambda_{\max}]$ lên $[-1, 1]$, nơi $\lvert T_k \rvert \le 1$, và biến 0 thành $z = (\kappa + 1)/(\kappa - 1)$. Với $z > 1$, $T_k(z) = \frac{1}{2}\bigl((z + \sqrt{z^2 - 1})^k + (z - \sqrt{z^2 - 1})^k\bigr)$, và $z + \sqrt{z^2 - 1} = (\sqrt{\kappa} + 1)/(\sqrt{\kappa} - 1)$.
:::
