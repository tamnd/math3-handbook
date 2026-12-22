---
title: Lời giải
source: content/P4-stochastic-processes/09-gaussian-processes/solutions.md
source_hash: "3ba108d6"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:gpr-opening
1. Các phương sai bằng $1$, và $\operatorname{Cov}(X_0, X_1) = 1$. Vậy $\operatorname{Var}(X_0 - X_1) = 0$, và tương tự $\operatorname{Var}(X_1 - X_2) = 0$. Khi đó $\operatorname{Var}(X_0 - X_2) = 0$, nhưng $\operatorname{Cov}(X_0, X_2) = 0$ cho phương sai bằng $2$.
2. Mô hình được chọn để khớp với chính các dữ liệu này. Sai số của nó trên các giá trị nó đã thấy cho biết rất ít về sai số của nó trên các giá trị mới.
:::

::: answer chk:gpr-covariance
1. Không. Phương sai $K(t, t) = 0$ với mọi $t$ sẽ làm mọi hiệp phương sai bằng $0$.
2. Với các tập gồm các thời điểm dương. Thời điểm $0$ cho một hàng toàn số không. Với các thời điểm dương, xem @exr:gpr-min.
3. Quá trình $X_t = Z$ với mọi $t$, với một biến $Z$ duy nhất có phương sai $1$.
:::

::: answer chk:gpr-stationary
1. Không, vì $\operatorname{Var} B_t = t$.
2. Ta có $r(h) = 3$ với mọi $h$, nên $\operatorname{Var}(X_t - X_0) = 0$. Với mỗi $t$, hầu chắc chắn $X_t = X_0$, và phương sai bằng $3$.
3. Có: $r(t - s) = \int \mathbf{1}_{[s, s+1]}(u) \mathbf{1}_{[t, t+1]}(u) \, du$, và $\sum a_i a_j r(t_i - t_j)$ là tích phân của một bình phương. Mật độ là $f(x) = \frac1\pi \int_0^1 (1 - t) \cos(tx) \, dt = \frac{1 - \cos x}{\pi x^2}$ với $x \ne 0$, và $f(0) = \frac{1}{2\pi}$.
:::

::: answer chk:gpr-ou
1. Ta có $e^{-\lambda} = \frac12$, nên $\lambda = \ln 2$. Theo tính chất Markov, giá trị $X_0 = 5$ không quan trọng: phân phối là $\mathcal{N}(\frac12, \frac34)$.
2. Nó là một hiệp phương sai, theo @ex:gpr-four-covariances và phần 1 của @prop:gpr-closure. Nó không có dạng $\sigma^2 e^{-\lambda |h|}$, vì $r(2) > r(1)^2$ do tính lồi ngặt của hàm bình phương, trong khi $r(0) = 1$. Vì $r$ liên tục, quá trình liên tục theo xác suất, nên theo @prop:gpr-doob nó không có tính chất Markov.
:::

::: answer chk:gpr-bridge
1. Đó là phân phối của $X_{1/2} + \frac32$, tức là $\mathcal{N}(\frac32, \frac14)$.
2. Có. Hiệp phương sai của nó là $\min(1 - s, 1 - t) - (1 - s)(1 - t) = s + t - \max(s, t) - st = \min(s, t) - st$, và các quỹ đạo vẫn liên tục.
3. Không, với không giá trị $H$ nào: phương sai $t^{2H}$ phụ thuộc vào $t$. Các số gia trên các khoảng có độ dài cố định thì dừng.
:::

::: answer chk:gpr-karhunen
1. Một số hạng: $\lambda_1 = 1$ và $e_1 = 1$.
2. Tính liên tục của các quỹ đạo. Nó làm cho mỗi tích phân hữu hạn, và tích phân là giới hạn của các tổng Riemann, nên nó đo được.
3. Các hàm $t, \sin(\pi t), \sin(2 \pi t), \ldots$ không trực giao trong $L^2$. Vậy @eq:gpr-wiener-series là một chuỗi với các hệ số độc lập, nhưng không phải là khai triển theo các hàm riêng của $\min(s, t)$.
:::

