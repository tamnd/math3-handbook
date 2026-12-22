---
title: "Lời giải"
source: content/N8-fourier-analysis/02-convergence-summability/solutions.md
source_hash: "d2112a8d"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:fejr-examples
1. $\sin \frac{k\pi}{2} = (-1)^{(k-1)/2}$ với $k$ lẻ, nên $S_N w(\frac{\pi}{2}) = \frac{4}{\pi} (1 - \frac13 + \frac15 - \dots)$, một tổng riêng của chuỗi Leibniz. Quy tắc dự đoán $w(\frac{\pi}{2}) = 1$, nên tổng của chuỗi phải là $\frac{\pi}{4}$.
2. $\sin \frac{k\pi}{2}$ bằng $0$ với $k$ chẵn, nên lại có $S_N v(\frac{\pi}{2}) = 2 (1 - \frac13 + \frac15 - \dots)$, giờ với tổng dự đoán là $\frac{\pi}{2}$.
3. Gần $\pi$, $w$ đi từ $1$ tới $-1$ và $v$ đi từ $\pi$ tới $-\pi$. Vậy $f$ đi từ $1 + \pi$ tới $-1 - \pi$, và trung bình của hai phía là $0$.
:::

::: answer chk:fejr-dirichlet
1. $1 + 2 \cos t = 0$ cho $t = \pm \frac{2\pi}{3}$. Dạng đóng triệt tiêu tại nơi $\frac{3t}{2}$ là một bội khác không của $\pi$, tức tại $t = \frac{2\pi j}{3}$, và trong $[-\pi, \pi]$ chỉ còn $j = \pm 1$.
2. $D_N * f(\theta) = \frac{1}{2\pi} \int D_N(t) e^{ik(\theta - t)} \, dt = e^{ik\theta} \sum_{|n| \le N} \frac{1}{2\pi} \int e^{i(n - k)t} \, dt$. Trung bình của $e^{i(n-k)t}$ bằng $1$ khi $n = k$ và bằng $0$ trong các trường hợp còn lại.
3. $L_N = \frac{1}{2\pi} \int |D_N| \ge \big| \frac{1}{2\pi} \int D_N \big| = 1$.
:::

::: answer chk:fejr-pointwise
1. $0$. Theo @prop:fejr-localization, $S_N f(0)$ có cùng dáng điệu giới hạn như $S_N 0(0) = 0$.
2. Giả thiết làm cho $G = \varphi \cot \frac{t}{2}$ khả tích. Số hạng chứa $\cos Nt$ chỉ cần $\varphi$ khả tích, điều này đúng vì $f$ khả tích.
3. Tại $0$, các giới hạn một phía là $1$ và $0$, nên giới hạn là $\frac12$. Tại $\frac{\pi}{2}$, hàm liên tục, và giới hạn là $1$. Tại $\pi$, giới hạn trái là $1$ và giới hạn phải là $f(-\pi+) = 0$, nên giới hạn là $\frac12$.
:::

::: answer chk:fejr-good-kernels
1. $K_n \ge 0$ và $\frac{1}{2\pi} (n + 1) \frac{2\pi}{n + 1} = 1$, nên các tính chất 1 và 2 đúng với $A = 1$. Với một $\delta$ cho trước, $K_n = 0$ trên $\delta \le |t| \le \pi$ ngay khi $\frac{2\pi}{n + 1} < \delta$. Tích chập $K_n * f(\theta)$ là trung bình của $f$ trên $[\theta - \frac{2\pi}{n+1}, \theta]$, nói chung không phải một đa thức lượng giác.
2. Nếu $K_n \ge 0$ thì $|K_n| = K_n$ và trung bình của $|K_n|$ bằng $1$.
3. Tính chất 3. Trung bình của $|1 + 2 \cos nt|$ trên $\delta \le |t| \le \pi$ không dần tới $0$: với $u = nt$, nó dần tới $\frac{\pi - \delta}{\pi}$ nhân với trung bình của $|1 + 2 \cos u|$ trên một chu kỳ.
:::

