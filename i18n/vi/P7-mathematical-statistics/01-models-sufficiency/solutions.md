---
title: "Lời giải"
source: content/P7-mathematical-statistics/01-models-sufficiency/solutions.md
source_hash: "6f92fd13"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:smod-opening
1. Theo @eq:smod-given-sum với hai hộp, xác suất là $\frac{6!}{4! \, 2!} \, 2^{-6} = \frac{15}{64}$.
2. Giá trị lớn nhất là $1$ với các cặp $(1, 0)$, $(0, 1)$ và $(1, 1)$, có xác suất $p(1 - p)$, $p(1 - p)$ và $p^2$. Khi biết giá trị đó là $1$, cặp $(1, 1)$ có xác suất $\frac{p^2}{2p(1 - p) + p^2} = \frac{p}{2 - p}$. Số này phụ thuộc vào $p$, nên không ai có thể rút ra cặp đó mà không biết $p$.
3. Tổng của năm số đếm đầu và tổng của năm số đếm cuối. Khi biết hai tổng này, các hạt của mỗi nửa rơi vào năm giây của nửa đó với các xác suất bằng nhau.
:::

::: answer chk:smod-models
1. Lấy $\theta_j = j$. Nếu $N$ không đáng kể đối với mọi phân phối đều trên $(0, j)$, thì $N \cap (0, \infty)$ có độ đo Lebesgue $0$, nên $N$ không đáng kể đối với mọi phân phối của mô hình. Một giá trị $\theta_1$ không đủ: khoảng $(\theta_1, \theta_1 + 1)$ không đáng kể đối với $P_{\theta_1}$ nhưng có xác suất dương dưới $P_{\theta_1 + 1}$.
2. Họ thứ nhất không bị trội. Nó chứa khối lượng điểm tại mỗi điểm thực, nên một độ đo trội phải dương tại mọi điểm, và lập luận của @ex:smod-not-dominated loại trừ điều này. Họ thứ hai bị trội bởi độ đo đếm.
3. Ở bước đầu tiên, bước thay $\mu$ bằng một độ đo hữu hạn. Khi đó $\mu(S_C) \le \mu(\mathcal{X}) < \infty$, nên cận trên đúng $s$ hữu hạn, và $s - s = 0$ trong @eq:smod-largest có nghĩa.
:::

::: answer chk:smod-sufficiency
1. Lấy $T(x) = (t_1, t_2) = \big( \sum_i x_i, \sum_i x_i^2 \big)$, $h = 1$ và $g_{m, \sigma}(t_1, t_2) = (2\pi\sigma^2)^{-n/2} \exp\big( \frac{m t_1}{\sigma^2} - \frac{t_2}{2\sigma^2} - \frac{n m^2}{2\sigma^2} \big)$.
2. Có. Hạch $\kappa(t, \cdot)$ là khối lượng điểm tại $t$. Mệnh đề cho $X' = X$ hầu chắc chắn, nên mẫu mới chính là mẫu cũ.
3. Cho $T = t_0$. Hạch $\kappa(t_0, \cdot) = N(0, 1)$ thỏa mãn @eq:smod-sufficient. Mật độ đối với $P^* = N(0, 1)$ là $1$, một hàm của $T$. Mật độ đối với độ đo Lebesgue không phải là hằng. Trong @eq:smod-factorization, nó là nhân tử $h$.
:::

::: answer chk:smod-minimal
1. Tổng là đủ theo @eq:smod-poisson-joint và @thm:smod-factorization. Mọi phân phối có cùng các tập không đáng kể, và $p_2(x)/p_1(x) = e^{-10} \, 2^s$ theo @eq:smod-poisson-joint. Vậy $s = 10/\ln 2 + \log_2 (p_2/p_1)$ là một hàm của một tỉ số, và @cor:smod-ratio-test áp dụng được.
2. $S$ là thành phần đầu tiên của cặp, nên nó là một hàm của cặp. Cặp không phải là một hàm của $S$: hai mẫu có tổng $36$ có thể có các giá trị đầu tiên khác nhau, và cả hai có xác suất dương.
3. Dòng đầu tiên. Không có độ đo trội, nên @lem:smod-halmos-savage không cho $P^*$ nào, và không có các mật độ $f_\theta$.
:::