::: answer chk:gpr-regression
1. Ma trận $A$ có hai hàng bằng nhau, nên nó suy biến. Hai giá trị hầu chắc chắn bằng nhau. Nếu các dữ liệu bằng nhau, hãy bỏ một giá trị. Nếu không, mô hình không có nhiễu là sai.
2. Vectơ $k(100)$ thực tế bằng $0$, nên kỳ vọng bằng $0$ và độ lệch chuẩn bằng $1$.
3. Hàm $\hat K$ chỉ phụ thuộc vào các thời điểm. Một giá trị ngoại lai hiện ra trong hàm hợp lý, hoặc trong sai số khi $y_i$ được dự đoán từ các giá trị khác.
:::

## Bài tập

::: solution exr:gpr-min
1. Ta có $\min(t_i, t_j) = \sum_{k \le \min(i, j)} (t_k - t_{k-1})$. Đổi thứ tự các tổng: khoảng thứ $k$ xuất hiện với hệ số $\sum_{i, j \ge k} a_i a_j = (a_k + \cdots + a_n)^2$. Mỗi số hạng $\ge 0$. Một thời điểm $0$ thêm một hàng và một cột toàn số không, và các thời điểm bằng nhau có thể gộp lại, nên $\min(s, t)$ là một hàm hiệp phương sai. Nếu tổng bằng $0$ thì mọi $a_k + \cdots + a_n$ bằng $0$, nên $a_n = 0$, rồi $a_{n-1} = 0$, và cứ thế.
2. Theo phần 1, $M = U D U^{\mathsf T}$ với $D$ là ma trận đường chéo có các phần tử $t_k - t_{k-1}$ và $U$ là ma trận tam giác dưới có mọi phần tử trên và dưới đường chéo bằng $1$. Vậy $\det M = \prod_k (t_k - t_{k-1})$.
3. Không. Phương sai tại $0$ sẽ bằng $0$, nhưng hiệp phương sai của các giá trị tại $0$ và $1$ sẽ bằng $1$.
:::

::: solution exr:gpr-bridge-numbers
1. Phương sai là $t - 2t \cdot t + t^2 = t(1 - t)$. Hiệp phương sai tại $\frac14, \frac34$ là $\frac14 - \frac{3}{16} = \frac{1}{16}$, và cả hai phương sai đều bằng $\frac{3}{16}$. Hệ số tương quan là $\frac13$.
2. Biến $X_{1/2}$ có độ lệch chuẩn $\frac12$, nên xác suất là $\mathbb{P}(|Z| > 2) \approx 0.0455$. Với $B_{1/2}$, xác suất là $\mathbb{P}(|Z| > \sqrt2) \approx 0.157$. Điều kiện tại điểm cuối làm phương sai tại $\frac12$ giảm một nửa.
:::

::: solution exr:gpr-cosine
1. Lấy $X_t = A \cos t + B \sin t$ với các biến chuẩn tắc độc lập $A$ và $B$. Hiệp phương sai của nó là $\cos s \cos t + \sin s \sin t = \cos(t - s)$.
2. Đặt $D = X_t - X_0 \cos t - X_{\pi/2} \sin t$. Ở đây $\operatorname{Cov}(X_0, X_{\pi/2}) = 0$, $\operatorname{Cov}(X_t, X_0) = \cos t$ và $\operatorname{Cov}(X_t, X_{\pi/2}) = \sin t$. Vậy $\operatorname{Var} D = 1 + \cos^2 t + \sin^2 t - 2 \cos^2 t - 2 \sin^2 t = 0$.
3. Giá trị lớn nhất theo $t$ là $\sqrt{A^2 + B^2}$, và $A^2 + B^2$ có phân phối mũ với kỳ vọng $2$. Xác suất là $e^{-x^2/2}$.
:::

