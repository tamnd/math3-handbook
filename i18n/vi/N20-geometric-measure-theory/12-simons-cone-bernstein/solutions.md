---
title: "Lời giải"
source: content/N20-geometric-measure-theory/12-simons-cone-bernstein/solutions.md
source_hash: "835bc371"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:scon-opening
1. Đó là $\{ \lvert x \rvert = 1, \, 0 < \lvert y \rvert < 1 \}$, tích của một đường tròn và một hình tròn bỏ đi tâm của nó. Diện tích là $2\pi \cdot \pi = 2\pi^2$. Công thức cho cùng kết quả: $(2\pi)^2 \int_0^1 v \, dv = 2 \pi^2$.
2. Trọng số $(uv)^k$ được nhân với $\lambda^{2k}$ và độ dài được nhân với $\lambda$. Mặt $M_\gamma$ có số chiều $2k + 1$, nên diện tích của nó thay đổi theo cùng cách.
3. Chi phí là $\int_0^1 v \, dv = \frac12$. Số này lớn hơn $0.4714$. Vậy đoạn thẳng này không thắng được đường chéo.
:::

::: answer chk:scon-second-variation
1. Các độ cong chính là $\frac1R$ theo hướng vòng quanh trục và $0$ theo hướng dọc trục. Vậy $H = \frac1R$ và $\lvert A \rvert^2 = \frac{1}{R^2}$.
2. Ở đó $A = 0$, nên vế trái của @eq:scon-stability bằng $0$.
3. Ở đây $n = 6$, nên nón ổn định khi và chỉ khi $c \le \frac94$.
:::

::: answer chk:scon-simons-identity
1. Trên mặt cầu, $\nu = x$ là pháp tuyến ngoài. Gradient của $x_j$ dọc theo mặt cầu là $e_j - x_j x$, nên $\delta_i x_j = e_i \cdot e_j - x_i x_j$. Do đó $\Delta x_j = - \delta_i (x_i x_j) = -(\delta_i x_i) x_j = -(n-1) x_j$, và $\lvert A \rvert^2 = n - 1$. Với một $H$ tổng quát, chứng minh cho $\Delta \nu_j = \delta_j H - \lvert A \rvert^2 \nu_j$. Trên mặt cầu, $H$ là hằng, nên hạng tử mới bằng $0$.
2. Đạo hàm theo hướng bán kính là $\delta_1 A_{1b} = - \frac1r A_{1b}$, và $A_{1b} = 0$ vì $\nu$ là hằng trên mỗi tia.
3. Vế trái bằng $0$, nên $\lvert \nabla A \rvert^2 = \lvert A \rvert^4$, cũng là một hằng số.
:::

::: answer chk:scon-stable-cones
1. Chỉ ở chỗ dùng @lem:scon-cone-gradient. Bất đẳng thức @eq:scon-difference đúng với mọi siêu mặt cực tiểu ổn định và mọi hàm Lipschitz $\rho$ có giá compact.
2. Nó phải lớn hơn $\bigl( \frac{n-5}{2} \bigr)^2 = \frac94$. Ta chỉ có $2$.
3. Ở đây $\frac{5-n}{2} = -1$. Ta cần $-1 < a < \sqrt2$ và $-\sqrt2 < b < -1$. Chẳng hạn $a = 0$ và $b = -1.2$.
:::

::: answer chk:scon-regularity
1. Khi đó định lý về phép giảm số chiều áp dụng được trong số chiều $k$ này với $N = k$, và nó nói rằng tập kỳ dị của nón là rời rạc. Vậy nón trơn ở ngoài đỉnh, và đó là điều @thm:scon-stable-cones cần.
2. Nó bằng $0$, vì số chiều không quá $n - 8 < n - 7$.
3. Theo phần 2, tập $\operatorname{sing} E$ không có điểm giới hạn nào. Nó là một nón. Một điểm $x \ne 0$ trong nó sẽ cho cả tia đi qua $x$, và mỗi điểm của tia là một điểm giới hạn.
:::