::: answer chk:fejr-fejer
1. Phần 2 cho $F_1(t) = \frac12 e^{-it} + 1 + \frac12 e^{it} = 1 + \cos t$. Phần 3 cho $\frac12 \sin^2 t / \sin^2 \frac{t}{2} = \frac12 \cdot 4 \cos^2 \frac{t}{2} = 1 + \cos t$.
2. Theo @eq:fejr-fejer-mean, $\sigma_N f = 0$ với $N = 0, 1, 2$, $\sigma_3 f = \frac14 \cos 3\theta$ và $\sigma_4 f = \frac25 \cos 3\theta$. Tổng quát, $\sigma_N f = (1 - \frac{3}{N + 1}) \cos 3\theta$ với $N \ge 3$, với sai số $\frac{3}{N + 1}$ theo chuẩn sup.
3. $f - g$ liên tục và có mọi hệ số bằng $0$, nên các trung bình Fejér của nó bằng $0$. Theo phần 1 của @thm:fejr-fejer, chúng hội tụ đều về $f - g$, nên $f - g = 0$ tại mọi điểm.
:::

::: answer chk:fejr-abel
1. $\cos 2\theta = \frac12 (e^{2i\theta} + e^{-2i\theta})$, nên $A_r f(\theta) = r^2 \cos 2\theta$. Với $z = re^{i\theta} = x + iy$, đây là $\operatorname{Re} z^2 = x^2 - y^2$, hàm điều hòa của N5.
2. $P_{0.8}(\pi) = \frac{0.36}{1 + 1.6 + 0.64} = \frac{1}{9}$, tức $\frac{1 - r}{1 + r}$, giá trị nhỏ nhất của $P_r$. Cận @eq:fejr-poisson-bound với $\delta = \pi$ là $\frac{0.36}{1.6 \cdot 2} = \frac{9}{80}$, lớn hơn $\frac19$.
3. Trung bình Abel là $\frac{1 - r^2}{1 - r^3} = \frac{1 + r}{1 + r + r^2}$, dần tới $\frac23$.
:::

::: answer chk:fejr-gibbs
1. Đạo hàm là $\frac{4}{\pi} (\cos \theta + \cos 3\theta) = \frac{8}{\pi} \cos 2\theta \cos \theta$, có các không điểm $\frac{\pi}{4}$, $\frac{\pi}{2}$ và $\frac{3\pi}{4}$ trong $(0, \pi)$. Các cực đại nằm tại $\frac{\pi}{4}$ và $\frac{3\pi}{4}$, với giá trị $\frac{8\sqrt2}{3\pi}$, và $\frac{\pi}{2}$ là một cực tiểu với giá trị $\frac{8}{3\pi}$. Ở đây $m = 2$, và $\frac{\pi}{4} = \frac{\pi}{N + 1}$, đúng như phần 2 nói.
2. Một hằng số $c$ chỉ thay đổi hệ số $\hat f(0)$, nên nó cộng $c$ vào mọi tổng riêng và vào hàm. Bước nhảy và độ vượt quá vẫn như cũ.
3. $0 \le \sigma_N f \le 1$ với mọi $N$, vì $F_N \ge 0$ có trung bình $1$. Các tổng riêng có thể ra khỏi $[0, 1]$: với hàm chỉ tiêu của $(0, \pi)$, tức $\frac12 (1 + w)$, chúng vượt lên trên $1$ gần $0+$, một lượng 8.95 phần trăm của bước nhảy $1$, như trong @thm:fejr-gibbs.
:::

::: answer chk:fejr-divergence
1. $B_{3,1} = \cos 2\theta - \cos 4\theta$, và $S_3 B_{3,1}(0) = 1$. $B_{4,2} = \cos 3\theta - \cos 5\theta + \frac12 (\cos 2\theta - \cos 6\theta)$, và $S_4 B_{4,2}(0) = 1 + \frac12 = \frac32$.
2. Nếu hai dải chồng lên nhau, $S_{m_q}$ sẽ cắt một khối khác ở giữa dải của nó. Phần được giữ lại có thể lớn ngang số hạng chính, với dấu bất kỳ, và cận dưới sẽ mất.
3. Định lý Carleson cần $f \in L^2(\mathbb{T})$. Hàm của Kolmogorov khả tích nhưng không bình phương khả tích.
:::

## Lời giải

::: solution exr:fejr-kernels-at-zero
Tại $t = 0$, mọi số hạng $e^{int}$ đều bằng $1$. Vậy $D_N(0) = 2N + 1$, và $F_N(0) = \sum_{|n| \le N} (1 - \frac{|n|}{N + 1}) = 2N + 1 - \frac{N(N + 1)}{N + 1} = N + 1$. Về các giới hạn, $\sin ((N + \frac12) t) / \sin \frac{t}{2} \to (N + \frac12)/\frac12 = 2N + 1$, và $\sin^2 (\frac{(N + 1) t}{2}) / \sin^2 \frac{t}{2} \to (N + 1)^2$, chia cho $N + 1$ thì được $N + 1$.
:::

