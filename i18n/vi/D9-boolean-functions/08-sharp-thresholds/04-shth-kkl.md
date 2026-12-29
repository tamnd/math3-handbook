---
title: "Độ ảnh hưởng trên hình lập phương với các bit lệch"
source: content/D9-boolean-functions/08-sharp-thresholds/04-shth-kkl.md
source_hash: "1099b300"
translator: agent
reviewed_by: ""
---

Lấy hàm OR của $n$ bit tại xác suất tới hạn $p_c = 1 - 2^{-1/n}$ của nó. Tọa độ $i$ là tọa độ then chốt khi và chỉ khi mọi bit khác bằng $0$, nên $\operatorname{Inf}_i^{(p_c)} = 2^{-(n - 1)/n}$, lớn hơn $\frac{1}{2}$ một chút. Khi đó $p_c (1 - p_c) \mathbf{I}^{(p_c)} \approx (\ln 2/n)(n/2) \approx 0.35$, trong khi $\mu(1 - \mu) = \frac{1}{4}$. Vậy bất đẳng thức Poincaré gần là một đẳng thức, mặc dù cả $n$ tọa độ đều đóng vai trò như nhau. Với các bit cân đối, Chương 7 chứng minh rằng một tính đối xứng như vậy buộc tổng độ ảnh hưởng ít nhất phải có cỡ $\ln n$ khi phương sai là hằng số (@cor:kkln-transitive). Mục này chứng minh dạng cho các bit lệch: thừa số $\ln n$ trở thành $\ln n/\ln(1/p)$. Với hàm OR tại $p_c$, số này vào khoảng $1$, và cận có cỡ đúng.

## Tính đối xứng

Một hoán vị $\pi$ của $[n]$ tác động lên các điểm theo $(x \circ \pi)_k = x_{\pi(k)}$, như trong Chương 7. Một tập $A \subseteq \{0, 1\}^n$ là *bắc cầu* nếu với mọi $i, j \in [n]$ có một hoán vị $\pi$ với $\pi(j) = i$ sao cho, với mọi $x$, $x \circ \pi \in A$ khi và chỉ khi $x \in A$. Các hoán vị giữ nguyên $A$ tạo thành một nhóm, và điều kiện này nói rằng nhóm này có thể đưa một tọa độ bất kỳ đến một tọa độ bất kỳ khác. Hàm OR, hàm đa số và tập trên của @fig:shth-window là bắc cầu. Một hàm độc tài trên $n \ge 2$ bit thì không.

::: lemma lem:shth-equal (Các độ ảnh hưởng bằng nhau) {lean="none: planned for Math3/D9/Ch08Threshold.lean, which is not written yet"}
Cho $A \subseteq \{0, 1\}^n$ là bắc cầu và $0 \le p \le 1$. Khi đó $\operatorname{Inf}_i^{(p)}[A] = \operatorname{Inf}_j^{(p)}[A]$ với mọi $i, j$, nên mỗi độ ảnh hưởng bằng $\mathbf{I}^{(p)}[A]/n$.
:::

::: proof
Lấy $\pi$ với $\pi(j) = i$ giữ nguyên $A$, và cho $y = x \circ \pi$. Khi đó $x^{i \to b} \circ \pi = y^{j \to b}$ với $b = 0, 1$, vì tọa độ $j$ của $x \circ \pi$ là $x_{\pi(j)} = x_i$. Vậy $x^{i \to b} \in A$ khi và chỉ khi $y^{j \to b} \in A$, và $i$ là tọa độ then chốt tại $x$ khi và chỉ khi $j$ là tọa độ then chốt tại $y$. Nếu $x \sim \mu_p$ thì $y \sim \mu_p$, vì $y$ có cùng các tọa độ theo một thứ tự khác. Do đó hai xác suất bằng nhau.
:::

## Định lý

Cho $\lambda = \min(p, 1 - p)$, số nhỏ hơn trong hai xác suất của một bit. Định lý dùng cận siêu co của Chương 6 cho các bit lệch, với $\rho = \lambda^{1/4}/2$.

::: theorem thm:shth-kkl (Kahn, Kalai và Linial cho các bit lệch) {lean="none: planned for Math3/D9/Ch08Threshold.lean, which is not written yet"}
Cho $n \ge 1$, $0 < p < 1$, $\lambda = \min(p, 1 - p)$ và $L = \ln(1/\lambda)$. Cho $A \subseteq \{0, 1\}^n$ là bắc cầu, và viết $\mu = \mu_p(A)$.