::: answer chk:scon-simons-cone
1. Dấu của $\operatorname{div} \xi$. Ở gần nón, nó dương trong $E$ và âm ở ngoài. Khi đó vế phải của @eq:scon-flux không bị chặn bởi $C \varepsilon^{n-1}$.
2. Hàm cắt $\zeta_\varepsilon$ bỏ đi một hình cầu. Sai số là tích phân của $\lvert \nabla \zeta_\varepsilon \rvert$, không quá $\frac{C}{\varepsilon} \cdot \varepsilon^n$, và nó tiến tới $0$.
3. Ở đây $s = 1$, $p = 0$ và $\lvert \nabla f \rvert = 1$. Vậy $\operatorname{div} \xi = 1 \cdot 1 \cdot 3 = 3$. Thật ra $\xi = \frac{x}{\lvert x \rvert}$ trên $y = 0$, và trong $\mathbb{R}^4$, trường này có divergence $3$ ở đó.
:::

::: answer chk:scon-bernstein
1. Nếu $x_n < u(x')$, thì $x_n - t < u(x')$. Vậy $E - te \subset E$ với mọi $t > 0$. Phép đổi tỉ lệ chỉ thay đổi $t$, và một bao hàm sai khác các tập có độ đo không được giữ lại khi qua giới hạn trong $L^1_{\mathrm{loc}}$.
2. Pháp tuyến là $\nu = e_1$, nên $w = \nu \cdot e = 0$. Đây là Trường hợp 2.
3. Khi đó ma trận $B$ không có cận dưới dương cho các trị riêng của nó, và $v$ không nhất thiết bị chặn. Định lý Liouville cần cả hai điều này.
:::

::: answer chk:scon-recent
1. Nếu bỏ đi đỉnh, nó không đầy đủ, vì một tia đi tới đỉnh trong thời gian hữu hạn. Nếu kể cả đỉnh, nó không phải là một siêu mặt trơn.
2. Tích $M \times \mathbb{R}^2$. Nó đầy đủ, cực tiểu và không phải là một siêu phẳng. Nếu $w > 0$ là nghiệm của $\Delta w + \lvert A \rvert^2 w = 0$ trên $M$, thì cũng hàm đó dùng được trên tích (@exr:scon-graphs-stable). Với các mặt trong @fig:scon-foliation còn có một lý do thứ hai: tích là biên của một tập cực tiểu hóa theo @lem:mnsr-product.
3. Các kết quả của Mazet, của Hong, Li và Wang, và của Chodosh, Mantoulidis, Schulze và Wang.
:::

::: answer chk:scon-computing
1. Mỗi đường đi là một đường gấp khúc trong góc phần tư kết thúc trên một trục, và chi phí của nó được tính chính xác, chỉ trừ sai số làm tròn. Vậy nó là một trong các đường cong của cận dưới đúng.
2. Không. Nó chỉ cho thấy rằng không đường đi nào trên lưới này rẻ hơn. Bước 4 tìm ra một đường cong có chi phí $0.28281$.
3. Theo @eq:scon-eigenvalue, $\lambda_1(R) = 4 - 5 + \bigl( \frac{\pi}{\log R} \bigr)^2$. Số này âm với $\log R > \pi$, tức là $R > e^\pi = 23.14$.
:::

## Bài tập

::: solution exr:scon-torus-cone
Ở đây $k = 1$ và $2 \omega_2 = 2\pi$. Phần nằm trong hình cầu đơn vị ứng với đường chéo có $0 < t < \frac{1}{\sqrt2}$. Theo @prop:scon-weight, diện tích là
$$ 4\pi^2 \int_0^{1/\sqrt2} t^2 \sqrt2 \, dt = 4 \pi^2 \cdot \frac{\sqrt2}{3 \cdot 2 \sqrt2} = \frac{2\pi^2}{3} = 6.5797 . $$
Một đĩa phẳng ba chiều có diện tích $\frac{4\pi}{3} = 4.1888$, và thương là $\frac\pi2$.
:::