::: solution exr:fejr-grandi
$s_N = 1$ khi $N$ chẵn và bằng $0$ khi $N$ lẻ. Vậy $\sigma_0 = 1$, $\sigma_1 = \frac12$, $\sigma_2 = \frac23$ và $\sigma_3 = \frac12$. Với $N = 2k$, có $k + 1$ số một trong $s_0, \dots, s_N$, nên $\sigma_{2k} = \frac{k + 1}{2k + 1}$. Với $N = 2k + 1$, có $k + 1$ số một trong $2k + 2$ số hạng, nên $\sigma_{2k+1} = \frac12$. Cả hai đều dần tới $\frac12$.
:::

::: solution exr:fejr-abel-sum
Chuỗi lũy thừa $\sum (-1)^n r^n$ có bán kính $1$, và có thể lấy đạo hàm từng số hạng bên trong đó: $\sum_{n \ge 1} (-1)^n n r^{n-1} = -\frac{1}{(1 + r)^2}$. Nhân với $r$. Khi $r \to 1-$, $-\frac{r}{(1 + r)^2} \to -\frac14$.
:::

::: solution exr:fejr-square-quarter
$w$ liên tục tại $\frac{\pi}{4}$ với giá trị $1$, nên $S_N w(\frac{\pi}{4}) \to 1$. Với $k$ lẻ, $\sin \frac{k\pi}{4} = \frac{\sqrt2}{2}$ khi $k \equiv 1, 3$ và bằng $-\frac{\sqrt2}{2}$ khi $k \equiv 5, 7 \pmod 8$. Vậy $\frac{4}{\pi} \cdot \frac{\sqrt2}{2} (1 + \frac13 - \frac15 - \frac17 + \dots) = 1$, và tổng của chuỗi là $\frac{\pi}{2\sqrt2}$. Giới hạn của các tổng riêng $S_N$ được lấy theo mọi $N$ lẻ, nên chuỗi hội tụ theo thứ tự đã cho.
:::

::: solution exr:fejr-cesaro-trig
$\hat P(\pm 1) = \hat P(\pm 2) = \frac12$, và các hệ số còn lại bằng $0$. Vậy $\sigma_0 P = 0$, $\sigma_1 P = \frac12 \cos \theta$, và $\sigma_N P = \frac{N}{N + 1} \cos \theta + \frac{N - 1}{N + 1} \cos 2\theta$ với $N \ge 2$. Khi đó $P - \sigma_N P = \frac{1}{N + 1} (\cos \theta + 2 \cos 2\theta)$, có giá trị tuyệt đối lớn nhất là $\frac{3}{N + 1}$, tại $\theta = 0$. Tổng riêng $S_N P$ giữ mọi số hạng bậc không quá $N$ với trọng $1$, trong khi $\sigma_N$ cho trọng $1 - \frac{|n|}{N + 1} < 1$ ứng với mọi số hạng có $n \ne 0$.
:::

::: solution exr:fejr-fejer-square
$\big| \sum_{k=0}^{N} e^{ikt} \big|^2 = \sum_{j,k=0}^{N} e^{i(k - j)t}$, và số cặp $(j, k)$ với $k - j = n$ là $N + 1 - |n|$. Theo phần 2 của @prop:fejr-fejer-formula, tổng này là $(N + 1) F_N(t)$. Vậy $F_N \ge 0$, và trung bình của nó là hệ số của $e^{i0t}$, bằng $1$. Với $t \notin 2\pi\mathbb{Z}$, $\sum_{k=0}^N e^{ikt} = \frac{e^{i(N+1)t} - 1}{e^{it} - 1}$, và $|e^{is} - 1| = 2 |\sin \frac{s}{2}|$ cho $\big| \sum e^{ikt} \big|^2 = \frac{\sin^2 ((N+1) t/2)}{\sin^2 (t/2)}$.
:::