1. Khi đó
$$ p(1 - p) \, \mathbf{I}^{(p)}[A] \ge \frac{\ln n}{40 L} \, \mu (1 - \mu) . $$ {#eq:shth-kkl}
2. Nếu $A$ là một tập trên và $p \le \frac{1}{2}$, thì
$$ \frac{d}{dp} \mu_p(A) \ge \frac{\ln n}{40 \, p \ln(1/p)} \, \mu (1 - \mu) . $$
:::

::: proof
*Kế hoạch.* Ta chặn trọng lượng Fourier của $f = 1_A$ ở các mức thấp bằng tính siêu co, và trọng lượng ở các mức cao bằng tổng độ ảnh hưởng. Nếu tổng độ ảnh hưởng nhỏ, hai cận cộng lại sẽ nhỏ hơn phương sai $\mu(1 - \mu)$.

*Thiết lập.* Cho $\sigma^2 = p(1 - p)$, $V = \mu(1 - \mu)$, $I = \mathbf{I}^{(p)}[A]$, $\delta_i = \operatorname{Inf}_i^{(p)}[A]$ và $K = \ln n/(40 L)$. Cho $\hat{f}(S)$ là các hệ số lệch $p$. Ta phải chỉ ra $\sigma^2 I \ge K V$. Chú ý rằng $\lambda \le \frac{1}{2}$, nên $L \ge \ln 2$, và $V \le \frac{1}{4}$.

*Trường hợp $K \le 1$.* Bất đẳng thức Poincaré (@cor:shth-influence-fourier) cho $\sigma^2 I \ge V \ge K V$. Trường hợp này bao gồm $n = 1$, khi đó $K = 0$.

*Trường hợp $K > 1$.* Khi đó $\ln n > 40 L \ge 40 \ln 2$. Giả sử $\sigma^2 I < K V$. Khi đó $V > 0$.

Bước 1: một tọa độ. Các biến $X_j = \varphi(x_j)$ độc lập, có trung bình $0$ và phương sai $1$, và mỗi biến nhận hai giá trị, với các xác suất $p$ và $1 - p$, mỗi xác suất ít nhất là $\lambda$. Cố định $i$, và cho $g_i$ như trong phần 3 của @prop:shth-basis. Nó là đa thức đa tuyến tính $\sum_{S \ni i} \hat{f}(S) X^{S \setminus \{i\}}$ của các biến này. Cho $\rho = \lambda^{1/4}/2$. Cận thứ hai của @prop:hypc-biased-noise cho $\lVert T_\rho g_i \rVert_2^2 \le \lVert g_i \rVert_{4/3}^2$. Giá trị $g_i(x)$ bằng $\pm \sigma$ khi $i$ là tọa độ then chốt tại $x$ và bằng $0$ trong trường hợp ngược lại. Vậy $\mathbb{E} \lvert g_i \rvert^{4/3} = \sigma^{4/3} \delta_i$, và

$$ \sum_{S \ni i} \rho^{2(\lvert S \rvert - 1)} \hat{f}(S)^2 = \lVert T_\rho g_i \rVert_2^2 \le \big( \sigma^{4/3} \delta_i \big)^{3/2} = \sigma^2 \delta_i^{3/2} . $$

Bước 2: các mức thấp. Theo @lem:shth-equal, $\delta_i = I/n$. Lấy tổng của Bước 1 theo $i$, và cho $\alpha = \rho^{-2} = 4 \lambda^{-1/2} > 1$:

$$ \sum_{S} \lvert S \rvert \, \alpha^{-(\lvert S \rvert - 1)} \hat{f}(S)^2 \le n \, \sigma^2 \Big( \frac{I}{n} \Big)^{3/2} = \sigma^2 I \Big( \frac{I}{n} \Big)^{1/2} . $$

Cho $k \ge 1$ là một số nguyên. Với $1 \le \lvert S \rvert \le k$, ta có $\lvert S \rvert \, \alpha^{-(\lvert S \rvert - 1)} \ge \alpha^{-(k - 1)}$. Vậy trọng lượng ở các mức từ $1$ đến $k$ nhiều nhất là $\alpha^{k - 1} \sigma^2 I (I/n)^{1/2}$.

Bước 3: các mức cao. Theo @cor:shth-influence-fourier, $\sum_{\lvert S \rvert > k} \hat{f}(S)^2 \le \frac{1}{k + 1} \sum_S \lvert S \rvert \, \hat{f}(S)^2 = \sigma^2 I/(k + 1)$.

Bước 4: mâu thuẫn. Lấy $k = \lceil 2K \rceil$, nên $2K \le k < 2K + 1$. Theo phần 2 của @prop:shth-basis, $V$ là trọng lượng ở các mức từ $1$ trở lên, nên Bước 2 và Bước 3 cho

$$ V \le \alpha^{k - 1} \sigma^2 I \Big( \frac{I}{n} \Big)^{1/2} + \frac{\sigma^2 I}{k + 1} . $$

Với $\sigma^2 I < K V$, số hạng thứ hai nhỏ hơn $K V/(2K + 1) < V/2$. Ngoài ra $I < K V/\sigma^2 \le K/(4\sigma^2)$, nên $(I/n)^{1/2} < K^{1/2}/(2\sigma \sqrt{n})$, và số hạng thứ nhất nhỏ hơn $\alpha^{k - 1} K^{3/2} V/(2\sigma \sqrt{n})$. Chia cho $V/2$ và dùng $k - 1 < 2K$ và $\alpha > 1$:

$$ 1 < \frac{K^{3/2} \alpha^{2K}}{\sigma \sqrt{n}} . $$

Lấy lôgarit. Trước hết, $\ln \alpha = \ln 4 + L/2 \le \frac{5}{2} L$, vì $\ln 4 = 2 \ln 2 \le 2L$. Vậy $2K \ln \alpha \le 5 K L = \frac{1}{8} \ln n$. Tiếp theo, $\sigma^2 \ge \lambda/2$, vì số lớn hơn trong hai số $p$ và $1 - p$ ít nhất là $\frac{1}{2}$. Vậy $-\ln \sigma \le \frac{1}{2}(L + \ln 2)$, và $L = \ln n/(40 K) < \ln n/40$. Vậy $-\ln \sigma < \frac{1}{80} \ln n + 0.347$. Cuối cùng, $K \le \ln n/(40 \ln 2)$, nên $\frac{3}{2} \ln K < \frac{3}{2} K \le 0.055 \ln n$. Gộp lại,

$$ \begin{aligned} 0 &< \tfrac{3}{2} \ln K + 2K \ln \alpha - \ln \sigma - \tfrac{1}{2} \ln n \\ &< (0.055 + 0.125 + 0.0125 - 0.5) \ln n + 0.347 = -0.3075 \ln n + 0.347 . \end{aligned} $$

Vế phải âm, vì $\ln n > 40 \ln 2 > 27$. Mâu thuẫn này chứng minh phần 1.

Phần 2. Với $p \le \frac{1}{2}$, $\lambda = p$. Theo @thm:shth-margulis-russo, $\frac{d}{dp} \mu_p(A) = I$, và phần 1 cho $I \ge K V/(p(1 - p)) \ge K V/p$.
:::

Hằng số $\frac{1}{40}$ còn rất xa hằng số tốt nhất. Tại $p = \frac{1}{2}$, Chương 7 cho một hằng số lớn hơn khoảng $6.3$ lần (@cor:kkln-transitive). Điểm chính của @thm:shth-kkl là dạng $\ln n/\ln(1/\lambda)$ của thừa số, với mọi $p$. Thừa số $1/\ln(1/\lambda)$ đến từ Bước 2. Với các mức đến $k$, ta mất một thừa số $\alpha^{k - 1}$, và $\ln \alpha = \ln 4 + \frac{1}{2} \ln(1/\lambda)$. Các độ ảnh hưởng nhỏ chỉ đem lại một thừa số khoảng $n^{-1/2}$. Vậy lập luận chỉ dùng được khi $k$ nhiều nhất là một hằng số nhân với $\ln n/\ln(1/\lambda)$.

Định lý cần tính đối xứng. Hàm độc tài trên $n$ bit có $\mathbf{I}^{(p)} = 1$ và $\mu = p$, nên $p(1 - p) \mathbf{I}^{(p)} = \mu(1 - \mu)$, và @eq:shth-kkl sai với $n > (1/\lambda)^{40}$. @exr:shth-no-symmetry yêu cầu tìm thêm ví dụ.

## Các hàm bộ lạc cho thấy cỡ đúng

Các hàm bộ lạc của @def:infl-tribes cho thấy cỡ này là đúng. Cho $w, s \ge 1$ và $n = ws$, và chia $[n]$ thành $s$ khối, mỗi khối gồm $w$ tọa độ. Cho $A$ là tập các điểm có toàn số một trên ít nhất một khối. Các phép dịch các khối và các hoán vị bên trong một khối giữ nguyên $A$, nên $A$ là bắc cầu, và $\mu_p(A) = 1 - (1 - p^w)^s$. Cố định $w$ và cho $s \to \infty$. Khi đó $p_c \to 0$, và @exr:shth-tribes chỉ ra

$$ \frac{p_c \ln(1/p_c)}{\ln n} \cdot \frac{d}{dp} \mu_p(A) \Big|_{p = p_c} \to \frac{\ln 2}{2} . $$

Phần 2 của @thm:shth-kkl nói rằng đại lượng này ít nhất là $\frac{1}{4} \cdot \frac{1}{40} = 0.00625$. Vậy cận có cỡ đúng với mọi $w$ cố định. Ở dạng của phần 1, thương $p(1 - p) \mathbf{I}^{(p)} L/(\mu(1 - \mu) \ln n)$ tại $p_c$ dần tới $2 \ln 2 \approx 1.39$. Vậy không hằng số nào lớn hơn $2 \ln 2$ có thể thay cho $\frac{1}{40}$.

::: check chk:shth-kkl

1. @thm:shth-kkl cho gì với một tập trên bắc cầu với $n = 10^{6}$ và $p = \frac{1}{2}$, tại một điểm có $\mu = \frac{1}{2}$? So sánh với bất đẳng thức Poincaré.
2. Trong chứng minh, tính bắc cầu được dùng ở đâu, và nếu không có nó thì Bước 2 sẽ cho gì?
3. Với hàm OR của $n$ bit tại $p_c$, tính hai vế của @eq:shth-kkl khi $n$ lớn.
:::
