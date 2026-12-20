---
title: "Lời giải"
source: content/C5-data-analysis/02-linear-models/solutions.md
source_hash: "d8855182"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:linm-opening
1. $46.217 - 7.647 \cdot 4 = 15.63$ dặm trên một galông.
2. Vectơ phần dư trực giao với không gian cột, và cột toàn số một nằm trong không gian đó. Vì vậy $\mathbf{1}^{\mathsf T} e = \sum_i e_i = 0$.
3. Hệ số của khối lượng đo sự thay đổi của giá trị khớp khi khối lượng tăng và các biến dự báo khác giữ cố định. Khối lượng và mã lực có hệ số tương quan 0.865, nên khi có mã lực trong mô hình, một phần tác động của khối lượng chuyển sang mã lực.
:::

::: answer chk:linm-computing
1. Nếu $X = U \Sigma V^{\mathsf T}$ thì $X^{\mathsf T} X = V \Sigma^2 V^{\mathsf T}$, có các giá trị kỳ dị là các $\sigma_i^2$. Vì vậy số điều kiện của nó là $\sigma_1^2/\sigma_p^2 = \kappa_2(X)^2$.
2. Ở đây $m = 1$ và $v = 1$, nên $\kappa + 1/\kappa = 3$ và $\kappa = (3 + \sqrt 5)/2 \approx 2.618$.
3. Hệ số chặn thay đổi, vì nó trở thành giá trị khớp tại khối lượng trung bình. Hệ số góc và các phần dư không thay đổi, vì không gian cột vẫn như cũ.
:::

::: answer chk:linm-basis
1. $3 + 1 + 4 = 8$.
2. Nó là một tổ hợp của các hàm cơ sở cố định, nên giá trị khớp phụ thuộc tuyến tính vào các hệ số. Với bình phương tối thiểu, chỉ tính tuyến tính theo $\beta$ là quan trọng.
3. $B_{j,3}$ khác 0 chỉ trên $(t_j, t_{j+4})$, nên đó là các B-spline với $j = 2, 3, 4, 5$.
:::

::: answer chk:linm-categorical
1. Sáu: hệ số chặn, $d_{\mathrm E}$, $d_{\mathrm J}$, $x$, $x d_{\mathrm E}$ và $x d_{\mathrm J}$. Một biến chỉ thị thứ bảy $d_{\mathrm{USA}}$ và tích của nó sẽ làm các cột phụ thuộc tuyến tính, vì $d_{\mathrm{USA}} + d_{\mathrm E} + d_{\mathrm J} = \mathbf{1}$ và điều tương tự vẫn đúng sau khi nhân với $x$.
2. Một xe Nhật và một xe Mỹ có cùng khối lượng: giá trị khớp của xe Nhật cao hơn 2.327 dặm trên một galông.
3. Trong phần 1, phép dịch làm $x d_g$ thay đổi một bội của $d_g$, vốn nằm trong không gian cột, nên không gian cột và giá trị khớp không thay đổi. Trong phần 2 không có các biến chỉ thị, nên $x d_g - c\, d_g$ ra khỏi không gian cột cũ.
:::

::: answer chk:linm-diagnostics
1. Một đường cong hiện ra như một chỗ uốn có hệ thống của các phần dư theo các giá trị khớp, với những chuỗi cùng dấu. Phương sai không đều hiện ra như một dải phần dư mở rộng hoặc thu hẹp, tức một hình phễu.
2. Khoảng cách Cook tăng theo phần dư và theo giá trị mũ (@eq:ols-cook-formula). Một xe gần trung bình của các biến dự báo có giá trị mũ nhỏ, nên ngay cả một phần dư lớn cũng chỉ làm mô hình khớp dịch chuyển ít.
3. $e^{-0.35} - 1 = -0.295$, nên $y$ giảm khoảng 29.5 phần trăm.
:::

::: answer chk:linm-robust
1. $\rho_2(1) = 0.5$, $\rho_2(5) = 2 \cdot 5 - 2 = 8$ và $\psi_2(5) = 2$.
2. Bản thân độ lệch chuẩn của các phần dư bị các điểm ngoại lai kéo lên, và khi đó các điểm ngoại lai rơi vào phần bậc hai của hàm tổn thất. MAD có điểm sụp đổ gần $1/2$, nên một vài điểm ngoại lai không làm nó thay đổi nhiều.
3. Các điểm với $\lvert r_i \rvert \le c$, tức các điểm nằm trong phần bậc hai của hàm tổn thất.
:::