::: solution exr:fejr-poisson-lebesgue
1. Hàm $1 - \cos t = 2 \sin^2 \frac{t}{2}$, và $|\sin \frac{t}{2}| \ge \frac{|t|}{\pi}$ khi $|t| \le \pi$. Vậy $1 - \cos t \ge \frac{2t^2}{\pi^2}$. Mẫu số của $P_r$ là $(1 - r)^2 + 2r (1 - \cos t) \ge 2r \cdot \frac{2t^2}{\pi^2} \ge \frac{2 t^2}{\pi^2}$ khi $r \ge \frac12$, và tử số là $1 - r^2 \le 2(1 - r)$. Ta được $P_r(t) \le \frac{\pi^2 (1 - r)}{t^2}$. Ngoài ra $P_r \le P_r(0) = \frac{1 + r}{1 - r} \le \frac{2}{1 - r}$.
2. Đặt $a = 1 - r$ và lấy $\Phi$, $\varepsilon$, $\eta$ và $J$ như trong chứng minh của @cor:fejr-lebesgue-points, với $a \le \eta$. Trên $|t| \le a$, dùng $P_r \le \frac{2}{a}$; phần này không quá $\frac{2}{2\pi a} \cdot 2\varepsilon a = \frac{2\varepsilon}{\pi}$. Trên vành $2^j a < |t| \le 2^{j+1} a$, dùng $P_r \le \frac{\pi^2 a}{4^j a^2}$; phần này không quá $\frac{\pi}{2 \cdot 4^j a} \cdot 2\varepsilon \, 2^{j+1} a = \frac{2\pi\varepsilon}{2^j}$, và tổng của chúng không quá $4\pi\varepsilon$. Trên $|t| > \frac{\eta}{2}$, $P_r \le \frac{4\pi^2 a}{\eta^2}$, và phần này dần tới $0$ cùng với $a$. Vì $P_r \ge 0$ có trung bình $1$, $\limsup_{r \to 1} |A_r f(\theta) - f(\theta)| \le (\frac{2}{\pi} + 4\pi) \varepsilon$.
:::

::: solution exr:fejr-holder
Với $c = f(\theta)$, $|\varphi(t)| \le |f(\theta + t) - f(\theta)| + |f(\theta - t) - f(\theta)| \le 2K t^\alpha$ khi $0 < t \le \eta$. Vậy $\int_0^\eta \frac{|\varphi(t)|}{t} \, dt \le 2K \int_0^\eta t^{\alpha - 1} \, dt = \frac{2K \eta^\alpha}{\alpha}$. Trên $[\eta, \pi]$, $\frac{|\varphi(t)|}{t} \le \frac{|\varphi(t)|}{\eta}$, là hàm khả tích. Vậy @thm:fejr-dini áp dụng được. Với $f = \sqrt{|\theta|}$ tại $0$, $|f(t) - f(0)| = |t|^{1/2}$, nên $\alpha = \frac12$ và $K = 1$, và $S_N f(0) \to 0$.
:::

::: solution exr:fejr-abel-not-cesaro
Các tổng riêng là $0, -1, 1, -2, 2, \dots$; bằng quy nạp, $s_{2k} = k$ và $s_{2k+1} = s_{2k} - (2k + 1) = -(k + 1)$, và $s_{2k+2} = -(k + 1) + (2k + 2) = k + 1$. Các cặp cho $s_{2j} + s_{2j+1} = -1$, nên $s_0 + \dots + s_{2k+1} = -(k + 1)$ và $\sigma_{2k+1} = -\frac12$. Cộng thêm $s_{2k+2} = k + 1$ cho tổng $0$ với $N = 2k + 2$, nên $\sigma_{2k} = 0$ với mọi $k$. Các trung bình dao động giữa $0$ và $-\frac12$. Để có chiều ngược của @prop:fejr-cesaro-abel, ta cần các trung bình Cesàro hội tụ, và chính điều đó không xảy ra; trung bình Abel $-\frac{r}{(1 + r)^2}$ vẫn dần tới $-\frac14$.
:::