::: answer chk:smod-exponential
1. $A''(\eta) = n \frac{e^\eta}{(1 + e^\eta)^2} = n p (1 - p)$.
2. Số mũ là $(\eta_1 + 2\eta_2) x$, với $h$ là mật độ của $N(0, 1)$. Dạng này không đủ hạng, vì $\langle (2, -1), T \rangle = 2x - 2x = 0$ là hằng. Ánh xạ $\eta \mapsto P_\eta$ không phải là đơn ánh: mọi $\eta$ có cùng $\eta_1 + 2\eta_2 = \theta$ cho phân phối $N(\theta, 1)$.
3. Tại một điểm của $\Xi$ trên biên của nó, trung bình của $T$ có thể vô hạn. Một ví dụ là $h(x) = \frac{1}{1 + x^2}$ trên $(0, \infty)$ với $T(x) = x$ và độ đo Lebesgue. Ở đây $\Xi = (-\infty, 0]$, và $\int_0^\infty \frac{x}{1 + x^2} dx = \infty$.
:::

::: answer chk:smod-completeness
1. $X$ không đầy đủ, vì $E_\theta X = 0$ với mọi $\theta$ và $X$ không bằng $0$. Thống kê $\lvert X \rvert$ là đầy đủ: cho $\varphi(0)(1 - 2\theta) + 2\theta \varphi(1) = 0$ với mọi $\theta$ trong $(0, \frac12)$. Vế trái là một đa thức theo $\theta$, nên $\varphi(0) = 0$, và khi đó $\varphi(1) = 0$.
2. $U$ là đủ, nên $a$ không phụ thuộc vào $\theta$ và $a(U)$ là một thống kê. $T$ là đủ, nên $b$ không phụ thuộc vào $\theta$. Chỉ khi đó $b - J$ mới là một hàm duy nhất, và tính đầy đủ áp dụng được cho nó.
3. $c_1 = -W_1 = -3$, và $2 c_2 = -(W_1 c_1 + W_2) = 9 - 5 = 4$, nên $P(z) = 1 - 3z + 2z^2 = (1 - z)(1 - 2z)$. Các nghiệm là $1$ và $\frac12$, nên $x_1 = 1$ và $x_2 = 2$.
:::

::: answer chk:smod-basu
1. Giá trị lớn nhất là đủ, vì mật độ $\theta^{-n} \mathbf{1}\{x_{(n)} < \theta\}$ trên $(0, \infty)^n$ là một hàm của nó. Nó đầy đủ. Thương $X_{(1)}/X_{(n)}$ không thay đổi nếu mọi giá trị được nhân với $\theta$, nên phân phối của nó là như nhau với mọi $\theta$. Định lý Basu cho tính độc lập.
2. Dưới một phân phối thì không, nếu bỏ qua các tập không đáng kể. Một thống kê $V$ như vậy độc lập với chính nó, nên $P_\theta(V \in D) = P_\theta(V \in D)^2$ với mọi tập Borel $D$. Mọi xác suất này là $0$ hoặc $1$. Vậy hàm phân phối của $V$ chỉ nhận các giá trị $0$ và $1$, và $V$ là hằng hầu chắc chắn dưới $P_\theta$. Hằng số này có thể phụ thuộc vào $\theta$: với các phân phối đều trên $(j, j + 1)$ có $j$ nguyên, hãy lấy $V = \lfloor X \rfloor$.
3. Khi biết $R = 0.5$, hiệu $M - \theta$ có phân phối đều trên $(-0.25, 0.25)$. Tỉ lệ là $0.225/0.25$, tức là $90$ phần trăm.
:::

::: answer chk:smod-conditional
1. Phân phối có điều kiện là phân phối nhị thức với $6$ phép thử và xác suất $\frac{e^\theta}{1 + e^\theta} = \frac23$. Vậy xác suất của giá trị $6$ là $\big( \frac23 \big)^6 = \frac{64}{729} = 0.088$.
2. Các xác suất $p$ và $p'$ trở thành $1 - p$ và $1 - p'$. Cả hai số chênh trở thành nghịch đảo của chúng, nên $\psi$ trở thành $1/\psi$.
3. Độ đo $\mu$ có thể vô hạn, như độ đo Lebesgue, và ngay cả các tập $\{T \in C\}$ cũng có thể có độ đo vô hạn. Khi đó không có phân phối có điều kiện nào dưới $\mu$. Một phân phối của mô hình là một độ đo xác suất, nên @thm:cexp-regular-exists áp dụng được.
:::