::: solution exr:gpr-closure
1. Đây là phần 4 của @prop:gpr-closure với $f(t) = K(t, t)^{-1/2}$.
2. Các lũy thừa $K^n$ là hàm hiệp phương sai theo phần 2, và $K^0 = 1$ cũng vậy. Các tổng riêng của $\sum_{n \ge 0} K^n$ và $\sum_{n \ge 1} K^n/n$ cũng vậy. Với $|K| < 1$, chúng hội tụ tại mỗi điểm đến hai hàm đã cho, và phần 3 áp dụng được.
3. Lấy các thời điểm $0, u, 2u$ và $a_1 = a_2 = a_3 = 1$. Tổng trong @eq:gpr-psd bằng $3 + 4e^{-u} + 2 e^{-2u} - \frac92$, và nó âm khi $u$ lớn.
:::

::: solution exr:gpr-stationary
1. Với mỗi $h$, biến $U + h$ theo môđun $2\pi$ có phân phối đều trên $[0, 2\pi)$, nên $(X_{t_i + h})_i$ và $(X_{t_i})_i$ có cùng phân phối. Kỳ vọng bằng $0$, và $\mathbb{E}[X_s X_t] = \mathbb{E}[\cos(s - t) + \cos(s + t + 2U)] = \cos(s - t)$. Biến $X_0$ bị chặn bởi $\sqrt2$ và có phương sai $1$, nên nó không có phân phối chuẩn.
2. Vectơ $(X_{t_1 + h}, \ldots, X_{t_n + h})$ là cùng một hàm của dãy dịch chuyển $(\xi_{n + h})$, dãy này có cùng phân phối. Ta có $r(0) = 1 + c^2$, $r(\pm 1) = c$, và $r(h) = 0$ khi $|h| \ge 2$.
3. Trong phần 2, tỉ số là $c/(1 + c^2)$. Vì $1 + c^2 \ge 2|c|$, nó nhận đúng các giá trị trong $[-\frac12, \frac12]$. Trong trường hợp tổng quát, cho $a_1, \ldots, a_n = \pm 1$ cùng dấu khi $r(1) < 0$ và đổi dấu luân phiên khi $r(1) > 0$. Khi đó @eq:gpr-psd cho $n \, r(0) - 2(n - 1) |r(1)| \ge 0$ với mỗi $n$, nên $|r(1)| \le \frac12 r(0)$. Hai tập bằng nhau.
:::

::: solution exr:gpr-ou-inverse
Hữu hạn giá trị của $W$ là ảnh tuyến tính của một vectơ Gauss, nên $W$ là một quá trình Gauss quy tâm. Với $0 < s \le t$, hiệp phương sai của nó là $\sqrt{st} \, e^{-(\ln t - \ln s)/2} = \sqrt{st} \sqrt{s/t} = s$. Với $W_0 = 0$, đây là $\min(s, t)$ với mọi $s, t \ge 0$. Các quỹ đạo hầu chắc chắn liên tục trên $(0, \infty)$. Cho $B$ là một chuyển động Brown. Các họ đếm được $(W_q)$ và $(B_q)$ với $q \ge 0$ hữu tỉ có cùng phân phối (@prop:kext-fdd-determine). Biến cố $x_q \to 0$ khi $q \to 0$ theo các số hữu tỉ là đo được, và nó có xác suất $1$ với $B$, nên cũng vậy với $W$. Khi đó nhờ tính liên tục trên $(0, \infty)$, $W_t \to 0$ khi $t \to 0$ qua mọi số thực.
:::

::: solution exr:gpr-bridge-time
Quá trình $Y$ là một quá trình Gauss quy tâm. Với $s \le t < 1$ ta có $\frac{s}{1-s} \le \frac{t}{1-t}$, nên hiệp phương sai là $(1 - s)(1 - t) \frac{s}{1 - s} = s - st$. Với $t = 1$, cả hai vế bằng $0$. Các quỹ đạo liên tục trên $[0, 1)$ ở những nơi các quỹ đạo của $B$ liên tục. Với $u = t/(1-t)$, ta có $1 - t = 1/(1 + u)$ và $Y_t = B_u/(1 + u) \to 0$ khi $t \to 1$, hầu chắc chắn, theo @prop:brown-lln.

Với các quỹ đạo liên tục, biến cố ở vế trái được xác định bởi đếm được các $t$ hữu tỉ. Vậy nó có cùng xác suất với mọi cầu Brown, và ta có thể lấy $X = Y$. Chia $Y_t \le a(1 - t) + bt$ cho $1 - t$. Bất đẳng thức trở thành $B_u \le a + bu$, và $u$ chạy khắp $[0, \infty)$ khi $t$ chạy khắp $[0, 1)$. Tại $t = 1$, điều kiện là $0 \le b$.
:::