::: solution exr:fejr-vallee-poussin
1. Theo phần 2 của @prop:fejr-fejer-formula, với $|n| \le N + 1$, $\hat T_N(n) = 2 \big( 1 - \frac{|n|}{2N + 2} \big) - \big( 1 - \frac{|n|}{N + 1} \big)^+ = 1$, trong đó $x^+ = \max(x, 0)$. Khi đó $T_N * e^{ik\theta} = \hat T_N(k) e^{ik\theta} = e^{ik\theta}$ với $|k| \le N + 1$.
2. Trung bình của $T_N$ là $2 - 1 = 1$, trung bình của $|T_N|$ không quá $2 + 1 = 3$, và $\int_{\delta \le |t| \le \pi} |T_N| \le 2 \int_{\delta \le |t|} F_{2N+1} + \int_{\delta \le |t|} F_N \to 0$. Tại $t = \frac{\pi}{N + 1}$, phần 3 của @prop:fejr-fejer-formula cho $F_{2N+1}(t) = 0$, vì $\sin \big( (N + 1) t \big) = \sin \pi = 0$. Nó cũng cho $F_N(t) = \frac{1}{(N + 1) \sin^2 (\pi / (2N + 2))} > 0$. Vậy $T_N \big( \frac{\pi}{N + 1} \big) < 0$ với mọi $N$.
3. $T_N * P = P$, nên $T_N * f - f = T_N * (f - P) - (f - P)$, và chuẩn sup của nó không quá $3 \lVert f - P \rVert_\infty + \lVert f - P \rVert_\infty$.
:::

::: solution exr:fejr-rate
1. Theo phần 1 của @prop:fejr-fejer-formula, $|\sigma_N f(\theta) - f(\theta)| \le \frac{1}{2\pi} \int_{-\pi}^{\pi} F_N(t) K |t| \, dt = \frac{K}{\pi} \int_0^\pi t F_N(t) \, dt$, vì $F_N$ là hàm chẵn.
2. Trên $[0, a]$, $t F_N(t) \le (N + 1) t$, với tích phân $\frac{(N + 1) a^2}{2} = \frac{1}{2(N + 1)}$. Trên $[a, \pi]$, $t F_N(t) \le \frac{\pi^2}{(N + 1) t}$, với tích phân $\frac{\pi^2}{N + 1} \log \frac{\pi}{a} = \frac{\pi^2 \log (\pi (N + 1))}{N + 1}$.
3. $\hat f(\pm 1) = \frac12$, nên $\sigma_N \cos = \frac{N}{N + 1} \cos$ với $N \ge 1$, và $\lVert \sigma_N f - f \rVert_\infty = \frac{1}{N + 1}$. Hàm này trơn hết mức có thể, vậy mà sai số vẫn có cấp $\frac1N$.
:::

::: solution exr:fejr-jordan-tauber
1. Với $n \ne 0$, hằng số $f(-\pi)$ có hệ số $0$. Với hàm tăng $p \ge 0$, viết $p(\theta) = \int_0^{p(\pi)} \mathbf{1}_{E_s}(\theta) \, ds$, trong đó $E_s = \{ p > s \}$ là một khoảng có đầu mút phải là $\pi$. Định lý Fubini cho $\int p(\theta) e^{-in\theta} \, d\theta = \int_0^{p(\pi)} \int_{E_s} e^{-in\theta} \, d\theta \, ds$. Tích phân bên trong trên một khoảng không quá $\frac{2}{|n|}$, nên $|\hat p(n)| \le \frac{p(\pi)}{\pi |n|}$. Điều tương tự đúng với $q$, và $p(\pi) + q(\pi) = V$ theo @thm:bv-jordan.
2. $(M + 1) \sigma_M - (N + 1) \sigma_N = \sum_{k=N+1}^{M} s_k = (M - N) s_N + \sum_{k=N+1}^{M} (s_k - s_N)$. Giải ra $s_N$ rồi trừ đi $\sigma_M$; đó là đẳng thức cần chứng minh. Với $N < k \le M$, $|s_k - s_N| \le \sum_{j=N+1}^{k} \frac{C}{j} \le \frac{C (M - N)}{N}$. Với $M = \lfloor (1 + \varepsilon) N \rfloor$ và $N$ lớn, $M - N \ge \frac{\varepsilon N}{2}$ và $\frac{M - N}{N} \le \varepsilon$. Vậy $|s_N - \sigma_M| \le \frac{2(N + 1)}{\varepsilon N} |\sigma_M - \sigma_N| + C \varepsilon$. Số hạng đầu dần tới $0$ vì $\sigma_M$ và $\sigma_N$ dần tới $s$. Vậy $\limsup |s_N - s| \le C\varepsilon$ với mọi $\varepsilon > 0$.
3. Tại một điểm $\theta$, chuỗi có các số hạng $a_0 = \hat f(0)$ và $a_n = \hat f(n) e^{in\theta} + \hat f(-n) e^{-in\theta}$, với $n |a_n| \le \frac{2V}{\pi}$ theo phần 1. Các trung bình Cesàro của nó là các $\sigma_N f(\theta)$, hội tụ về $\frac12 (f(\theta+) + f(\theta-))$ theo phần 3 của @thm:fejr-fejer, vì $f$ bị chặn và có các giới hạn một phía. Theo phần 2, các tổng riêng $S_N f(\theta)$ hội tụ về cùng giá trị đó.
:::