::: answer chk:linm-quantile
1. $\rho_{0.9}(2) = 1.8$ và $\rho_{0.9}(-2) = 0.2$.
2. $n\tau = 1.5$ không phải là số nguyên, nên điểm cực tiểu duy nhất là $y_{(2)} = 2$.
3. Theo @eq:linm-quantile-count, $b \le 25 \le b + 3$ với $b$ là số điểm nằm dưới. Vì vậy $b$ là 22, 23, 24 hoặc 25.
:::

## Lời giải

::: solution exr:linm-spline-dim
Một spline bậc $k$ với $K$ nút có $k + 1 + K$ hệ số (@prop:linm-spline-dimension), nên có $3 + 1 + 5 = 9$ hệ số. Cơ sở là $1, x, x^2, x^3, (x - \xi_1)_+^3, \ldots, (x - \xi_5)_+^3$. Một spline tuyến tính có $1 + 1 + 5 = 7$ hệ số.
:::

::: solution exr:linm-huber-value
Với $\lvert r \rvert > 1.5$, $\rho_c(r) = 1.5 \lvert r \rvert - 1.125$. Vì vậy các giá trị là $4.875$, $0.5$, $0.125$ và $3.375$, với tổng $8.875$. Các giá trị của $\psi_c$ là $-1.5$, $-1$, $0.5$ và $1.5$, và các trọng số là $0.375$, $1$, $1$ và $0.5$. Lưu ý rằng $w_i r_i = \psi_c(r_i)$.
:::

::: solution exr:linm-median-compute
Các giá trị đã sắp xếp có $y_{(196)} = 22.5$ và $y_{(197)} = 23.0$. Vì $n/2 = 196$ là số nguyên, mọi $q$ trong $[22.5, 23.0]$ đều cực tiểu hóa $\sum_i \lvert y_i - q \rvert$, với giá trị nhỏ nhất 2557.4. Trung vị thông thường 22.75 là một trong số đó. Trung bình 23.45 cho giá trị 2565.9. Với $\tau = 0.1$, $n\tau = 39.2$, nên điểm cực tiểu là $y_{(40)} = 14.0$. Có 33 giá trị nhỏ hơn 14.0 và 52 giá trị không vượt quá 14.0, và $33 \le 39.2 \le 52$. Nhiều giá trị trùng nhau tại 14 làm khoảng này rộng.
:::

::: solution exr:linm-centring
Với $T = n(1 + v + m^2)$ và $D = n^2 v$, các trị riêng là $\lambda_{1,2} = \frac12 \bigl( T \pm \sqrt{T^2 - 4D} \bigr)$. Vì vậy
$$ \kappa_2(X) = \sqrt{\frac{\lambda_1}{\lambda_2}} = \frac{1 + v + m^2 + \sqrt{(1 + v + m^2)^2 - 4v}}{2\sqrt v} , $$
là nghiệm lớn hơn của $\kappa^2 - \frac{1 + v + m^2}{\sqrt v} \kappa + 1 = 0$, chính là @eq:linm-centring. Hàm $\kappa \mapsto \kappa + 1/\kappa$ tăng với $\kappa \ge 1$, nên $\kappa_2$ nhỏ nhất khi $(1 + v + m^2)/\sqrt v$ nhỏ nhất, tức là tại $m = 0$. Với một $x$ đã quy tâm và co giãn theo $s$, phương sai là $s^2 v$, nên $\kappa + 1/\kappa = (1 + s^2 v)/(s\sqrt v) = s\sqrt v + 1/(s\sqrt v)$, bằng 2 khi và chỉ khi $s\sqrt v = 1$. Khi đó $\kappa = 1$. Với khối lượng tính bằng pound, $\sqrt v = 848.3$, nên sau khi quy tâm $\kappa_2 = 848.3$. Tính bằng 1000 pound, $\sqrt v = 0.8483$ và $\kappa_2 = 1/0.8483 = 1.179$.
:::