::: solution exr:scon-cylinder-sphere
Với mặt cầu, tất cả $n - 1$ độ cong chính đều là $\frac1R$ với pháp tuyến ngoài. Vậy $H = \frac{n-1}{R}$ và $\lvert A \rvert^2 = \frac{n-1}{R^2}$.

Trên mặt trụ, pháp tuyến ngoài tại $(x, y)$ là $\bigl( \frac{x}{R}, 0 \bigr)$. Theo $p$ hướng của mặt cầu, đạo hàm của nó là $\frac1R$ nhân với hướng đó, và theo $q$ hướng của $\mathbb{R}^q$, đạo hàm bằng $0$. Vậy $H = \frac pR$ và $\lvert A \rvert^2 = \frac{p}{R^2}$.
:::

::: solution exr:scon-plane
Đặt $r = \lvert x \rvert$. Hàm này thuộc lớp $C^1_c$, và $A = 0$. Gradient có độ dài $4 r (1 - r^2)$. Với $\tau = r^2$, ta có
$$ Q(\varphi) = 2\pi \int_0^1 16 r^2 (1 - r^2)^2 \, r \, dr = 16 \pi \int_0^1 \tau (1 - \tau)^2 \, d\tau = \frac{16 \pi}{12} = \frac{4\pi}{3} . $$
Diện tích của đồ thị của $t \varphi$ trên hình tròn đơn vị là $\int \sqrt{1 + t^2 \lvert \nabla \varphi \rvert^2}$. Đạo hàm bậc hai của nó tại $t = 0$ là $\int \lvert \nabla \varphi \rvert^2$, cùng một số.
:::

::: solution exr:scon-diagonal-cost
Đường chéo tốn $\int_0^1 t^{2k} \sqrt2 \, dt = \frac{\sqrt2}{2k+1}$. Trên đoạn thẳng, $u = 1$, nên nó tốn $\int_0^1 v^k \, dv = \frac{1}{k+1}$. Đường chéo rẻ hơn khi và chỉ khi $\sqrt2 (k+1) < 2k+1$, tức là $\sqrt2 - 1 < (2 - \sqrt2) k$, hay $k > \frac{1}{\sqrt2}$. Điều này đúng với mọi $k \ge 1$.
:::

::: solution exr:scon-catenoid-unstable
Biên dạng là đường cong cách trục một khoảng $\cosh t$ ở độ cao $t$. Độ cong của nó là $\frac{\cosh t}{(1 + \sinh^2 t)^{3/2}} = \frac{1}{\cosh^2 t}$. Pháp tuyến của mặt tạo với mặt phẳng nằm ngang một góc có cosin là $\frac{1}{\cosh t}$. Vậy độ cong chính theo hướng của đường tròn là $\frac{1}{\cosh t} \cdot \frac{1}{\cosh t}$. Biên dạng uốn ra xa trục còn đường tròn uốn về phía trục, nên hai độ cong trái dấu. Do đó $H = 0$ và $\lvert A \rvert^2 = \frac{2}{\cosh^4 t}$.