::: solution exr:fejr-gibbs-sawtooth
1. $Q_N'(x) = \sum_{k=1}^N \cos kx = \frac12 (D_N(x) - 1)$, và $Q_N(0) = 0$.
2. $\frac12 D_N(t) = \frac{\sin ((N + \frac12) t)}{t} + \frac12 h(t) \sin ((N + \frac12) t)$, và $\int_0^x \frac{\sin ((N + \frac12) t)}{t} \, dt = \operatorname{Si}((N + \frac12) x)$. Hàm $h$ thác triển được thành một hàm có đạo hàm liên tục trên $[0, \pi]$, nhờ chuỗi lũy thừa $h(t) = \frac{t}{12} + \dots$ của nó gần $0$. Với $M = N + \frac12$, $\int_0^x h(t) \sin Mt \, dt = \big[ -\frac{h(t) \cos Mt}{M} \big]_0^x + \frac{1}{M} \int_0^x h'(t) \cos Mt \, dt$, có giá trị tuyệt đối không quá $\frac{1}{M} \big( \max |h| + \pi \max |h'| \big)$.
3. Trên $[0, \pi]$, $Q_N(x) = \operatorname{Si}(Mx) - \frac{x}{2} + O(\frac1N)$. Tại $x = \frac{\pi}{M}$, giá trị này là $\operatorname{Si}(\pi) + O(\frac1N)$. Ở mọi điểm nó không quá $\operatorname{Si}(\pi) + O(\frac1N)$, vì $\operatorname{Si} \le \operatorname{Si}(\pi)$ và $x \ge 0$. Vậy cực đại dần tới $\operatorname{Si}(\pi)$. Trên $[\delta, \pi]$, $Mx \ge M\delta \to \infty$ và $\operatorname{Si}(Mx) \to \frac{\pi}{2}$ đều, nên $Q_N \to \frac{\pi - x}{2}$ đều. Giới hạn phải của sóng răng cưa tại $0$ là $\frac{\pi}{2}$ và bước nhảy là $\pi$, nên độ vượt quá bằng $\frac{\operatorname{Si}(\pi) - \pi/2}{\pi} = 0.0895$ bước nhảy.
:::

::: solution exr:fejr-tauber
$s_N - \sum_n a_n r^n = \sum_{n \le N} a_n (1 - r^n) - \sum_{n > N} a_n r^n$. Vì $1 - r^n = (1 - r)(1 + r + \dots + r^{n-1}) \le n(1 - r)$, tổng thứ nhất không quá $(1 - r) \sum_{n \le N} n |a_n|$. Trong tổng thứ hai, $|a_n| \le \frac{1}{N} \sup_{n > N} n |a_n|$ và $\sum r^n \le \frac{1}{1 - r}$. Với $r = 1 - \frac1N$, cận trên là $\frac1N \sum_{n \le N} n |a_n| + \sup_{n > N} n |a_n|$. Số hạng thứ hai dần tới $0$ vì $n a_n \to 0$, còn số hạng thứ nhất là một trung bình Cesàro của một dãy dần tới $0$, nên nó cũng dần tới $0$. Vì $\sum a_n r^n \to s$ khi $r = 1 - \frac1N \to 1$, ta có $s_N \to s$. Với $\sum (-1)^n n$, $n a_n = \pm n^2$ không dần tới $0$, và chuỗi này khả tổng Abel nhưng phân kỳ.
:::