::: solution exr:linm-huber-convex
Trên $\lvert r \rvert < c$, $\rho_c'(r) = r$, và trên $\lvert r \rvert > c$, $\rho_c'(r) = c \operatorname{sign}(r)$. Tại $r = \pm c$ cả hai phần đều có giá trị $c^2/2$ và độ dốc $\pm c$, nên $\rho_c$ cũng khả vi tại đó, với $\rho_c' = \psi_c$. Hàm $\psi_c$ liên tục, không giảm và bị chặn bởi $c$. Một hàm khả vi một biến có đạo hàm không giảm là hàm lồi. Mỗi hàm $\beta \mapsto \rho_c(y_i - x_i^{\mathsf T}\beta)$ là một hàm lồi của một ánh xạ affine, nên nó lồi, và tổng $F$ lồi. Gradient của nó là $-\sum_i \psi_c(y_i - x_i^{\mathsf T}\beta)\, x_i$. Một hàm lồi khả vi nằm phía trên các mặt phẳng tiếp xúc của nó, $F(\beta') \ge F(\beta) + \nabla F(\beta)^{\mathsf T} (\beta' - \beta)$. Vì vậy nếu $\nabla F(\beta) = 0$ thì $F(\beta') \ge F(\beta)$ với mọi $\beta'$. Ngược lại, tại một điểm cực tiểu của một hàm khả vi, gradient bằng 0. Đây là @eq:linm-huber-equations.
:::

::: solution exr:linm-breakdown-median
Cho $k = \lceil n/2 \rceil$ và thay thế $m < k$ số. Khi đó còn lại $n - m > n/2$ số cũ, và chúng đều nằm trong $[a, b]$, miền giá trị của dữ liệu cũ. Một giá trị ở giữa của dữ liệu mới có nhiều nhất $\lfloor n/2 \rfloor$ giá trị ở mỗi phía theo nghĩa ngặt. Nếu nó lớn hơn $b$, cả $n - m > n/2$ giá trị cũ sẽ nhỏ hơn nó, và trung vị sẽ lớn hơn quá nửa dữ liệu. Vì vậy các giá trị ở giữa, và trung bình của chúng, nằm trong $[a, b]$. Trung vị vẫn bị chặn, bất kể các giá trị thay thế là gì.

Bây giờ thay $k$ số bằng một số lớn $t$. Với $n = 2k - 1$ lẻ, giá trị ở giữa $y_{(k)}$ là một trong $k$ giá trị $t$ khi $t$ vượt quá dữ liệu cũ, nên trung vị là $t$. Với $n = 2k$ chẵn, các giá trị $t$ chiếm các vị trí $k + 1, \ldots, 2k$, nên hai giá trị ở giữa là một giá trị cũ và $t$, và trung vị ít nhất bằng $t/2 + a/2$. Trong cả hai trường hợp nó dần tới $\infty$ cùng với $t$. Vì vậy $\varepsilon^* = k/n$.
:::

::: solution exr:linm-quantile-lp-write
Các biến là $(\beta_0^+, \beta_1^+, \beta_0^-, \beta_1^-, u_1, u_2, u_3, v_1, v_2, v_3) \ge 0$. Với $X = \begin{bmatrix} 1 & 0 \\ 1 & 1 \\ 1 & 2 \end{bmatrix}$, các ràng buộc là $[X \ {-X} \ I \ {-I}]\, z = (1, 0, 4)$, và chi phí là $(0, 0, 0, 0, \frac12, \frac12, \frac12, \frac12, \frac12, \frac12)$. Theo @thm:linm-quantile-lp, có một đường tối ưu đi qua hai trong các điểm. Đường qua $(0, 1)$ và $(1, 0)$ là $1 - x$, với phần dư 5 tại điểm thứ ba. Đường qua $(1, 0)$ và $(2, 4)$ là $-4 + 4x$, với phần dư 5 tại $x = 0$. Đường qua $(0, 1)$ và $(2, 4)$ là $1 + 1.5x$, với phần dư $-2.5$ tại $x = 1$. Vì vậy đường trung vị là $1 + 1.5x$, với tổng các phần dư tuyệt đối 2.5 và giá trị mục tiêu $1.25$. Đường bình phương tối thiểu là $\frac16 + 1.5x$, với các phần dư $\frac56$, $-\frac53$ và $\frac56$ và tổng các giá trị tuyệt đối $\frac{10}{3} \approx 3.33$.
:::