::: solution exr:gpr-eigenvalues
Với $f$ liên tục, đặt $u(s) = \int_0^1 \min(s, t) f(t) \, dt = \int_0^s t f(t) \, dt + s \int_s^1 f(t) \, dt$. Khi đó $u'(s) = \int_s^1 f(t) \, dt$ và $u'' = -f$, với $u(0) = 0$ và $u'(1) = 0$. Nếu $u = \lambda f$ với $\lambda > 0$ thì $\lambda f'' = -f$, $f(0) = 0$ và $f'(1) = 0$. Vậy $f$ là một bội của $\sin(\omega t)$ với $\omega > 0$, $\lambda = 1/\omega^2$ và $\cos \omega = 0$, tức là $\omega = (k - \frac12)\pi$. Ngược lại, với $f$ như vậy, các hàm $u$ và $f/\omega^2$ có cùng đạo hàm cấp hai và cùng điều kiện biên, nên chúng bằng nhau. Như trong @ex:gpr-bridge-expansion, danh sách của @prop:gpr-mercer chứa mỗi hàm như vậy. Hơn nữa $\int_0^1 \sin^2(\omega t) \, dt = \frac12 - \frac{\sin 2\omega}{4 \omega} = \frac12$, điều này cho hệ số $\sqrt2$. Phương trình @eq:gpr-trace là $\frac12 = \sum_k \frac{4}{(2k-1)^2 \pi^2}$, tức là $\sum_k \frac{1}{(2k-1)^2} = \frac{\pi^2}{8}$.
:::

::: solution exr:gpr-hurst
1. Ta có $K_1(s, t) = \frac12 (s^2 + t^2 - (s - t)^2) = st$. Quá trình $X_t = tZ$ có hiệp phương sai này. Các quỹ đạo của nó là các đường thẳng với độ dốc ngẫu nhiên.
2. Một quá trình với hiệp phương sai $K_H$ sẽ có $\operatorname{Var}(X_2 - 2 X_1) = 2^{2H} - 4 \cdot \frac12 (2^{2H} + 1 - 1) + 4 = 4 - 2^{2H}$. Đại lượng này âm khi $H > 1$.
3. Gần $0$, hàm $(1 - \cos x)|x|^{-1-2H}$ có dáng điệu như $\frac12 |x|^{1 - 2H}$, hàm này không khả tích khi $H \ge 1$. Vậy $C_H = \infty$.
:::