::: answer chk:smod-computing
1. Ở đây $T(x) = x$ và $K = [0, \infty)$. Ước lượng tồn tại khi và chỉ khi trung bình $\bar x$ dương. Điều này đúng hầu chắc chắn.
2. Ta có $\ell(\eta) = 2\eta - e^\eta$, nên $\ell'(0) = 1$, $A''(0) = 1$ và $d = 1$. Giá trị mới là $\ell(1) = 2 - e = -0.718$, lớn hơn $\ell(0) = -1$ và cũng lớn hơn cận $-1 + \frac14 = -0.75$ của chương trình. Vậy bước không bị chia đôi. Nó vượt quá nghiệm: $\lambda = e$ lớn hơn $\bar t = 2$.
3. Bộ quan sát được là một trong $B + 1$ bộ, và $D$ của nó ít nhất bằng chính nó. Nếu có giá trị $0$, thì xác suất để giá trị $p$ không quá $\alpha$ sẽ dương với mọi $\alpha > 0$, và với $\alpha < \frac{1}{B + 1}$ nó có thể lớn hơn $\alpha$.
:::

## Bài tập

::: solution exr:smod-uniform-likelihood
Trên $(0, \infty)^n$, mật độ là $p_\theta(x) = \theta^{-n} \mathbf{1}\{x_{(n)} < \theta\}$. Nó là một hàm của $\theta$ và của $T(x) = x_{(n)}$, nên giá trị lớn nhất là đủ theo @thm:smod-factorization, với $h(x) = \mathbf{1}\{x_{(1)} > 0\}$. Với mẫu $0.5$, $2$, $1.2$, hàm hợp lý bằng $0$ với $\theta \le 2$ và bằng $\theta^{-3}$ với $\theta > 2$. Đồ thị nhảy từ $0$ lên $\frac18$ tại $\theta = 2$ rồi giảm.
:::

::: solution exr:smod-beta
Mật độ là $\frac{\Gamma(a + b)}{\Gamma(a) \Gamma(b)} x^{a - 1} (1 - x)^{b - 1}$ trên $(0, 1)$. Lấy $\eta = (a, b)$, $T(x) = (\ln x, \ln(1 - x))$ và $h(x) = \frac{1}{x(1 - x)}$ đối với độ đo Lebesgue trên $(0, 1)$. Khi đó
$$ A(\eta) = \ln \Gamma(\eta_1) + \ln \Gamma(\eta_2) - \ln \Gamma(\eta_1 + \eta_2) . $$
Tích phân của $x^{\eta_1 - 1} (1 - x)^{\eta_2 - 1}$ hữu hạn khi và chỉ khi cả hai số dương, nên $\Xi = (0, \infty)^2$. Theo @eq:smod-cumulants,
$$ E \ln X = \partial_1 A(a, b) = \frac{\Gamma'(a)}{\Gamma(a)} - \frac{\Gamma'(a + b)}{\Gamma(a + b)} . $$
:::

::: solution exr:smod-exponential-split
Ánh xạ $(x_1, x_2) \mapsto (x_1, x_1 + x_2)$ có định thức $1$. Vậy $(X_1, S)$ có mật độ $b^2 e^{-bs}$ với $0 < x_1 < s$ và $0$ ở nơi khác. Mật độ của $S$ là tích phân theo $x_1$, tức là $b^2 s e^{-bs}$. Thương là $\frac1s$ trên $(0, s)$, mật độ đều. Nó không chứa $b$. Để có một cặp mới, hãy rút $U$ từ phân phối đều trên $(0, 1)$ và lấy $(sU, s(1 - U))$.
:::

::: solution exr:smod-geometric
Ta có $p (1 - p)^x = e^{x \ln(1 - p) + \ln p}$. Vậy $\eta = \ln(1 - p)$, $\Xi = (-\infty, 0)$, $h = 1$ đối với độ đo đếm, và $A(\eta) = -\ln p = -\ln(1 - e^\eta)$. Khi đó
$$ E X = A'(\eta) = \frac{e^\eta}{1 - e^\eta} = \frac{1 - p}{p} , \qquad \operatorname{Var} X = A''(\eta) = \frac{e^\eta}{(1 - e^\eta)^2} = \frac{1 - p}{p^2} . $$
:::