::: solution exr:linm-irls-general
Chứng minh của @thm:linm-irls-descent chỉ dùng việc $g$ lõm và khả vi trên $(0, \infty)$ với $g'(r^2) = \rho'(r)/(2r) = \frac12 w(r)$. Bất đẳng thức tiếp tuyến cho hàm lõm $g$ cho $\rho(r) \le \rho(r_0) + \frac12 w(r_0)(r^2 - r_0^2)$. Cộng theo $i$ ta được một hàm bậc hai có trọng số $G \ge F$ với $G(\beta^t) = F(\beta^t)$, được cực tiểu hóa bởi bước lặp, và $F(\beta^{t+1}) \le G(\beta^{t+1}) \le G(\beta^t) = F(\beta^t)$. Giới hạn hữu hạn $w(0)$ cho mỗi phần dư bằng 0 một trọng số, và vì mọi trọng số đều dương và $X$ có hạng $p$, ma trận $X^{\mathsf T} W X$ xác định dương, nên bước lặp là duy nhất.

Với hàm tổn thất Huber, chứng minh của định lý cho thấy $g$ lõm, với $w = \min(1, c/\lvert r \rvert)$. Với $\rho(r) = \sqrt{1 + r^2} - 1$, hàm $g(u) = \sqrt{1 + u} - 1$ có $g''(u) = -\frac14 (1 + u)^{-3/2} < 0$, và $w(r) = 1/\sqrt{1 + r^2}$. Với $\rho(r) = \log(1 + r^2)$, hàm $g(u) = \log(1 + u)$ có $g'' = -(1 + u)^{-2} < 0$, và $w(r) = 2/(1 + r^2)$. Hàm tổn thất cuối cùng không lồi, nên IRLS vẫn đi xuống nhưng có thể dừng tại một cực tiểu địa phương.
:::

::: solution exr:linm-quantile-subgradient
Hàm $\rho_\tau$ lồi với đạo hàm $\tau$ khi $u > 0$ và $\tau - 1$ khi $u < 0$, và dưới vi phân của nó tại 0 là $[\tau - 1, \tau]$. Theo các quy tắc của C4 Chương 2, dưới vi phân của $F_\tau$ tại $\beta$ là tập các $-\sum_i d_i x_i$ với $d_i = \tau$ nếu $r_i > 0$, $d_i = \tau - 1$ nếu $r_i < 0$ và $d_i \in [\tau - 1, \tau]$ nếu $r_i = 0$. Một hàm lồi đạt cực tiểu tại $\beta$ khi và chỉ khi 0 là một dưới gradient tại đó, tức là khi và chỉ khi $X^{\mathsf T} d = 0$ với một $d$ như vậy. Đặt $a = d + (1 - \tau)\mathbf{1}$. Khi đó $a_i = 1$ với $r_i > 0$, $a_i = 0$ với $r_i < 0$, $a_i \in [0, 1]$ với $r_i = 0$, và $X^{\mathsf T} d = 0$ trở thành $X^{\mathsf T} a = (1 - \tau) X^{\mathsf T} \mathbf{1}$.

Nếu $X$ có một cột toàn số một, hàng tương ứng của phương trình là $\sum_i a_i = (1 - \tau) n$. Tổng này ít nhất bằng số $A$ các điểm nằm trên và nhiều nhất bằng số điểm nằm trên hoặc thuộc mô hình khớp. Vì vậy $A \le (1 - \tau)n \le n - B$ với $B$ là số điểm nằm dưới, suy ra $B \le n\tau$, và $(1 - \tau)n \ge A = n - B - Z$ với $Z$ là số điểm thuộc mô hình khớp cho $n\tau \le B + Z$. Đây là @eq:linm-quantile-count.
:::

::: solution exr:linm-quantile-dual
Ở dạng chuẩn, @eq:linm-quantile-lp có $A = [X \ {-X} \ I \ {-I}]$, $b = y$ và $c = (0, 0, \tau\mathbf{1}, (1 - \tau)\mathbf{1})$. Bài toán đối ngẫu của @def:lpsx-dual là cực đại hóa $y^{\mathsf T} d$ với ràng buộc $A^{\mathsf T} d \le c$. Bốn khối cho $X^{\mathsf T} d \le 0$, $-X^{\mathsf T} d \le 0$, $d \le \tau\mathbf{1}$ và $-d \le (1 - \tau)\mathbf{1}$. Hai bất đẳng thức đầu nói rằng $X^{\mathsf T} d = 0$, và hai bất đẳng thức cuối nói rằng $\tau - 1 \le d_i \le \tau$. Vì vậy $a = d + (1 - \tau)\mathbf{1}$ có $0 \le a_i \le 1$ và $X^{\mathsf T} a = X^{\mathsf T} d + (1 - \tau) X^{\mathsf T}\mathbf{1} = (1 - \tau)X^{\mathsf T}\mathbf{1}$.