::: solution exr:gpr-existence
1. Gọi $K_n$ là ma trận của $n$ thời điểm đầu tiên, và giả sử $K_n = L_n L_n^{\mathsf T}$ với $L_n$ tam giác dưới. Đặt $c = (K(t_i, t_{n+1}))_{i \le n}$ và $\kappa = K(t_{n+1}, t_{n+1})$. Nếu $K_n a = 0$ thì @eq:gpr-psd cho vectơ $(xa, 1)$ là $2x \langle a, c \rangle + \kappa \ge 0$ với mọi $x$ thực, nên $\langle a, c \rangle = 0$. Do đó $c$ trực giao với hạt nhân của ma trận đối xứng $K_n$, và $c = K_n b$ với một $b$ nào đó. Hàng mới là $(l, d)$ với $l = L_n^{\mathsf T} b$. Nó thỏa mãn $L_n l = K_n b = c$ và $|l|^2 = \langle b, K_n b \rangle = \langle b, c \rangle$. Theo @eq:gpr-psd cho $(-b, 1)$, ta có $\kappa - \langle b, c \rangle \ge 0$, và ta lấy $d = \sqrt{\kappa - |l|^2}$. Bước khởi đầu là $L_{11} = \sqrt{K(t_1, t_1)}$. Quá trình $X_{t_n} = \sum_{j \le n} L_{nj} Z_j$ là quá trình Gauss với hiệp phương sai $K$.
2. Với $q, q' \to t$ hữu tỉ, ta có $\mathbb{E}[(X_q - X_{q'})^2] = K(q, q) - 2 K(q, q') + K(q', q') \to 0$. Vậy $X_q$ có một giới hạn $X_t$ theo trung bình bình phương, và với $t$ hữu tỉ, giới hạn này hầu chắc chắn bằng $X_t$ cũ. Các tổ hợp tuyến tính của các giá trị $X_t$ là giới hạn theo trung bình bình phương của các biến chuẩn quy tâm hoặc các số không, nên chúng là chuẩn hoặc hằng. Nhờ tính liên tục của $K$, hiệp phương sai của các giới hạn là $K$.
:::

::: solution exr:gpr-herglotz
Nếu $r$ có dạng tích phân thì $\sum a_j a_k r(j - k) = \int |\sum a_j e^{ijx}|^2 \mu_s(dx) \ge 0$, trong đó $\mu_s(A) = \frac12(\mu(A) + \mu(-A))$ là dạng đối xứng của $\mu$, có cùng các tích phân của các hàm cosin. Vì $r$ là hàm chẵn, @thm:gpr-existence cho quá trình cần tìm.

Ngược lại, cho $r$ là một hiệp phương sai như vậy. Nếu $r(0) = 0$ thì $r = 0$, và $\mu = 0$ có dạng tích phân. Bây giờ cho $r(0) > 0$. Như trong chứng minh của @thm:gpr-spectral, $\sum r(j - k) z_j \overline{z_k} \ge 0$ với các số phức $z_j$, và $z_j = e^{-ijx}$ cho $f_N \ge 0$. Trong các cặp $(j, k)$ có $N - |n|$ cặp với $j - k = n$, nên
$$ \int_{-\pi}^{\pi} e^{inx} f_N(x) \, dx = \Big( 1 - \frac{|n|}{N} \Big) r(n) \qquad (|n| < N) . $$
Với $n = 0$, tích phân bằng $r(0)$. Vậy các $f_N(x) \, dx / r(0)$ là các phân phối trên tập compact $[-\pi, \pi]$, và họ này chặt. Theo @thm:wconv-prokhorov, một dãy con hội tụ yếu đến một phân phối $\nu$. Hàm $e^{inx}$ bị chặn và liên tục, nên $\int e^{inx} \nu(dx) = r(n)/r(0)$. Phần thực, với $\mu = r(0) \nu$, chính là khẳng định.
:::

::: solution exr:gpr-markov
1. Giả sử phương trình đúng và cho $t < u$. Đặt $W = X_u - \frac{K(t, u)}{K(t, t)} X_t$. Với $s \le t$ ta có $\operatorname{Cov}(W, X_s) = K(s, u) - K(t, u) K(s, t)/K(t, t) = 0$. Như trong chứng minh của @prop:gpr-ou-time-change, $W$ độc lập với $\mathcal{F}_t$, và phân phối có điều kiện của $X_u$ khi biết $\mathcal{F}_t$ chỉ phụ thuộc vào $X_t$. Ngược lại, nếu $X$ có tính chất Markov thì $\mathbb{E}[X_u \mid \mathcal{F}_t] = \mathbb{E}[X_u \mid X_t] = \frac{K(t, u)}{K(t, t)} X_t$. Nhân với $X_s$ rồi lấy kỳ vọng.
2. Với chuyển động Brown, cả hai vế bằng $st$. Với cầu Brown, cả hai vế bằng $s(1 - u) t (1 - t)$. Với một hiệp phương sai dừng liên tục, phương trình là $r(a + b) r(0) = r(a) r(b)$, và bước cuối của chứng minh @prop:gpr-doob giải phương trình đó.
3. Đặt $a = 2H$. Khi đó $K(1, 3) = \frac12(1 + 3^a - 2^a)$, $K(2, 2) = 2^a$, $K(1, 2) = \frac12 2^a$ và $K(2, 3) = \frac12(2^a + 3^a - 1)$. Phương trình trở thành $g(a) = 3^a - 3 \cdot 2^a + 3 = 0$. Nó đúng với $a = 1$ và $a = 2$. Đạo hàm $g'(a) = 2^a \big( (\frac32)^a \ln 3 - 3 \ln 2 \big)$ có một không điểm, nên $g$ có nhiều nhất hai không điểm. Trong $0 < a < 2$, không điểm duy nhất là $a = 1$, tức là $H = \frac12$. Khi đó quá trình có tính chất Markov theo phần 2.
:::

::: solution exr:gpr-posterior
1. Cho $Aa = 0$. Khi đó $\operatorname{Var}(\sum_i a_i X_{t_i}) = \langle a, Aa \rangle = 0$, nên $\langle a, k(s) \rangle = \operatorname{Cov}(X_s, \sum_i a_i X_{t_i}) = 0$. Vậy $k(s)$ trực giao với hạt nhân của ma trận đối xứng $A$, và nó nằm trong ảnh của ma trận đó.
2. Hai nghiệm sai khác nhau một vectơ $a$ với $Aa = 0$, và $\langle a, Y - m_n \rangle$ có kỳ vọng $0$ và phương sai $0$. Đặt $R_s = X_s - \hat m(s)$. Các hiệp phương sai của $R_s$ với $Y$ là $k(s) - A w(s) = 0$. Phần còn lại của chứng minh định lý không thay đổi: $R$ độc lập với $Y$, và $\operatorname{Cov}(R_s, R_t) = \operatorname{Cov}(R_s, X_t) = K(s, t) - \langle w(s), k(t) \rangle$.
3. Ở đây $k(s) = (\cos s, \sin s, -\cos s)$, và hàng thứ ba của $A$ bằng đối của hàng thứ nhất. Một nghiệm là $w(s) = (\cos s, \sin s, 0)$. Vậy $\hat m(s) = X_0 \cos s + X_{\pi/2} \sin s$ và $\hat K(s, t) = \cos(s - t) - \cos s \cos t - \sin s \sin t = 0$. Hai giá trị xác định quỹ đạo, như trong @exr:gpr-cosine.
:::

::: solution exr:gpr-bridge-square
1. Đặt $S_n(t) = \sum_{k \le n} \sqrt{\lambda_k} Z_k e_k(t)$, với chuẩn $\|\cdot\|$ của $L^2$. Theo @eq:gpr-kl, $\mathbb{E}\|X - S_n\|^2 \to 0$, nên $\|S_n\| \to \|X\|$ theo trung bình bình phương, và hầu chắc chắn dọc theo một dãy con. Vì các $e_k$ trực chuẩn, $\|S_n\|^2 = \sum_{k \le n} \lambda_k Z_k^2$, đại lượng này tăng theo $n$. Vậy nó hội tụ hầu chắc chắn đến $\|X\|^2 = U$.
2. Theo định lý hội tụ đơn điệu, $\mathbb{E}[U] = \sum \lambda_k = \frac16$. Các tổng riêng có phương sai $2 \sum_{k \le n} \lambda_k^2$, và theo định lý hội tụ đơn điệu cho các mômen bậc hai, $\operatorname{Var} U = 2 \sum_k \frac{1}{k^4 \pi^4} = \frac{2}{90} = \frac{1}{45}$.
3. Với $v \ge 0$ ta có $\mathbb{E}[e^{-v Z_1^2}] = \frac{1}{\sqrt{2\pi}} \int e^{-(1 + 2v) z^2/2} \, dz = (1 + 2v)^{-1/2}$. Tính độc lập cho tích với các tổng riêng, và định lý hội tụ bị trội cho giới hạn.
:::

::: solution exr:gpr-displacement
1. Biến $D_t$ là giới hạn của các tổng Riemann, các tổng này là chuẩn quy tâm, và các phương sai của chúng hội tụ. Vậy $D_t$ có phân phối chuẩn, với phương sai
$$ \int_0^t \!\! \int_0^t \sigma^2 e^{-\lambda |s - u|} \, ds \, du = 2 \sigma^2 \int_0^t (t - h) e^{-\lambda h} \, dh = \frac{2 \sigma^2}{\lambda^2} (\lambda t - 1 + e^{-\lambda t}) =: v(t) . $$
Với $t$ nhỏ, phương sai gần $\sigma^2 t^2$, như với một vận tốc không đổi. Với $t$ lớn, nó gần $2 \sigma^2 t/\lambda$, như với chuyển động Brown.
2. Quá trình $D$ là một quá trình Gauss quy tâm, và $\mathbb{E}[(D_t - D_s)^2] = v(t - s)$ với $s \le t$ vì $V$ là quá trình dừng. Vậy $\operatorname{Cov}(D_s, D_t) = \frac12 (v(s) + v(t) - v(t - s))$. Với $2\sigma^2/\lambda = c$ ta có $v(t) = c \big( t - (1 - e^{-\lambda t})/\lambda \big) \to ct$. Vậy hiệp phương sai tiến đến $cs = c \min(s, t)$. Các hàm đặc trưng của các vectơ $(D_{t_1}, \ldots, D_{t_n})$ hội tụ, và cùng với chúng là hàm đặc trưng của mọi tổ hợp tuyến tính. Theo @thm:chf-cramer-wold, các phân phối hội tụ.
3. Hai trường hợp có các công thức khác nhau. Phần tóm tắt của bài báo lấy một vận tốc ban đầu cho trước $u_0$. Nó chứng tỏ rằng $s - \frac{u_0}{\beta}(1 - e^{-\beta t})$ có phân phối chuẩn, trong đó $s$ là độ dời và $\beta$ là $\lambda$ của ta. Vậy ở đó điểm xuất phát là cố định. Nếu $V_0 = v_0$ cố định thì $D_t$ có kỳ vọng $v_0 (1 - e^{-\lambda t})/\lambda$ và phương sai $\frac{\sigma^2}{\lambda^2} (2 \lambda t - 3 + 4 e^{-\lambda t} - e^{-2 \lambda t})$. Trung bình bình phương của $D_t$, lấy trung bình theo $v_0 \sim \mathcal{N}(0, \sigma^2)$, lại bằng $v(t)$.
:::

::: solution exr:gpr-mercer
1. Với $f$ liên tục, $\langle \mathcal{K} f, f \rangle = \iint K(s, t) f(s) f(t) \, ds \, dt$ là giới hạn của các tổng $m^{-2} \sum_{i,j} K(\frac im, \frac jm) f(\frac im) f(\frac jm) \ge 0$. Các hàm liên tục trù mật trong $L^2$, nên bất đẳng thức đúng với mọi $f$. Do đó $\lambda_k = \langle \mathcal{K} e_k, e_k \rangle \ge 0$, và $\lambda_k \ne 0$. Hàm $\mathcal{K} e_k$ liên tục, vì $K$ liên tục đều. Vậy $e_k = \mathcal{K} e_k/\lambda_k$ có một phiên bản liên tục.
2. Đặt $K_n = K - \sum_{k \le n} \lambda_k e_k(s) e_k(t)$, và gọi $\mathcal{K}_n$ là toán tử của nó. Khi đó $\langle \mathcal{K}_n f, f \rangle = \sum_{k > n} \lambda_k \langle f, e_k \rangle^2 \ge 0$. Nếu $K_n(t_0, t_0) < 0$ thì $K_n < 0$ trên $J \times J$ với một khoảng ngắn $J$ quanh $t_0$, và $f = \mathbf{1}_J$ cho một giá trị âm. Vậy $K_n(t, t) \ge 0$, và chặn trên suy ra khi cho $n \to \infty$.
3. Theo bất đẳng thức Cauchy-Schwarz
$$ \sum_{m < k \le n} \lambda_k |e_k(s) e_k(t)| \le \Big( \sum_{m < k \le n} \lambda_k e_k(s)^2 \Big)^{1/2} K(t, t)^{1/2} . $$
Nhân tử thứ nhất nhỏ khi $m$ lớn, và $K(t, t)$ bị chặn. Vậy chuỗi hội tụ đều theo $t$ đến một hàm liên tục $q_s(t)$. Cho $f \in L^2$. Khi đó $\int q_s f = \sum_k \lambda_k e_k(s) \langle f, e_k \rangle$. Theo cùng bất đẳng thức đó, chuỗi này hội tụ đều theo $s$, vì $\sum_k \lambda_k^2 e_k(s)^2 \le \lambda_1 K(s, s)$ và $\sum_k \langle f, e_k \rangle^2 \le \|f\|^2$. Trong $L^2$, tổng của nó là $\mathcal{K} f$. Cả hai đều liên tục theo $s$, nên $\int q_s f = \int K(s, t) f(t) \, dt$ với mọi $s$ và $f$, và $q_s = K(s, \cdot)$.
4. Với $t = s$, các tổng riêng của $\sum_k \lambda_k e_k(s)^2$ liên tục và tăng đến giới hạn liên tục $K(s, s)$. Theo định lý Dini, chúng hội tụ đều. Khi đó bất đẳng thức của phần 3 cho sự hội tụ đều và tuyệt đối trên $[0, 1]^2$.
5. Phần này cần đến bài báo [@mercer1909]. Hãy so sánh giả thiết của bài báo về $K$ với hai dạng dùng ở đây, tổng trên các điểm và tích phân kép với một hàm liên tục. Bước 1 và ý tưởng của bước 2 cho thấy với $K$ liên tục, hai dạng này tương đương.
:::

::: solution exr:gpr-fit
Các phần 1 và 2 là hai cột của bảng trong Mục 9.7, lấy từ `FitMaunaLoa` với $30$ điểm xuất phát và hạt giống $1$. Các tham số $\theta_1, \ldots, \theta_{11}$ là

- $195.2$, $127.4$, $2.816$, $145.8$, $1.506$, $0.6870$, $1.213$, $1$, $0.1990$, $0.1293$, $0.1975$ với hàm log hợp lý $-162.09$, sai số trung bình $2.30$ ppm, $50$ trong $120$ tháng nằm trong dải,
- $60.29$, $35.65$, $2.804$, $143.8$, $1.504$, $0.5869$, $1.057$, $1$, $0.1956$, $0.1267$, $0.1971$ với hàm log hợp lý $-162.27$, sai số trung bình $0.98$ ppm, $117$ trong $120$ tháng.

Phần 3. Quy tắc là quy tắc của bài giảng: lấy hàm log hợp lý cao nhất. Có $574$ tháng đến hết tháng 12 năm 2005. Từ $30$ điểm xuất phát, phép tìm kiếm kết thúc tại ba cực đại. Cực đại tốt nhất có hàm log hợp lý $-128.22$, đạt được từ $19$ điểm xuất phát, với $\theta_1 = 81.95$ và $\theta_2 = 76.89$. Với 2006 đến 2015, sai số trung bình của nó là $1.84$ ppm, và $94$ trong $120$ tháng nằm trong dải. Vào tháng 12 năm 2015, sai số là $4.63$ ppm và nửa độ rộng là $3.53$ ppm. Vậy quy tắc lại cho một dải quá hẹp.

Cực đại thứ hai, đạt được từ $9$ điểm xuất phát, có hàm log hợp lý $-130.16$, với $\theta_1 = 37.03$ và $\theta_2 = 20.08$. Sai số trung bình của nó là $-0.72$ ppm và cả $120$ tháng đều nằm trong dải, nhưng nửa độ rộng vào tháng 12 năm 2015 là $9.84$ ppm. Trong cả hai phép kiểm tra, cực đại có độ dài xu hướng ngắn hơn cho kết quả tốt hơn. Đây là một lý do để thử một quy tắc khác trên một thập kỷ mới. Nó không phải là một chứng minh rằng quy tắc đó đúng: hai thập kỷ đã gợi ý ra quy tắc không thể dùng để kiểm tra nó.
:::

::: solution exr:gpr-lean-min
Ma trận này nửa xác định dương, và đây là bất đẳng thức cho dạng toàn phương của nó.

```lean
import Mathlib.Probability.BrownianMotion.GaussianProjectiveFamily

open ProbabilityTheory

example (I : Finset NNReal) (a : I → ℝ) :
    0 ≤ a ⬝ᵥ (BrownianReal.covMatrix I).mulVec a := by
  simpa using (BrownianReal.posSemidef_covMatrix I).dotProduct_mulVec_nonneg a
```
:::
