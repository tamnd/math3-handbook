---
title: "Lực ở gần giả thuyết"
source: content/P7-mathematical-statistics/10-contiguity/07-cgla-power.md
source_hash: "01f76399"
translator: agent
reviewed_by: ""
---

Mục này so sánh các kiểm định qua lực của chúng ở gần giả thuyết. Mục này cũng chứng minh hai công thức mà P2 nêu ra không kèm chứng minh.

Các tham số có dạng $\theta_0 + h/\sqrt n$ được gọi là **giả thuyết đối địa phương**. Nếu lực của các kiểm định $\phi_n$ tại $\theta_0 + h/\sqrt n$ tiến tới $\pi(h)$ với mọi $h$, thì $\pi$ là **hàm lực tiệm cận** của chúng.

::: theorem thm:cgla-slope (Hệ số góc và lực) {lean="none: dựa trên thm:cgla-lan"}
Cho mô hình có tính chuẩn tiệm cận địa phương tại $\theta_0 \in \mathbb{R}^k$, với hàm điểm $s$. Cho $T_n$ là các thống kê thực thỏa mãn
$$ \sqrt n \, (T_n - \mu_0) = \frac{1}{\sqrt n} \sum_{i=1}^n \psi(X_i) + o_P(1) \quad \text{dưới } \theta_0 , $$ {#eq:cgla-influence}
trong đó $E_{\theta_0} \psi = 0$ và $\tau^2 = E_{\theta_0} \psi^2 \in (0, \infty)$. Cho $0 < \alpha < 1$, và giả sử kiểm định bác bỏ nếu $\sqrt n \, (T_n - \mu_0) > k_n$, với $k_n \to \tau z_\alpha$ theo xác suất dưới $\theta_0$. Khi đó kích thước của kiểm định tại $\theta_0$ tiến tới $\alpha$, và với $h_n \to h$, lực tại $\theta_0 + h_n/\sqrt n$ tiến tới
$$ \Phi( c^{\mathsf T} h - z_\alpha ) , \qquad c = \frac{E_{\theta_0} [ \psi \, s ]}{\tau} \in \mathbb{R}^k . $$ {#eq:cgla-slope}
:::

::: proof
Theo phần 2 của @cor:cgla-linear, dưới $\theta_0 + h_n/\sqrt n$, vế trái của @eq:cgla-influence hội tụ tới $N(\tau c^{\mathsf T} h, \tau^2)$. Các phân phối này liền kề với các phân phối dưới $\theta_0$. Vậy dưới các tham số đó ta cũng có $k_n \to \tau z_\alpha$ theo xác suất, do khẳng định 4 của @thm:cgla-first-lemma. Theo @thm:wconv-slutsky, lực tiến tới $P(\tau c^{\mathsf T} h + \tau Z > \tau z_\alpha)$ với $Z \sim N(0, 1)$. Khi $h_n = 0$, số này là $\alpha$.
:::

Vectơ $c$ được gọi là *hệ số góc* của kiểm định. Số $k_n$ có thể chứa một ước lượng: $k_n = \hat\tau_n z_\alpha$ với $\hat\tau_n \to \tau$. Nếu các $k_n$ là các số và kích thước của kiểm định tiến tới $\alpha$, thì $k_n \to \tau z_\alpha$, vì phân phối giới hạn có mật độ dương.

Theo bất đẳng thức Cauchy-Schwarz, $c^{\mathsf T} h \le (h^{\mathsf T} I h)^{1/2}$. Với một tham số thực, không hệ số góc nào lớn hơn $\sqrt I$, và khi $I > 0$, thống kê $\Delta_n$ có hệ số góc này.

::: example ex:cgla-sign-slope (Trung bình và dấu)
Với $N(\theta, 1)$ tại $\theta_0 = 0$, trung bình có $\psi(x) = x$ và hệ số góc $1 = \sqrt I$. Tỉ lệ các giá trị dương có $\psi = \mathbf{1}\{x > 0\} - \frac12$, $\tau = \frac12$ và hệ số góc $2 \varphi_0(0) = 0.7979$, như trong @ex:cgla-sign. Để đạt cùng một lực, kiểm định dấu cần số dữ liệu gấp $1/0.7979^2 = 1.57$ lần, vì $h = \sqrt n \, \theta$.
:::

## Từ hệ số góc đến cỡ mẫu

Hiệu quả trong @def:perm-are là một giới hạn của các cỡ mẫu nhỏ nhất. Bổ đề tiếp theo tìm giới hạn này mà không cần tỉ số hợp lý.

Với mỗi $\theta$ trong $[0, \bar\theta)$ và mỗi $n \ge n_0$, cho mẫu cỡ $n$ có phân phối $P_{n, \theta}$. Cho $\mu$ và $\tau$ là các hàm thực của $\theta$, và cho $T_n$ và $\hat\tau_n > 0$ là các thống kê. Kiểm định bác bỏ giả thuyết $\theta = 0$ nếu
$$ S_n = \sqrt n \, \frac{T_n - \mu(0)}{\hat\tau_n} > k_n , $$ {#eq:cgla-studentized}
trong đó $k_n$ là số nhỏ nhất sao cho kích thước của kiểm định không vượt quá $\alpha$. Số này tồn tại, vì $P_{n, 0}(S_n > x)$ liên tục phải theo $x$.

::: lemma lem:cgla-sample-sizes (Các cỡ mẫu nhỏ nhất) {lean="none: Mathlib không có kiểm định và hàm lực"}
Cho $0 < \alpha < \beta < 1$. Giả sử:

1. với mỗi $n$, $P_{n, \theta} \to P_{n, 0}$ theo biến phân toàn phần khi $\theta \downarrow 0$;
2. với mọi dãy $\theta_n \ge 0$ có $\theta_n \to 0$, dưới $P_{n, \theta_n}$,
$$ \sqrt n \, \frac{T_n - \mu(\theta_n)}{\tau(\theta_n)} \Rightarrow N(0, 1) \quad \text{và} \quad \frac{\hat\tau_n}{\tau(0)} \to 1 \text{ theo xác suất} ; $$
3. hàm $\tau$ liên tục tại $0$ với $\tau(0) > 0$, và hàm $\mu$ có đạo hàm phải $\mu'(0) > 0$.

Gọi $n(\theta)$ là số $n \ge n_0$ nhỏ nhất sao cho kiểm định có lực ít nhất $\beta$ tại $\theta$. Khi đó $n(\theta)$ hữu hạn với $\theta > 0$ đủ nhỏ, và
$$ \theta^2 \, n(\theta) \to \big( z_\alpha + \Phi^{-1}(\beta) \big)^2 \, \frac{\tau(0)^2}{\mu'(0)^2} , \qquad \theta \downarrow 0 . $$ {#eq:cgla-sample-size}
:::

::: proof
*Các giá trị tới hạn.* Với $\theta_n = 0$, điều kiện 2 cho ta $S_n \Rightarrow N(0, 1)$. Với $\delta > 0$, giá trị tới hạn $z_\alpha + \delta$ cho một kích thước của kiểm định có giới hạn nhỏ hơn $\alpha$, còn $z_\alpha - \delta$ cho một kích thước có giới hạn lớn hơn $\alpha$. Do đó $k_n \to z_\alpha$.

*Lực dọc theo một dãy.* Cho $\theta_n \ge 0$, $\theta_n \to 0$, và cho $\sqrt n \, \theta_n \to b \in [0, \infty]$ dọc theo một dãy con. Ta viết
$$ S_n = \frac{\tau(\theta_n)}{\hat\tau_n} \cdot \sqrt n \, \frac{T_n - \mu(\theta_n)}{\tau(\theta_n)} + \frac{\sqrt n \, ( \mu(\theta_n) - \mu(0) )}{\hat\tau_n} . $$
Số hạng thứ nhất hội tụ theo phân phối tới $N(0, 1)$, và số hạng thứ hai tiến tới $b \, \mu'(0)/\tau(0)$ theo xác suất. Vậy dọc theo dãy con, lực tiến tới
$$ G(b) = \Phi \Big( b \, \frac{\mu'(0)}{\tau(0)} - z_\alpha \Big) , \qquad G(\infty) = 1 . $$ {#eq:cgla-power-b}
Đặt $b^* = (z_\alpha + \Phi^{-1}(\beta)) \, \tau(0)/\mu'(0)$. Vì $\beta > \alpha$ nên $b^* > 0$. Ta có $G(b^*) = \beta$, và $G$ tăng nghiêm ngặt.

*Các dãy cỡ mẫu.* Chỉ cần tìm cho mỗi dãy $\theta_j \downarrow 0$ một dãy con có đúng giới hạn cần chứng minh. Nếu các cỡ mẫu $n_1 < n_2 < \cdots$ ứng với $\theta_1, \theta_2, \ldots$, ta gán cho các cỡ mẫu còn lại tham số $0$. Ta được một dãy đầy đủ tiến tới $0$, nên bước vừa rồi áp dụng được dọc theo các cỡ mẫu $n_j$.

*Cận trên.* Cho $b > b^*$ và $n_j = \lceil b^2/\theta_j^2 \rceil$. Một dãy con của các $n_j$ tăng nghiêm ngặt, và $\sqrt{n_j} \, \theta_j \to b$. Vậy lực tiến tới $G(b) > \beta$. Do đó $n(\theta_j) \le n_j$ với $j$ đủ lớn trong dãy con. Vậy $n(\theta)$ hữu hạn với $\theta$ nhỏ, và giới hạn trên của $\theta^2 n(\theta)$ không vượt quá $b^{*2}$.

*Cận dưới.* Với mỗi $n$ cố định, theo điều kiện 1, lực tại $\theta$ tiến tới lực tại $0$, và lực tại $0$ không vượt quá $\alpha < \beta$. Vậy $n(\theta) \to \infty$ khi $\theta \downarrow 0$. Đặt $n_j = n(\theta_j)$. Sau khi chuyển sang một dãy con, các cỡ mẫu này tăng nghiêm ngặt và $\sqrt{n_j} \, \theta_j \to b \in [0, b^*]$. Lực với cỡ mẫu $n_j$ tại $\theta_j$ ít nhất là $\beta$, nên $G(b) \ge \beta$ và $b \ge b^*$.
:::

Vậy với hai kiểm định như trên, có các hàm $\mu_1, \tau_1$ và $\mu_2, \tau_2$, hiệu quả theo nghĩa của @def:perm-are tồn tại, nếu mỗi kiểm định dùng giá trị tới hạn nhỏ nhất còn giữ được mức. Hiệu quả của kiểm định 2 so với kiểm định 1 là
$$ \lim_{\theta \downarrow 0} \frac{n_1(\theta)}{n_2(\theta)} = \frac{\mu_2'(0)^2 / \tau_2(0)^2}{\mu_1'(0)^2 / \tau_1(0)^2} , $$ {#eq:cgla-efficiency}
với mọi $\alpha < \beta$ và dọc theo mọi dãy $\theta \downarrow 0$. Nếu @thm:cgla-slope đúng cho cùng thống kê đó với $\tau = \tau(0)$, thì hai phân phối giới hạn dưới $h/\sqrt n$ trùng nhau. Vậy hệ số góc là $c = \mu'(0)/\tau(0)$.

## Ba kiểm định cho một độ dịch chuyển

::: theorem thm:cgla-wilcoxon (Hiệu quả của kiểm định dấu và của các kiểm định Wilcoxon) {lean="none: dựa trên lem:cgla-sample-sizes"}
Cho $f$ là một mật độ trên $\mathbb{R}$ có phương sai hữu hạn $\sigma^2 > 0$. Dữ liệu có mật độ $f(x - \theta)$, giả thuyết là $\theta = 0$, và giả thuyết đối là $\theta > 0$. Các hiệu quả so với kiểm định t tồn tại và có các giá trị sau.

1. Với kiểm định dấu: $4 \sigma^2 f(0)^2$, nếu $f$ đối xứng quanh $0$ và liên tục tại $0$ với $f(0) > 0$.
2. Với kiểm định hạng có dấu Wilcoxon: $12 \sigma^2 \big( \int f^2 \big)^2$, nếu $f$ đối xứng quanh $0$ và $\int f^2 < \infty$.
3. Với kiểm định tổng hạng so với kiểm định t hai mẫu: cùng số như trong phần 2, nếu $\int f^2 < \infty$. Ở đây $m$ giá trị có mật độ $f(x)$ và $n$ giá trị có mật độ $f(x - \theta)$, với $N = m + n \to \infty$ và $m/N \to \nu \in (0, 1)$. Trường hợp này không cần tính đối xứng.
:::

Phần 1 chứng minh @prop:perm-are-sign, và phần 2 chứng minh @eq:perm-are-wilcoxon. Mô hình không nhất thiết có tính chuẩn tiệm cận địa phương, vì $f$ có thể là mật độ của phân phối đều.

::: proof
*Điều kiện 1.* Các phép tịnh tiến liên tục trong $L^1(\mathbb{R})$, vì các hàm liên tục có giá compact là trù mật. Vậy phân phối của một quan sát liên tục theo $\theta$ đối với biến phân toàn phần, và phân phối tích cũng vậy với mỗi $n$ cố định.

*Kiểm định t.* Đặt $T_n = \bar X$, $\mu(\theta) = \theta$ và $\tau = \sigma$, và cho $\hat\tau_n$ là độ lệch chuẩn mẫu, một thống kê dương với xác suất $1$ khi $n \ge 2$. Dưới $\theta_n$, các biến $\bar X - \theta_n$ và $\hat\tau_n$ có cùng phân phối đồng thời như dưới $0$. Vậy điều kiện 2 suy ra từ định lý giới hạn trung tâm và luật số lớn. Ở đây $\mu'(0)^2/\tau(0)^2 = 1/\sigma^2$.

*Kiểm định dấu.* Cho $T_n$ là tỉ lệ các giá trị dương và $\hat\tau_n = \frac12$. Do tính đối xứng, $\mu(\theta) = P_\theta(X_1 > 0) = \frac12 + \int_0^\theta f$. Hàm này có đạo hàm $f(0)$ tại $0$. Số đếm $n T_n$ là một tổng các biến chỉ thị độc lập, và có phương sai $n \tau(\theta_n)^2$, trong đó $\tau^2 = \mu (1 - \mu) \to \frac14$. Các biến chỉ thị đã quy tâm bị chặn, và phương sai của tổng tiến ra vô cùng. Vậy điều kiện Lindeberg được thỏa mãn, và @thm:lind-lindeberg-feller cho ta điều kiện 2. Thương là $\mu'(0)^2/\tau(0)^2 = 4 f(0)^2$.

*Kiểm định hạng có dấu.* Cho $F$ là hàm phân phối của $f$. Với xác suất $1$, không có giá trị bằng nhau, và thống kê hạng có dấu là số các cặp $i \le j$ có $X_i + X_j > 0$ (@lem:perm-walsh). Chia cho $\binom n2$, ta được
$$ T_n = U_n + \frac{2 \hat p}{n - 1} , \qquad U_n = \binom n2^{-1} \sum_{i < j} \mathbf{1} \{ X_i + X_j > 0 \} , $$
trong đó $\hat p$ là tỉ lệ các giá trị dương. Số hạng cuối vẫn tiến tới $0$ sau khi nhân với $\sqrt n$. Đặt $\mu(\theta) = P_\theta(X_1 + X_2 > 0)$. Tổng của hai giá trị có mật độ $f$ có mật độ $g(u) = \int f(x) f(u - x) \, dx$. Với $f \in L^2$, hàm này liên tục, theo bất đẳng thức Cauchy-Schwarz và tính liên tục của các phép tịnh tiến trong $L^2$. Do tính đối xứng, $g(0) = \int f^2$. Vậy $\mu(\theta) = \frac12 + \int_0^{2 \theta} g$ có đạo hàm $2 \int f^2$ tại $0$.

Để tìm phân phối giới hạn, ta dùng phép chiếu của Mục 6.4. Với $X_i = \theta + e_i$, hạch thỏa mãn $P_\theta(x + X_2 > 0) = F(x + \theta)$. Vậy theo @thm:dlth-hajek-projection,
$$ U_n - \mu(\theta) = \frac2n \sum_{i=1}^n \big( F(e_i + 2 \theta) - \mu(\theta) \big) + R_n , $$ {#eq:cgla-signed-projection}
với $E R_n = 0$. Đặt $\zeta_1(\theta) = \operatorname{Var} F(e_1 + 2 \theta)$, và cho $\zeta_2(\theta) \le \frac14$ là phương sai của hạch. Theo @thm:unbi-u-variance và @eq:dlth-pythagoras,
$$ E R_n^2 = \frac{4 (n - 2) \zeta_1 + 2 \zeta_2}{n (n - 1)} - \frac{4 \zeta_1}{n} = \frac{2 \zeta_2 - 4 \zeta_1}{n (n - 1)} \le \frac{1}{2 n (n - 1)} . $$ {#eq:cgla-rest-bound}
Cận này đúng cùng lúc với mọi $\theta$, nên $\sqrt n \, R_n \to 0$ theo xác suất dưới $\theta_n$. Các biến $F(e_i + 2 \theta_n)$ độc lập và bị chặn, và phương sai của chúng tiến tới $\operatorname{Var} F(e_1) = \frac1{12}$ theo định lý hội tụ trội. Vậy @thm:lind-lindeberg-feller cho ta điều kiện 2 với các hằng số $\tau(\theta) = \hat\tau_n = 1/\sqrt 3$. Thương là $\mu'(0)^2/\tau(0)^2 = 4 (\int f^2)^2 \cdot 3$.

*Hai mẫu.* Cỡ mẫu là $N$. Điều kiện 1 đúng như trước. Với kiểm định t, đặt $T_N = \bar Y - \bar X$, $\mu(\theta) = \theta$, $\tau^2 = \sigma^2/(\nu (1 - \nu))$ và $\hat\tau_N^2 = S_p^2 N^2/(mn)$ với phương sai gộp $S_p^2$. Ở đây các sai số cũng giữ nguyên phân phối đồng thời khi dữ liệu dịch chuyển. Với kiểm định tổng hạng, cho $T_N = \hat\theta$ là tỉ lệ các cặp có $X_i < Y_j$. Phép chiếu @eq:dlth-wilcoxon đúng với hai phân phối bất kỳ. Ở đây nó có dạng
$$ \hat\theta - \mu(\theta) = \frac1n \sum_{j=1}^n \big( F(e'_j + \theta) - \mu(\theta) \big) - \frac1m \sum_{i=1}^m \big( F(e_i - \theta) - 1 + \mu(\theta) \big) + \rho_{mn} , $$
trong đó $e_i$ và $e'_j$ là các sai số và $E \rho_{mn}^2 \le \frac{1}{4mn}$ với mọi $\theta$. Như trước, mọi phương sai tiến tới $\frac1{12}$ dưới $\theta_N \to 0$. Vậy ta có thể lấy các hằng số $\tau(\theta)^2 = \hat\tau_N^2 = 1/(12 \nu (1 - \nu))$. Hiệu $e'_1 - e_1$ có mật độ $\int f(x + u) f(x) \, dx$ tại $u$. Mật độ này đối xứng, liên tục, và bằng $\int f^2$ tại $u = 0$. Vậy $\mu(\theta) = P_\theta(X_1 < Y_1)$ có đạo hàm $\int f^2$. Thương của $(\int f^2)^2 \cdot 12 \nu (1 - \nu)$ và $\nu (1 - \nu)/\sigma^2$ là $12 \sigma^2 (\int f^2)^2$.
:::

Hiệu quả của kiểm định Wilcoxon ít nhất là $0.864$ với mọi $f$ (@thm:perm-hodges-lehmann-bound). Bốn phân phối cho các giá trị dưới đây, và @fig:cgla-slopes cho thấy hai trong số đó:

| phân phối | kiểm định dấu | kiểm định Wilcoxon |
| --- | --- | --- |
| chuẩn | $\frac2\pi = 0.637$ | $\frac3\pi = 0.955$ |
| logistic | $\frac{\pi^2}{12} = 0.822$ | $\frac{\pi^2}{9} = 1.097$ |
| Laplace | $2$ | $1.5$ |
| đều trên $(-a, a)$ | $\frac13$ | $1$ |

::: figure fig:cgla-slopes {fig=p7-cgla-slopes width=0.98 panels=2}
Các hàm lực tiệm cận $\Phi(c h - z_\alpha)$ ở mức $5$ phần trăm của kiểm định t (đường liền), kiểm định hạng có dấu Wilcoxon (đường nét đứt) và kiểm định dấu (đường chấm), với độ dịch chuyển $h \sigma/\sqrt n$. Ở đây $c$ bằng $\sigma$ nhân với hệ số góc. (a) Dữ liệu chuẩn. (b) Dữ liệu Laplace: thứ tự của ba kiểm định bị đảo ngược.
:::

## Các thống kê khi bình phương

::: proposition prop:cgla-noncentral (Các phân phối giới hạn không trung tâm) {lean="none: dựa trên thm:dlth-wilks"}
Cho $\theta_0$ thỏa mãn giả thuyết $\gamma(\theta) = 0$ gồm $r$ điều kiện, và giả sử mọi giả thiết của @thm:dlth-wilks được thỏa mãn tại $\theta_0$. Cho $h_n \to h \in \mathbb{R}^k$. Khi đó dưới $\theta_0 + h_n/\sqrt n$, các thống kê tỉ số hợp lý, Wald và theo hàm điểm hội tụ theo phân phối tới [[noncentral-chi-squared-distribution|phân phối khi bình phương không trung tâm]] $\chi^2(r, \lambda)$ với tham số không trung tâm
$$ \lambda = (\dot\gamma h)^{\mathsf T} \big( \dot\gamma \, I^{-1} \dot\gamma^{\mathsf T} \big)^{-1} \dot\gamma h . $$ {#eq:cgla-noncentral}
:::

::: proof
Các giả thiết bao gồm các điều kiện thông tin trên một hình cầu quanh $\theta_0$. Vậy mô hình có tính chuẩn tiệm cận địa phương tại $\theta_0$, và $I$ khả nghịch. Đặt $\Sigma = \dot\gamma I^{-1} \dot\gamma^{\mathsf T}$ và $Y_n = \dot\gamma I^{-1} \Delta_n$. Chứng minh của @thm:dlth-wilks chỉ ra nhiều hơn điều mà định lý phát biểu: dưới $\theta_0$, mỗi thống kê trong ba thống kê bằng
$$ Y_n^{\mathsf T} \Sigma^{-1} Y_n + o_P(1) . $$ {#eq:cgla-quadratic-form}
Trong chứng minh đó, biểu thức này là $Z_n^{\mathsf T} K (K^{\mathsf T} K)^{-1} K^{\mathsf T} Z_n + o_P(1)$ với $K = I^{-1/2} \dot\gamma^{\mathsf T}$ và $Z_n = I^{-1/2} \Delta_n$, trong các tọa độ mà ở đó $\gamma$ tuyến tính. Vậy $K^{\mathsf T} Z_n = Y_n$ và $K^{\mathsf T} K = \Sigma$. Một phép đổi tọa độ trơn không làm thay đổi $Y_n$ và $\Sigma$.

Do tính liền kề, phần còn lại cũng là $o_P(1)$ dưới $\theta_0 + h_n/\sqrt n$. Dưới các tham số này, $\Delta_n \Rightarrow N(Ih, I)$, nên $Y_n \Rightarrow N(\dot\gamma h, \Sigma)$ và $\Sigma^{-1/2} Y_n \Rightarrow N(\Sigma^{-1/2} \dot\gamma h, \mathbf{1}_r)$. Bình phương độ dài của vectơ này có phân phối trong @def:nlm-noncentral-chi-squared với $\lambda = \lvert \Sigma^{-1/2} \dot\gamma h \rvert^2$.
:::

*Một điều kiện.* Với $r = 1$, một thống kê khi bình phương không nhận ra dấu của $\gamma$. Một kiểm định một phía của $\gamma(\theta) \le 0$ dùng căn bậc hai có dấu của thống kê Wald. Nó bác bỏ nếu $\sqrt n \, \gamma(\hat\theta) > z_\alpha \hat v^{1/2}$, trong đó $\hat v = \dot\gamma I^{-1} \dot\gamma^{\mathsf T}$ tại $\hat\theta$. Chứng minh của @thm:dlth-wilks cho thấy $\sqrt n \, \gamma(\hat\theta) = \dot\gamma I^{-1} \Delta_n + o_P(1)$ dưới $\theta_0$. Vậy theo @thm:cgla-slope, lực của kiểm định này tại $\theta_0 + h/\sqrt n$ tiến tới
$$ \Phi \Big( \frac{\dot\gamma h}{\sqrt{\dot\gamma I^{-1} \dot\gamma^{\mathsf T}}} - z_\alpha \Big) . $$ {#eq:cgla-one-sided}
Mục 10.9 chỉ ra rằng không kiểm định nào giữ mức ở gần $\theta_0$ mà tốt hơn thế.

::: check chk:cgla-power
1. Hai kiểm định có các hệ số góc $1$ và $\frac12$. Để đạt cùng một lực, kiểm định thứ hai cần số dữ liệu gấp bao nhiêu lần?
2. Tính hiệu quả của kiểm định Wilcoxon so với kiểm định dấu với phân phối Laplace và với phân phối đều.
3. Vì sao chứng minh cho kiểm định hạng có dấu cần một cận @eq:cgla-rest-bound đúng với mọi $\theta$?
:::