Với $X = \mathbf{1}$, ràng buộc là $\sum_i a_i = (1 - \tau)n$, và hàm mục tiêu $y^{\mathsf T} a$ trừ đi một hằng số đạt lớn nhất khi trọng số dồn vào các $y_i$ lớn nhất. Vì vậy một $a$ tối ưu đặt $a_i = 1$ cho các giá trị lớn nhất cho đến khi dùng hết tổng $(1 - \tau)n$. Nếu $\tau \le (R_i - 1)/n$ thì $(1 - \tau)n \ge n - R_i + 1$, nên trọng số 1 được gán cho cả $n - R_i + 1$ giá trị lớn nhất, và $y_i$ là một trong số đó. Vì vậy $a_i = 1$. Nếu $\tau \ge R_i/n$, $n - R_i$ giá trị lớn hơn dùng hết tổng, nên $a_i = 0$. Ở khoảng giữa, $n - R_i$ giá trị lớn hơn có trọng số 1 và $a_i = (1 - \tau)n - (n - R_i) = R_i - n\tau$. Vì vậy
$$ \int_0^1 a_i(\tau)\, d\tau = \frac{R_i - 1}{n} + \int_{(R_i - 1)/n}^{R_i/n} (R_i - n\tau)\, d\tau = \frac{R_i - 1}{n} + \frac{1}{2n} = \frac{R_i - 1/2}{n} . $$
:::

::: solution exr:linm-bases-same
Khai triển $(x - y)^k = \sum_{r=0}^{k} \binom{k}{r} x^r (-y)^{k-r}$. Hai vế của đồng nhất thức Marsden đều là đa thức theo $y$, nên các hệ số của $y^{k-r}$ ở hai vế bằng nhau. Hệ số ở vế phải là $\sum_j c_{j,r} B_{j,k}(x)$, trong đó $c_{j,r}$ là hệ số của $y^{k-r}$ trong $\psi_j(y)$. Vì vậy $\binom{k}{r} (-1)^{k-r} x^r$ là một tổ hợp của các B-spline, và $x^r$ cũng vậy.

Bây giờ cho $y = \xi_m = t_q$, một nút trong đơn. Khi đó $\psi_j(t_q) = 0$ khi $q$ nằm trong số $j + 1, \ldots, j + k$, tức là với $q - k \le j \le q - 1$. Các số hạng còn lại tách thành $j \le q - k - 1$ và $j \ge q$. Một B-spline với $j \le q - k - 1$ bằng 0 trên $[t_q, b]$, vì giá $[t_j, t_{j+k+1}]$ của nó kết thúc tại hoặc trước $t_q$. Một B-spline với $j \ge q$ bằng 0 trên $[a, t_q]$. Cho $s(x) = \sum_{j \ge q} \psi_j(t_q) B_{j,k}(x)$. Với $x \le t_q$, $s(x) = 0$. Với $x \ge t_q$, các số hạng với $j \le q - k - 1$ triệt tiêu, nên $s(x) = (x - t_q)^k$. Vì vậy $s = (x - \xi_m)_+^k$.

Vậy $K + k + 1$ B-spline sinh ra mọi hàm của @eq:linm-truncated-power, vốn tạo thành một cơ sở của không gian spline có số chiều $K + k + 1$. Chúng cũng nằm trong không gian đó. Một tập sinh gồm $K + k + 1$ vectơ trong một không gian có số chiều đó là một cơ sở, nên các B-spline độc lập tuyến tính.
:::

::: solution exr:linm-koenker
Mỗi khẳng định suy ra từ một phép đổi biến trong $F_\tau$.
1. $\rho_\tau(\lambda u) = \lambda \rho_\tau(u)$ với $\lambda > 0$, nên $F_\tau(\lambda b; \lambda y) = \lambda F_\tau(b; y)$, và $b$ là điểm cực tiểu với $y$ khi và chỉ khi $\lambda b$ là điểm cực tiểu với $\lambda y$.
2. $\rho_\tau(-u) = \rho_{1-\tau}(u)$, vì $-u(\tau - \mathbf{1}[-u < 0]) = u(1 - \tau - \mathbf{1}[u < 0])$ với $u \ne 0$. Vì vậy $F_\tau(-b; -y) = F_{1-\tau}(b; y)$.
3. $(y + X\gamma) - X(b + \gamma) = y - Xb$, nên $F_\tau(b + \gamma; y + X\gamma) = F_\tau(b; y)$.
4. $XA(A^{-1}b) = Xb$, nên $F_\tau(A^{-1}b; y, XA) = F_\tau(b; y, X)$.