::: solution exr:smod-one-to-one
1. Cho $\kappa$ là hạch của $T$, đặt $V = f(T)$, gọi $D$ là ảnh của $f$, và cố định một giá trị $t_0$. Đặt $\kappa'(v, B) = \kappa(f^{-1}(v), B)$ với $v \in D$ và $\kappa'(v, B) = \kappa(t_0, B)$ với $v \notin D$. Đây là một hạch xác suất, vì $D$ và $f^{-1}$ đo được. Biến cố $V \in C$ là biến cố $T \in f^{-1}(C)$. Vậy
$$ \begin{aligned} P_\theta(X \in B, \, V \in C) &= \int_{f^{-1}(C)} \kappa(t, B) \, P_\theta^T(dt) = \int_{f^{-1}(C)} \kappa'(f(t), B) \, P_\theta^T(dt) \\ &= \int_C \kappa'(v, B) \, P_\theta^V(dv) . \end{aligned} $$
Hạch $\kappa'$ không phụ thuộc vào $\theta$, nên $V$ là đủ.
2. Cho $T = t_0$ là hằng. Nếu $T$ là đủ, thì @eq:smod-sufficient với $C$ là toàn không gian cho $P_\theta(X \in B) = \kappa(t_0, B)$ với mọi $\theta$, nên mọi phân phối bằng nhau. Nếu mọi phân phối bằng $P$, thì $\kappa(t_0, \cdot) = P$ là một hạch dùng được cho mọi $\theta$.
:::

::: solution exr:smod-three-normals
Tổng $s = \sum_i x_i$ là đủ, vì $p_\theta(x) = e^{\theta s - n\theta^2/2} \, p_0(x)$. Ba phân phối có cùng các tập không đáng kể, và $p_1(x)/p_0(x) = e^{s - n/2}$. Vậy $s$ là một hàm của tỉ số này, và nó là đủ cực tiểu theo @cor:smod-ratio-test.

Nó không đầy đủ. Đặt $\varphi = c_1 \mathbf{1}_{[0, 1)} + c_2 \mathbf{1}_{[1, 2)} + c_3 \mathbf{1}_{[2, 3)} + c_4 \mathbf{1}_{[3, 4)}$. Các điều kiện $E_\theta \varphi(S) = 0$ với $\theta = 0, 1, 2$ là ba phương trình tuyến tính cho bốn số. Vậy có một nghiệm khác $0$. Hàm $\varphi$ này bị chặn, và $\varphi(S)$ không phải là hầu chắc chắn bằng $0$. Vậy tổng thậm chí không đầy đủ bị chặn.
:::

::: solution exr:smod-uniform-max
Với $0 < t < \theta$, ta có $P_\theta(X_{(n)} \le t) = (t/\theta)^n$, nên giá trị lớn nhất có mật độ $n t^{n - 1} \theta^{-n}$ trên $(0, \theta)$. Cho $E_\theta \varphi(X_{(n)}) = 0$ với mọi $\theta > 0$. Khi đó
$$ \int_0^\theta \varphi^+(t) \, t^{n - 1} dt = \int_0^\theta \varphi^-(t) \, t^{n - 1} dt < \infty \qquad \text{với mọi } \theta > 0 . $$
Vậy các độ đo $\nu_\pm(dt) = \varphi^\pm(t) \, t^{n - 1} dt$ trên $(0, \infty)$ trùng nhau trên mỗi khoảng $(0, \theta]$, với các giá trị hữu hạn. Các khoảng này đóng đối với phép giao và sinh ra các tập Borel, nên $\nu_+ = \nu_-$. Một trong hai độ đo bằng $0$ trên $\{\varphi > 0\}$, độ đo kia bằng $0$ trên phần bù, nên cả hai bằng $0$. Do đó $\varphi = 0$ hầu khắp nơi trên $(0, \infty)$, và $\varphi(X_{(n)}) = 0$ hầu chắc chắn với mọi $\theta$.
:::