Các đạo hàm của tham số hóa theo $t$ và $\alpha$ trực giao, và cả hai có độ dài $\cosh t$. Vậy phần tử diện tích là $\cosh^2 t \, dt \, d\alpha$. Với một hàm $\varphi$ chỉ phụ thuộc vào $t$, ta có $\lvert \nabla \varphi \rvert^2 = \frac{\varphi'^2}{\cosh^2 t}$ và
$$ Q(\varphi) = 2\pi \int_{\mathbb{R}} \varphi'^2 - \frac{2}{\cosh^2 t} \, \varphi^2 \, dt . $$
Đặt $\varphi = 1$ với $\lvert t \rvert \le 1$, $\varphi = 2 - \lvert t \rvert$ với $1 \le \lvert t \rvert \le 2$ và $\varphi = 0$ ở những nơi khác. Hạng tử thứ nhất cho $2$. Hạng tử thứ hai ít nhất bằng $\int_{-1}^1 \frac{2}{\cosh^2 t} \, dt = 4 \tanh 1 = 3.046$. Vậy $Q(\varphi) < 0$. Hàm này là Lipschitz với giá compact, và Mục 12.2 cho phép dùng các hàm như vậy trong phép thử. Mặt dây xích không ổn định.
:::

::: solution exr:scon-graphs-stable
Cho $\varphi \in C_c^1(M)$ và đặt $\eta = \varphi / w$. Khi đó $\nabla \varphi = \eta \nabla w + w \nabla \eta$ và
$$ \lvert \nabla \varphi \rvert^2 = w^2 \lvert \nabla \eta \rvert^2 + \eta^2 \lvert \nabla w \rvert^2 + 2 w \eta \, \nabla w \cdot \nabla \eta = w^2 \lvert \nabla \eta \rvert^2 + \nabla w \cdot \nabla (w \eta^2) . $$
Tích phân từng phần cho $\int_M \nabla w \cdot \nabla (w \eta^2) = - \int_M w \eta^2 \Delta w = \int_M \lvert A \rvert^2 \varphi^2$. Vậy $Q(\varphi) = \int_M w^2 \lvert \nabla \eta \rvert^2 \ge 0$.

Đồ thị của một nghiệm $u$ là một siêu mặt thuộc lớp $C^\infty$ theo @thm:mnsr-graph-minimizes và @thm:mnsr-lipschitz-smooth, và nó là cực tiểu. Hàm $w = \nu \cdot e_n = \frac{1}{\sqrt{1 + \lvert \nabla u \rvert^2}}$ với pháp tuyến hướng lên là dương. Nó thỏa mãn phương trình theo @eq:scon-translation.
:::

::: solution exr:scon-product-cone
Các điểm là $r (a \sigma, b \tau)$ với $r > 0$, $\sigma \in S^p$ và $\tau \in S^q$. Trường $\nu = (b \sigma, -a \tau)$ là một trường vectơ đơn vị. Nó trực giao với tia, vì $ab - ab = 0$, và với các hướng của cả hai mặt cầu. Theo hướng của mặt cầu thứ nhất, một thay đổi $\dot\sigma$ dời điểm đi $r a \dot\sigma$ và dời pháp tuyến đi $b \dot\sigma$. Vậy có $p$ độ cong chính $\frac{b}{ra}$. Tương tự, có $q$ độ cong chính $-\frac{a}{rb}$, và một độ cong chính bằng $0$. Vậy
$$ H = \frac1r \Bigl( \frac{p b}{a} - \frac{q a}{b} \Bigr) , $$
và $H = 0$ khi và chỉ khi $p b^2 = q a^2$. Cùng với $a^2 + b^2 = 1$, điều này cho $a = \sqrt{\frac{p}{p+q}}$ và $b = \sqrt{\frac{q}{p+q}}$.
:::

::: solution exr:scon-product-curvature
Theo lời giải trước, $\lvert A \rvert^2 = \frac{1}{r^2} \bigl( p \frac{b^2}{a^2} + q \frac{a^2}{b^2} \bigr)$. Với nón cực tiểu, $\frac{b^2}{a^2} = \frac qp$. Vậy biểu thức trong ngoặc bằng $q + p$.
:::

::: solution exr:scon-seven
Ở đây $n = p + q + 2 = 8$ và $c = p + q = 6$. Vì $6 \le \frac{25}{4}$, cả năm nón đều ổn định theo @prop:scon-cone-stability: $(p, q) = (1, 5), (2, 4), (3, 3), (4, 2), (5, 1)$.

Câu trả lời không cho thấy những nón nào trong số đó có diện tích nhỏ nhất. Tính ổn định chỉ so sánh nón với các biến đổi nhỏ ở ngoài đỉnh. Với $p = q = 3$, trường của Mục 12.6 cho diện tích nhỏ nhất. Với các nón khác, trường này không phải là một dạng định cỡ, và tính ổn định không quyết định câu hỏi.
:::

::: solution exr:scon-hardy
Trên mỗi tia, viết $\varphi = r^{(3-n)/2} \psi(\log r)$. Phép tính trước @eq:scon-radial cho $\int \varphi_r^2 \, r^{n-2} dr = \int \psi'^2 + \frac{(n-3)^2}{4} \psi^2 \, ds$, và $\int \frac{\varphi^2}{r^2} \, r^{n-2} dr = \int \psi^2 \, ds$. Vì $\lvert \nabla \varphi \rvert \ge \lvert \varphi_r \rvert$, lấy tích phân trên $\Sigma$ ta được bất đẳng thức.

*Hằng số tốt nhất.* Lấy $\psi(s/L)$ không phụ thuộc vào $\sigma$. Thương của hai tích phân là $\frac{(n-3)^2}{4} + L^{-2} \frac{\int \psi'^2}{\int \psi^2}$, và số này tiến tới $\frac{(n-3)^2}{4}$ khi $L \to \infty$.

*Dấu bằng.* Nó cần $\psi' = 0$ trên hầu hết mọi tia, nên $\psi$ là hằng ở đó. Giá là compact, nên $\psi = 0$.

Lũy thừa cần tìm là $r^{(3-n)/2}$, khi $\psi$ là hằng. Nó không được phép làm hàm thử, vì $\int \frac{\varphi^2}{r^2}$ phân kỳ tại $0$ và tại $\infty$ như $\int \frac{dr}{r}$.
:::

::: solution exr:scon-catenoid-identity
Chọn các trục tại một điểm sao cho $\nu = e_3$ và $e_1$, $e_2$ là các phương chính. Khi đó $A_{11} = \kappa$, $A_{22} = -\kappa$ và $A_{12} = 0$. Đặt $\alpha = \delta_1 A_{11}$ và $\beta = \delta_2 A_{22}$. Đạo hàm của $A_{ii} = 0$, cùng với $\delta_c A_{33} = 0$ từ Bước 2 trong chứng minh của @thm:scon-simons-identity, cho $\delta_1 A_{22} = - \alpha$ và $\delta_2 A_{11} = -\beta$. Theo phương trình Codazzi, thứ tự của các chỉ số không quan trọng. Vậy trong tám phần tử, bốn phần tử là $\pm \alpha$ và bốn phần tử là $\pm \beta$, và $\lvert \nabla A \rvert^2 = 4 (\alpha^2 + \beta^2)$.

Hai thành phần của $\frac12 \nabla \lvert A \rvert^2$ là $\kappa \delta_1 A_{11} - \kappa \delta_1 A_{22} = 2 \kappa \alpha$ và $-2 \kappa \beta$. Ta chia cho $\lvert A \rvert = \sqrt2 \, \lvert \kappa \rvert$ và được $\bigl\lvert \nabla \lvert A \rvert \bigr\rvert^2 = 2 (\alpha^2 + \beta^2)$. Đây chính là khẳng định cần chứng minh.

*Mặt dây xích.* Viết $S = \frac{1}{\cosh t}$ và $T = \tanh t$. Khi đó $S' = -ST$ và $T' = S^2$. Ta có $\lvert A \rvert = \sqrt2 S^2$. Theo @exr:scon-catenoid-unstable, $\lvert \nabla f \rvert^2 = S^2 f'^2$ và $\Delta f = S^2 f''$ với một hàm $f$ của $t$. Vậy $\lvert \nabla A \rvert^2 = 2 S^2 \bigl( 2 \sqrt2 S^2 T \bigr)^2 = 16 S^6 T^2$. Ta cũng có $(S^4)' = -4 S^4 T$ và $(S^4)'' = 16 S^4 T^2 - 4 S^6$. Vậy
$$ \frac12 \Delta \lvert A \rvert^2 = S^2 (S^4)'' = 16 S^6 T^2 - 4 S^8 = \lvert \nabla A \rvert^2 - \lvert A \rvert^4 . $$
:::

::: solution exr:scon-log-cutoff
Trừ đi một hằng số để có $u(0) = 0$. Đồ thị $M$ là đóng trong $\mathbb{R}^3$, ổn định theo @exr:scon-graphs-stable, và là biên của một tập cực tiểu hóa theo @thm:mnsr-graph-minimizes. Vậy $\mathcal{H}^2(M \cap B(0, \rho)) \le C \rho^2$ với mọi $\rho$ theo @prop:mnsr-density.

Hàm $\varphi$ là Lipschitz với giá compact trong $M$. Vì $\lvert \nabla r \rvert \le 1$ trên $M$, ta có $\lvert \nabla \varphi \rvert \le \frac{1}{r \log R}$ với $R < r < R^2$ và $\nabla \varphi = 0$ ở những nơi khác. Chia vành thành các vành $2^i R \le r < 2^{i+1} R$ với $0 \le i \le \frac{\log R}{\log 2}$. Mỗi vành trong số đó cho không quá
$$ \frac{1}{(2^i R)^2 \log^2 R} \cdot C (2^{i+1} R)^2 = \frac{4C}{\log^2 R} . $$
Vậy bất đẳng thức ổn định cho
$$ \int_{M \cap B(0, R)} \lvert A \rvert^2 \le \int_M \lvert \nabla \varphi \rvert^2 \le \frac{4C}{\log^2 R} \Bigl( \frac{\log R}{\log 2} + 1 \Bigr) . $$
Vế phải tiến tới $0$ khi $R \to \infty$. Do đó $A = 0$ và $\nu$ là hằng trên mặt liên thông $M$. Gradient của $u$ được xác định bởi $\nu$, nên nó là hằng.
:::

::: solution exr:scon-least-cost
Chương trình `GridLeast` với tầm với $6$ cho các chi phí sau:

| $N$ | $k = 1$ | $k = 2$ | $k = 3$ |
|---|---|---|---|
| $20$ | $0.46298$ | $0.28284$ | $0.20203$ |
| $40$ | $0.46282$ | $0.28284$ | $0.20203$ |
| $80$ | $0.46279$ | $0.28284$ | $0.20203$ |

Với $k = 1$, phương trình của đường cong cho $0.46268$. Các hiệu là $0.00030$, $0.00014$ và $0.00011$. Chúng không tiến tới $0$ nếu chỉ $N$ tăng, vì một đường đi chỉ dùng hữu hạn hướng. Tầm với cũng phải tăng. Với $k = 2$, lưới trả về đường chéo, và đường cong rẻ hơn $0.00003$. Với $k = 3$, đường chéo là tốt nhất.
:::

::: solution exr:scon-field-three
Với $k = 3$, biểu thức trong ngoặc của @eq:scon-divergence-field là $3 s^2 - 12 p = 3 (s^2 - 4p) = 3 (u^2 - v^2)^2$. Ta nhân với $(u^2 - v^2) s$.

Ở gần một điểm của nón khác $0$, hàm $\lvert \nabla f \rvert$ là dương và trơn. Vậy $\operatorname{div} \xi$ triệt tiêu ở đó như lũy thừa bậc ba của khoảng cách tới nón, và nó đổi dấu trên nón.
:::

::: solution exr:scon-exponents
Đặt $m = \frac{5-n}{2}$. Nếu $a > m > b$ với $a < \sqrt2$ và $b > -\sqrt2$, thì $-\sqrt2 < m < \sqrt2$. Đây là $\lvert n - 5 \rvert < 2\sqrt2$. Nếu $-\sqrt2 < m < \sqrt2$, thì $a = \frac{m + \sqrt2}{2}$ và $b = \frac{m - \sqrt2}{2}$ có các tính chất cần tìm.

Bất đẳng thức $n - 2 > \frac{(n-3)^2}{4}$ là $4n - 8 > n^2 - 6n + 9$, tức là $n^2 - 10 n + 17 < 0$, hay $(n-5)^2 < 8$. Đây cũng là điều kiện đó.
:::

::: solution exr:scon-field-fails
Với $k = 2$, biểu thức trong ngoặc của @eq:scon-divergence-field là $2 s^2 - 9p$. Với $\tau = \frac{u^2}{v^2}$, nó là $v^4 \bigl( 2 (\tau+1)^2 - 9 \tau \bigr) = v^4 (2\tau - 1)(\tau - 2)$. Nó âm khi và chỉ khi $\frac12 < \tau < 2$. Vậy dấu là sai với $\frac{1}{\sqrt2} < \frac{\lvert x \rvert}{\lvert y \rvert} < \sqrt2$, trừ trên nón, nơi divergence bằng $0$. Ở ngoài miền này, dấu là đúng.

Không trường nào khác có thể sửa được chứng minh. Giả sử một trường vectơ đơn vị thuộc lớp $C^1$ trên $\mathbb{R}^6 \setminus \{0\}$ là pháp tuyến ngoài trên nón và có $\operatorname{div} \le 0$ trong $E$ và $\ge 0$ ở ngoài. Khi đó chứng minh của @thm:scon-simons cho thấy rằng $E$ là một tập cực tiểu hóa chu vi. Nhưng điều này sai theo @cor:scon-sharp.
:::

::: solution exr:scon-lean
Hiệu của hai vế, nhân với $4$, là $4n - 8 - (n-3)^2 = (n - 3)(7 - n) + 4$. Với $3 \le n \le 7$, tích này ít nhất bằng $0$, nên hiệu là dương. Với $n = 8$, khẳng định sẽ là $6 > \frac{25}{4}$, điều này sai.

```lean
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Basic.Real.Basic

/-- The cone over a product of spheres fails the stability test for `3 ≤ n ≤ 7`. -/
theorem scon_test (n : ℝ) (h3 : 3 ≤ n) (h7 : n ≤ 7) : (n - 3) ^ 2 / 4 < n - 2 := by
  nlinarith [mul_nonneg (sub_nonneg.mpr h3) (sub_nonneg.mpr h7)]

/-- For `n = 8` the test is passed. -/
theorem scon_test_eight : ¬ ((8 - 3 : ℝ) ^ 2 / 4 < 8 - 2) := by
  norm_num
```
:::

::: solution exr:scon-ssy
Đặt $m = n - 1$.

*Phần 1.* Tại một điểm có $A \ne 0$, chọn các trục sao cho $\nu = e_n$ và ma trận của $A$ là ma trận đường chéo với các phần tử $\kappa_a$. Với các chỉ số nhỏ hơn $n$, đặt $D_{ca} = \delta_c A_{aa}$. Khi đó $\lvert A \rvert \, \delta_c \lvert A \rvert = \sum_a \kappa_a D_{ca}$, nên theo bất đẳng thức Cauchy-Schwarz, $\bigl\lvert \nabla \lvert A \rvert \bigr\rvert^2 \le \sum_{c, a} D_{ca}^2$.

Đạo hàm của $A_{ii} = 0$ cho $D_{cc} = - \sum_{a \ne c} D_{ca}$, vì $\delta_c A_{nn} = 0$. Vậy $D_{cc}^2 \le (m-1) \sum_{a \ne c} D_{ca}^2$, và
$$ \bigl\lvert \nabla \lvert A \rvert \bigr\rvert^2 \le m \, Z, \qquad Z = \sum_{c} \sum_{a \ne c} D_{ca}^2 . $$
Trong $\lvert \nabla A \rvert^2$, các phần tử $\delta_c A_{ab}$ với $a = b$ cho $\sum_{c,a} D_{ca}^2$. Với $a \ne b$, phương trình Codazzi cho $\delta_a A_{ab} = D_{ba}$ và $\delta_b A_{ab} = D_{ab}$. Vậy các phần tử với $a \ne b$ và $c \in \{a, b\}$ cho $2Z$. Do đó $\lvert \nabla A \rvert^2 \ge \bigl\lvert \nabla \lvert A \rvert \bigr\rvert^2 + 2Z \ge \bigl( 1 + \frac2m \bigr) \bigl\lvert \nabla \lvert A \rvert \bigr\rvert^2$.

*Phần 2.* Đặt $h = \sqrt{\lvert A \rvert^2 + \delta}$ như trong chứng minh của @prop:scon-cone-inequality. Bất đẳng thức @eq:scon-difference không dùng việc $M$ là một nón. Ở nơi $A \ne 0$, ta có $\lvert \nabla h \rvert \le \bigl\lvert \nabla \lvert A \rvert \bigr\rvert$, và ở nơi $A = 0$, ta có $\nabla h = 0$. Vậy phần 1 và @eq:scon-difference với $\rho = \zeta^2$ cho
$$ \frac2m \int_M \lvert \nabla h \rvert^2 \zeta^4 \le \int_M h^2 \lvert \nabla \zeta^2 \rvert^2 = 4 \int_M h^2 \zeta^2 \lvert \nabla \zeta \rvert^2 . $$
Bây giờ ta thử tính ổn định với $\varphi = h \zeta^2$:
$$ \int_M \lvert A \rvert^2 h^2 \zeta^4 \le 2 \int_M \lvert \nabla h \rvert^2 \zeta^4 + 8 \int_M h^2 \zeta^2 \lvert \nabla \zeta \rvert^2 \le (4m + 8) \int_M h^2 \zeta^2 \lvert \nabla \zeta \rvert^2 . $$
Cho $\delta \to 0$ và dùng bất đẳng thức Cauchy-Schwarz ở vế phải:
$$ \int_M \lvert A \rvert^4 \zeta^4 \le (4m + 8) \Bigl( \int_M \lvert A \rvert^4 \zeta^4 \Bigr)^{1/2} \Bigl( \int_M \lvert \nabla \zeta \rvert^4 \Bigr)^{1/2} . $$
Vậy khẳng định đúng với $C = 16 (m+2)^2 = 16 (n+1)^2$. Theo phép xấp xỉ trong Mục 12.2, nó cũng đúng với các hàm Lipschitz $\zeta \ge 0$ có giá compact trong $M$.

*Phần 3.* Đặt $\zeta = 1$ với $r \le R$, $\zeta = 2 - \frac rR$ với $R \le r \le 2R$ và $\zeta = 0$ với $r \ge 2R$. Vì $M$ là đóng, $\zeta$ có giá compact trong $M$. Ta cũng có $\lvert \nabla \zeta \rvert \le \frac1R$, nên
$$ \int_{M \cap B(0, R)} \lvert A \rvert^4 \le \frac{C'}{R^4} \, \mathcal{H}^{n-1}(M \cap B(0, 2R)) \le C'' R^{n-5} . $$
Với $n \le 4$, số này tiến tới $0$ khi $R \to \infty$, nên $A = 0$. Trên một thành phần liên thông $M'$, pháp tuyến là hằng, nên $M'$ nằm trong một siêu phẳng $P$ và là mở trong nó. Tập $M'$ cũng là đóng: một điểm giới hạn $x$ của $M'$ nằm trong $M$, và một lân cận liên thông của $x$ trong $M$ gặp $M'$. Vậy $M' = P$.
:::