Trong mỗi trường hợp, ánh xạ giữa hai tập điểm cực tiểu là một song ánh, nên một điểm cực tiểu của bài toán này cho một điểm cực tiểu của bài toán kia. Nếu $y_i = x_i^{\mathsf T}\beta + e_i$ với các sai số độc lập với $x_i$ và có hàm phân phối $G$, thì phân vị $\tau$ có điều kiện của $y$ tại $x$ là $x^{\mathsf T}\beta + G^{-1}(\tau)$. Khi có hệ số chặn, mọi đường phân vị có cùng hệ số góc và chỉ khác nhau một lượng $G^{-1}(\tau)$ ở hệ số chặn. Chúng song song. Các đường của @fig:linm-quantile có hệ số góc $-5.83$, $-7.10$ và $-8.86$, nên với các xe, độ phân tán của sai số thay đổi theo khối lượng, và mô hình với sai số độc lập không đúng.
:::

::: solution exr:linm-huber
Với $\lvert x \rvert > c$, $e^{-\rho_c(x)}/\sqrt{2\pi} = \varphi(c)\, e^{-c(\lvert x \rvert - c)}$, và $\int_c^\infty \varphi(c) e^{-c(x - c)}\, dx = \varphi(c)/c$. Vì vậy
$$ \int f_0 = (1 - \varepsilon) \Bigl( 2\Phi(c) - 1 + \frac{2\varphi(c)}{c} \Bigr) = (1 - \varepsilon) \Bigl( 1 + \frac{2\varphi(c)}{c} - 2\Phi(-c) \Bigr) , $$
bằng 1 đúng khi $\varepsilon/(1 - \varepsilon) = 2\varphi(c)/c - 2\Phi(-c)$. Vì $\rho_c(x) \le x^2/2$ nên $f_0 \ge (1 - \varepsilon)\varphi$. Vì vậy $h = (f_0 - (1 - \varepsilon)\varphi)/\varepsilon$ không âm với tích phân $(1 - (1 - \varepsilon))/\varepsilon = 1$, tức là một hàm mật độ. Hàm log hợp lý của $\mu$ là $n \log(1 - \varepsilon) - \frac{n}{2}\log(2\pi) - \sum_i \rho_c(x_i - \mu)$, nên ước lượng hợp lý cực đại cực tiểu hóa $\sum_i \rho_c(x_i - \mu)$. Đó là ước lượng của Huber. Với $c = 1.345$, $2\varphi(c)/c - 2\Phi(-c) = 0.0615$, nên $\varepsilon = 0.0615/1.0615 = 0.058$. Vì vậy ngưỡng cắt thông thường là cách phòng vệ tốt nhất trước mức nhiễm bẩn khoảng 6 phần trăm.
:::

::: solution exr:linm-poly-table
Các tổng bình phương phần dư và các số điều kiện sau ánh xạ khớp với bảng của @sec:linm-basis. Với độ chính xác kép, các số điều kiện thô ra $322$, $1.29 \cdot 10^5$, $5.53 \cdot 10^7$, $2.73 \cdot 10^{10}$, $1.32 \cdot 10^{13}$ và $6.86 \cdot 10^{15}$ với $d = 1$ đến 6, như trong bảng. Với $d = 7$ đến 10, chúng cho $4.51 \cdot 10^{18}$, $9.71 \cdot 10^{20}$, $5.2 \cdot 10^{23}$ và $1.58 \cdot 10^{27}$, so với $3.88 \cdot 10^{18}$, $2.30 \cdot 10^{21}$, $1.26 \cdot 10^{24}$ và $7.01 \cdot 10^{26}$. Từ $d = 7$ trở đi, $\kappa_2$ đã vượt quá $1/u \approx 9.0 \cdot 10^{15}$. Khi đó giá trị kỳ dị nhỏ nhất tính được có cỡ $u\, \sigma_1$ và không mang chữ số đúng nào, nên tỉ số tính được chỉ đúng về cỡ.
:::