::: solution exr:smod-shifted
Cố định $b$ và chỉ cho $a$ thay đổi. Mật độ của mẫu là
$$ e^{nba} \, \mathbf{1}\{x_{(1)} > a\} \cdot b^n e^{-b \sum_i x_i} , $$
nên $X_{(1)}$ là đủ cho mô hình này theo @thm:smod-factorization. Với $t > a$, ta có $P(X_{(1)} > t) = e^{-nb(t - a)}$, nên $X_{(1)}$ có mật độ $nb \, e^{-nb(t - a)}$ trên $(a, \infty)$.

*Nó đầy đủ.* Cho $E_a \varphi(X_{(1)}) = 0$ với mọi $a$. Khi đó các độ đo $\varphi^\pm(t) \, e^{-nbt} dt$ trùng nhau trên mỗi nửa đường thẳng $(a, \infty)$, với các giá trị hữu hạn. Vậy chúng trùng nhau trên mọi khoảng $(a, a']$, do đó trên mọi tập Borel, và như trong lời giải trước, $\varphi = 0$ hầu khắp nơi.

*Thống kê thứ hai là phụ trợ.* Tổng $\sum_i (X_i - X_{(1)})$ không thay đổi nếu ta trừ $a$ khỏi mọi giá trị. Vậy với mọi $a$, nó có phân phối ứng với $a = 0$. Theo @thm:smod-basu, hai thống kê độc lập với mọi $a$ và với $b$ cố định. Vì $b$ tùy ý, chúng độc lập dưới mọi phân phối của mô hình.
:::

::: solution exr:smod-bounded-only
Cho $E_\theta \varphi(X) = 0$ với mọi $\theta$ trong $(0, 1)$. Điều này nói rằng
$$ \sum_{x = 0}^\infty \varphi(x) \, \theta^x = -\varphi(-1) \, \frac{\theta}{(1 - \theta)^2} = -\varphi(-1) \sum_{x = 0}^\infty x \, \theta^x . $$
Hai chuỗi lũy thừa trùng nhau trên $(0, 1)$ có cùng các hệ số, nên $\varphi(x) = -x \, \varphi(-1)$ với $x \ge 0$. Nếu $\varphi$ bị chặn, thì $\varphi(-1) = 0$ và $\varphi = 0$. Vậy $X$ đầy đủ bị chặn. Với $\varphi(-1) = -1$, ta được $\varphi(x) = x$ với mọi giá trị. Vậy $E_\theta X = 0$ với mọi $\theta$, kỳ vọng của $\lvert X \rvert$ hữu hạn, và $X$ không bằng $0$. Do đó $X$ không đầy đủ.
:::

::: solution exr:smod-space-shapes
Ta xét $\int e^{\eta x} h(x) \, dx$ ở gần $\infty$ và ở gần $-\infty$.

- Với $h(x) = \frac{e^{-\lvert x \rvert}}{1 + x^2}$, hàm dưới dấu tích phân là $\frac{e^{(\eta - 1) x}}{1 + x^2}$ với $x > 0$, và nó khả tích khi và chỉ khi $\eta \le 1$. Tương tự, phần $x < 0$ cần $\eta \ge -1$. Vậy $\Xi = [-1, 1]$.
- Đặt $h(x) = \frac{e^{-x}}{1 + x^2}$ với $x \ge 0$ và $h(x) = e^x$ với $x < 0$. Phần thứ nhất cần $\eta \le 1$. Phần thứ hai là $\int_{-\infty}^0 e^{(\eta + 1) x} dx$, hữu hạn khi và chỉ khi $\eta > -1$. Vậy $\Xi = (-1, 1]$.
- Với $h(x) = \frac{1}{1 + x^2}$, tích phân bằng $\pi$ khi $\eta = 0$. Với $\eta > 0$, hàm dưới dấu tích phân tiến đến $\infty$ khi $x \to \infty$, và với $\eta < 0$, điều đó xảy ra khi $x \to -\infty$. Vậy $\Xi = \{0\}$.
:::

::: solution exr:smod-double-exponential
Mẫu đã sắp xếp là đủ theo @ex:smod-ordered. Mọi phân phối có mật độ dương, nên chúng có cùng các tập không đáng kể. Gọi $\theta_1, \theta_2, \ldots$ là một cách liệt kê các số hữu tỉ. Tỉ số $p_\theta(x)/p_0(x)$ với $\theta$ hữu tỉ là thương của hai số hạng của dãy trong @cor:smod-ratio-test, và nó bằng $e^{-D(\theta)}$ với
$$ D(\theta) = \sum_i \lvert x_i - \theta \rvert - \sum_i \lvert x_i \rvert . $$
Vậy ở ngoài một tập không đáng kể, dãy này xác định $D(\theta)$ với mỗi $\theta$ hữu tỉ. Hàm $D$ tuyến tính từng khúc, và ở bên phải $\theta$ hệ số góc của nó bằng số các $x_i \le \theta$ trừ đi số các $x_i > \theta$. Gọi $r(\theta)$ là số các $x_i \le \theta$. Với $\theta$ hữu tỉ,
$$ 2 r(\theta) - n = \lim_{m \to \infty} m \Big( D\big( \theta + \tfrac1m \big) - D(\theta) \Big) , $$
và đây là một hàm đo được của dãy. Với $1 \le j \le n$, giá trị $x_{(j)}$ là cận dưới đúng của tập các $\theta$ hữu tỉ có $r(\theta) \ge j$. Cận dưới đúng trên một tập đếm được là đo được: $x_{(j)} < c$ đúng khi và chỉ khi $r(\theta) \ge j$ với một $\theta < c$ hữu tỉ nào đó. Vậy mẫu đã sắp xếp là một hàm đo được của dãy, và @cor:smod-ratio-test cho thấy nó là đủ cực tiểu.
:::

::: solution exr:smod-subfamily
Ánh xạ đồng nhất $T(x) = x$ là đủ cho mọi mô hình, với khối lượng điểm tại $t$ làm hạch. Với $\{P_1, P_2\}$, hai phân phối có cùng các tập không đáng kể, và tỉ số $P_1(x)/P_2(x)$ là $\frac32$ tại $0$ và $\frac34$ tại $1$. Tập $\{2, 3\}$ không đáng kể đối với mô hình này. Vậy ở ngoài một tập không đáng kể, $x$ là một hàm của tỉ số, và $T$ là đủ cực tiểu cho $\{P_1, P_2\}$ theo @cor:smod-ratio-test.

Bây giờ lấy cả ba phân phối và $S(x) = \min(x, 2)$. Nó là đủ: hạch là khối lượng điểm tại $0$ và tại $1$, và với $t = 2$ nó cho $2$ và $3$ mỗi giá trị xác suất $\frac12$. Nhưng $T$ không phải là một hàm của $S$ ở ngoài một tập không đáng kể, vì $2$ và $3$ có xác suất dương dưới $P_3$ và $S(2) = S(3)$. Vậy $T$ không cực tiểu. Trong phần 2 của @thm:smod-minimal-ratio, họ con phải có các tập không đáng kể của cả mô hình. Ở đây $\{2, 3\}$ không đáng kể đối với $P_1$ và $P_2$ nhưng không phải đối với $P_3$.

Thống kê $S$ là đủ cực tiểu. Dãy $P_1, P_2, P_3, P_3, \ldots$ cho $P^* = \frac12 P_1 + \frac14 P_2 + \frac14 P_3$. Mật độ $\frac{dP_1}{dP^*}$ là $\frac32$ tại $0$, $\frac65$ tại $1$, và $0$ tại $2$ và $3$. Đây là ba số khác nhau, nên $S$ là một hàm của mật độ này, và @cor:smod-ratio-test áp dụng được.
:::

::: solution exr:smod-koopman
1. Cho $g$ là một hàm thực liên tục trên một hình tròn mở có tâm $c$, và lấy một đường tròn tâm $c$ với bán kính $r > 0$ ở trong hình tròn đó. Đặt $f(t) = g(c + r(\cos t, \sin t))$ và $k(t) = f(t) - f(t + \pi)$. Khi đó $k(\pi) = f(\pi) - f(2\pi) = -k(0)$. Vậy hàm liên tục $k$ có một không điểm $t$ trong $[0, \pi]$. Hàm $g$ có cùng giá trị tại hai điểm đối nhau của đường tròn, và nó không phải là đơn ánh.
2. Giả thiết nói rằng $\sum_i q_P(x_i)$ là một hàm của $T(x)$ với mỗi $P$, vì nó là lôgarit của tỉ số. Giả sử $q_P'(x) \, q_R'(y) \ne q_P'(y) \, q_R'(x)$ với $P$, $R$, $x$ và $y$ nào đó. Cố định $c \in I$ và đặt $x_3 = \cdots = x_n = c$. Xét ánh xạ
$$ \Phi(u, v) = \big( q_P(u) + q_P(v), \ q_R(u) + q_R(v) \big) \qquad (u, v \in I) . $$
Nó có các đạo hàm riêng liên tục. Định thức của đạo hàm của nó tại $(x, y)$ là $q_P'(x) \, q_R'(y) - q_P'(y) \, q_R'(x) \ne 0$. Theo @thm:inverse-function, $\Phi$ là đơn ánh trên một hình tròn mở quanh $(x, y)$. Nhưng $\Phi(u, v)$ là một hàm của $T(u, v, c, \ldots, c)$, vì các số hạng khác của các tổng là hằng. Vậy hàm thực liên tục $(u, v) \mapsto T(u, v, c, \ldots, c)$ là đơn ánh trên hình tròn này. Điều này mâu thuẫn với phần 1.
3. Nếu $q_P' = 0$ trên $I$ với mọi $P$, thì mỗi tỉ số $p_P/p_{P_0}$ là hằng. Hằng số này là $1$, vì cả hai mật độ có tích phân $1$, nên $\mathcal{P}$ có một phân phối và khẳng định đúng. Nếu không, chọn $R \in \mathcal{P}$ và $y \in I$ với $q_R'(y) \ne 0$. Theo phần 2, $q_P'(x) = a(P) \, q_R'(x)$ với mọi $x \in I$, trong đó $a(P) = q_P'(y)/q_R'(y)$. Lấy tích phân theo $x$: có một hằng số $c(P)$ với $q_P = a(P) \, q_R + c(P)$. Vậy
$$ p_P(x) = \exp\big( a(P) \, q_R(x) + c(P) \big) \, p_{P_0}(x) . $$
Đây là một họ mũ với thống kê $q_R$, hàm $h = p_{P_0}$ và tham số tự nhiên $a(P)$.
:::

::: solution exr:smod-fit-compute
Mười số đếm có trung bình $3.6$ và tổng bình phương $150$, nên phương sai là $\frac{150 - 10 \cdot 3.6^2}{9} = 2.27$. Với phân phối Poisson, phương sai bằng trung bình, nên một giá trị gần $3.6$ sẽ là bình thường, và $2.27$ không lớn. Mọi bộ có cùng tổng. Vậy phương sai lớn cũng là tổng bình phương lớn, và chương trình có thể so sánh các số nguyên. Với $100{,}000$ bộ mới, giá trị $p$ vào khoảng $0.81$: khoảng bốn trong năm bộ mới có phương sai ít nhất $2.27$. Dữ liệu không cho bằng chứng nào chống lại giả thiết về một cường độ không đổi. Sai số chuẩn của mô phỏng vào khoảng $\sqrt{0.81 \cdot 0.19 / 100{,}000} = 0.0012$, nên một hạt giống khác làm kết quả thay đổi vài đơn vị ở chữ số thập phân thứ ba. Giá trị chính xác là $0.8072$.
:::

::: solution exr:smod-lean
Điều kiện $f(T(y)) = f(T(x))$ cũng là điều kiện $T(y) = T(x)$. Vậy hạch $\kappa'(v, x) = \kappa(T(x), x)$ dùng được, và nó không cần giá trị $v$.

```lean
example {Θ X 𝒯 𝒱 : Type*} [Fintype X] [DecidableEq 𝒯] [DecidableEq 𝒱]
    (P : Θ → X → ℝ) (T : X → 𝒯) (f : 𝒯 → 𝒱) (hf : Function.Injective f)
    (h : ∃ κ : 𝒯 → X → ℝ, ∀ θ x,
      P θ x = (∑ y with T y = T x, P θ y) * κ (T x) x) :
    ∃ κ : 𝒱 → X → ℝ, ∀ θ x,
      P θ x = (∑ y with f (T y) = f (T x), P θ y) * κ (f (T x)) x := by
  obtain ⟨κ, hκ⟩ := h
  refine ⟨fun _ x => κ (T x) x, fun θ x => ?_⟩
  simp only [hf.eq_iff]
  exact hκ θ x
```
:::