::: solution exr:fejr-lebesgue-fejer-1900
1. Theo @eq:fejr-symmetric với $F_N$ thay cho $D_N$, $\sigma_N f(\theta) - c = \frac{1}{2\pi} \int_0^\pi F_N(t) \varphi(t) \, dt$, với $\varphi(t) = f(\theta + t) + f(\theta - t) - 2c$. Đặt $\Psi(r) = \int_0^r |\varphi|$, khi đó $\Psi(r) \le \varepsilon r$ với $r \le \eta$. Ba phần của chứng minh @cor:fejr-lebesgue-points, trên $[0, a]$, trên các vành và trên $[\frac{\eta}{2}, \pi]$, cho các cận $\frac{\varepsilon}{2\pi}$, $2\pi\varepsilon$ và $\frac{4\pi^2}{(N + 1)\eta^2} \cdot \frac{1}{2\pi} \int_0^\pi |\varphi|$.
2. Nếu các $f(\theta\pm)$ tồn tại và $c = \frac12 (f(\theta+) + f(\theta-))$, thì $\varphi(t) \to 0$ khi $t \to 0+$, nên $\Psi(h) = o(h)$. Không cần cận nào của $f$ ở xa $\theta$.
3. Tại $\frac{\pi}{2}$, $f$ trơn gần điểm đó, nên cả ba đều áp dụng được. Tại $0$, $\varphi(t) = 2 \log t - 2c$ với mọi $c$, và $\int_0^h |\varphi| \ge h \log \frac1h$ với $h$ nhỏ, nên phần 1 không áp dụng được. Tiêu chuẩn Dini cũng không áp dụng được, và tiêu chuẩn Dirichlet-Jordan cũng vậy, vì $f$ có biến phân không bị chặn gần $0$. Vậy không tiêu chuẩn nào trong ba tiêu chuẩn áp dụng được tại $0$; thật vậy, $f(0\pm) = -\infty$.
:::

::: solution exr:fejr-dense-divergence
1. Mỗi số hạng không quá $\frac{2(1 + \pi)}{q^2}$, nên chuỗi hội tụ đều. Hệ số của $g(\theta - x)$ tại $n$ là $\hat g(n) e^{-inx}$, nên $S_N$ giao hoán với các phép tịnh tiến.
2. Dải của khối thứ $q$ vẫn là $n_q \le |j| \le 3 n_q$, vì phép tịnh tiến không làm dịch các tần số. Như trong chứng minh của @thm:fejr-divergent, $S_{m_q} f = \sum_{p < q} \frac{1}{p^2} B_p(\theta - x_p) + \frac{1}{q^2} S_{m_q} B_q(\theta - x_q)$. Tại $\theta = x_q$, số hạng cuối là $\frac{1}{q^2} \sum_{k \le n_q} \frac1k \ge q \log 2$, và các số hạng khác có giá trị tuyệt đối không quá $\frac{2(1 + \pi)}{p^2}$.
3. Một bội hữu tỉ $x$ của $\pi$ bằng $x_q$ với vô số $q$, và với những chỉ số ấy, $S_{m_q} f(x) \ge q \log 2 - 2(1 + \pi) \frac{\pi^2}{6}$, là đại lượng không bị chặn.
:::

::: solution exr:fejr-gibbs-compute
Chương trình của @alg:fejr-gibbs cho các đỉnh $1.18233$, $1.17901$ và $1.17898$, tại các điểm lệch không quá $10^{-12}$ so với $\frac{\pi}{N + 1}$, đúng như phần 2 của @thm:fejr-gibbs dự đoán. Công thức Simpson cho $\operatorname{Si}(\pi) = 1.85194$ và $\frac{2}{\pi} \operatorname{Si}(\pi) = 1.17898$. Hiệu giữa các đỉnh và giới hạn, nhân với $(N + 1)^2$, gần bằng $\frac13$ với $N = 99$ và $999$. Vậy các đỉnh tiến tới giới hạn như $\frac{1}{3 (N + 1)^2}$, và $N = 999$ đã cho năm chữ số đúng.
:::

::: solution exr:fejr-lean-summable
Bổ đề của Mathlib phát biểu kết quả với một phép nhân vô hướng, và `smul_eq_mul` biến nó thành một tích.

```lean
import Mathlib.Analysis.Fourier.AddCircle

example {T : ℝ} [Fact (0 < T)] (f : C(AddCircle T, ℂ)) (h : Summable (fourierCoeff f))
    (x : AddCircle T) :
    HasSum (fun n : ℤ => fourierCoeff f n * fourier n x) (f x) := by
  simpa [smul_eq_mul] using has_pointwise_sum_fourier_series_of_summable h x
```

Chứng minh trong Mathlib dùng cùng lập luận về tính duy nhất, nhưng lấy tính duy nhất từ tính đầy đủ của cơ sở Fourier trong $L^2$ (`hasSum_fourier_series_L2`), không phải từ định lý Fejér.
:::