::: solution exr:linm-lean
Bổ đề là `Submodule.sub_starProjection_mem_orthogonal`. Theo định nghĩa, thuộc `Kᗮ` có nghĩa là trực giao với mọi `w ∈ K`, nên khẳng định thứ hai là khẳng định thứ nhất áp dụng cho `w`.

```lean
import Mathlib.Analysis.InnerProductSpace.Projection.Basic

open scoped InnerProductSpace

example {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]
    (K : Submodule ℝ E) [K.HasOrthogonalProjection] (y : E) :
    y - K.starProjection y ∈ Kᗮ :=
  K.sub_starProjection_mem_orthogonal y

example {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]
    (K : Submodule ℝ E) [K.HasOrthogonalProjection] (y w : E) (hw : w ∈ K) :
    ⟪w, y - K.starProjection y⟫_ℝ = 0 :=
  K.sub_starProjection_mem_orthogonal y w hw
```

Với một ma trận thiết kế $X$ có hạng $p$, lấy `K` là không gian cột trong `EuclideanSpace ℝ (Fin n)`. Khi đó `K.starProjection y` là $Hy = \hat y$, và phần dư $y - \hat y$ trực giao với mọi cột.
:::

::: solution exr:linm-log-log
Với cả hai biến dự báo, $\log y = 10.110 - 0.6735 \log w - 0.3598 \log \text{hp}$, với $R^2 = 0.796$. Chỉ với $\log w$, $\log y = 11.515 - 1.0575 \log w$, với $R^2 = 0.765$. Trong mô hình khớp thứ hai, khối lượng tăng 1 phần trăm thì $y$ được nhân với $1.01^{-1.0575}$, tức giảm khoảng 1.05 phần trăm. Trong mô hình khớp thứ nhất, với mã lực cố định, mức giảm khoảng 0.67 phần trăm. Độ co giãn không phụ thuộc vào khối lượng, và đó là tính chất làm cho lôgarit trở thành thang đo tự nhiên ở đây.
:::

::: solution exr:linm-model-year
Với năm sản xuất, $\hat y = -13.719 - 6.4477\, x - 0.0050\, \text{hp} + 0.7487\, \text{year}$, với $\mathrm{RSS} = 4565.65$ và $R^2 = 0.808$, so với 0.706 khi không có năm sản xuất. Giờ đây mã lực gần như không đóng góp gì thêm. Khi bỏ nó, $\hat y = -14.347 - 6.6321\, x + 0.7573\, \text{year}$, với $\mathrm{RSS} = 4568.95$ và lại có $R^2 = 0.808$. Vì vậy tại một khối lượng cố định, mức tiết kiệm nhiên liệu tăng khoảng 0.76 dặm trên một galông mỗi năm. Mức tiết kiệm nhiên liệu trung bình tăng từ 17.69 với 29 xe của năm 1970 lên 32.0 với 30 xe của năm 1982, khoảng 1.19 mỗi năm. Sự khác biệt nằm ở khối lượng: khối lượng trung bình giảm từ 3373 xuống 2434 pound trong những năm này, và mô hình quy cho điều đó $6.63 \cdot 0.939 = 6.2$ dặm trên một galông, bên cạnh $12 \cdot 0.757 = 9.1$ từ các năm. Mô hình không khớp chính xác hai nhóm này, nên tổng 15.3 gần với giá trị quan sát 14.3 nhưng không bằng.
:::

::: solution exr:linm-quantile-fuel-use
Các đường là $-0.6359 + 1.5333\, x$, $-0.2709 + 1.6894\, x$ và $0.0004 + 1.9288\, x$, tính bằng galông trên 100 dặm. Có 38, 194 và 352 xe nằm dưới chúng. Đường trung vị có 3 xe nằm trên nó, và $194 \le 196 \le 197$. Khoảng cách giữa đường 0.9 và đường 0.1 là 1.43 tại 2000 pound và 2.61 tại 5000 pound. Theo dặm trên một galông, các đường xích lại gần nhau với các xe nặng, còn theo mức tiêu thụ nhiên liệu thì chúng tách xa nhau. Các độ phân tán ở @sec:linm-diagnostics cho thấy cùng sự đảo ngược đó: trên thang $100/y$, các xe nặng có mức tiêu thụ nhiên liệu cao phân tán nhiều nhất. Đường dốc nhất giờ là đường 0.9, ứng với các xe tiêu thụ nhiều nhiên liệu nhất so với khối lượng của chúng.
:::
