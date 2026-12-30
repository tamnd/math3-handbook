---
title: Định lý hội tụ Doob
source: content/P3-probability-theory/11-martingale-convergence/03-mconv-doob.md
source_hash: "9dcdeab7"
translator: agent
reviewed_by: ""
---

Một quỹ đạo không hội tụ thì cắt qua một khoảng nào đó có các đầu mút hữu tỉ vô hạn lần. Bất đẳng thức lần vượt lên nói rằng một martingale dưới bị chặn trong $L^1$ chỉ cắt qua mỗi khoảng hữu hạn lần.

::: theorem thm:mconv-doob (Định lý hội tụ Doob)
Cho $(X_n)$ là một martingale dưới với $\sup_n \mathbb{E}[X_n^+] < \infty$. Khi đó $X_n$ hội tụ hầu chắc chắn tới một giới hạn $X_\infty$, và $\mathbb{E}\lvert X_\infty \rvert < \infty$.
:::

::: proof
Đặt $K = \sup_n \mathbb{E}[X_n^+]$, và cố định các số hữu tỉ $a < b$. Các số đếm $U_n[a, b]$ tăng tới số $U_\infty[a, b]$ của mọi lần vượt lên. Theo @thm:mconv-upcrossing và $(x - a)^+ \le x^+ + \lvert a \rvert$,
$$ (b - a) \, \mathbb{E}\big[U_n[a, b]\big] \le K + \lvert a \rvert \quad \text{với mỗi } n . $$
Theo định lý hội tụ đơn điệu (N6, @thm:mct-monotone), $\mathbb{E}\big[U_\infty[a, b]\big] < \infty$, nên $U_\infty[a, b] < \infty$ hầu chắc chắn. Trên biến cố $\{\liminf_n X_n < a < b < \limsup_n X_n\}$, quỹ đạo có vô hạn lần vượt lên qua $[a, b]$, nên biến cố này là không đáng kể. Hợp của các biến cố này theo đếm được các cặp hữu tỉ cũng là không đáng kể. Ngoài hợp này, $\liminf_n X_n = \limsup_n X_n$, nên $X_n$ hội tụ trong $[-\infty, \infty]$ hầu chắc chắn.

Về tính khả tích, bổ đề Fatou (N6, @thm:mct-fatou) cho $\mathbb{E}[X_\infty^+] \le \liminf_n \mathbb{E}[X_n^+] \le K$. Vì $\mathbb{E}[X_n] \ge \mathbb{E}[X_0]$,
$$ \mathbb{E}[X_n^-] = \mathbb{E}[X_n^+] - \mathbb{E}[X_n] \le K - \mathbb{E}[X_0] , $$
và bổ đề Fatou cho $\mathbb{E}[X_\infty^-] \le K - \mathbb{E}[X_0]$. Vậy $\mathbb{E}\lvert X_\infty \rvert < \infty$, và nói riêng $X_\infty$ hữu hạn hầu chắc chắn.
:::

::: lean thm:mconv-doob
:::

Đây là **định lý hội tụ martingale**. Cùng phép tính đó cho thấy $\sup_n \mathbb{E}[X_n^+] < \infty$ đúng khi $\sup_n \mathbb{E}\lvert X_n \rvert < \infty$, nên điều kiện nói rằng martingale dưới bị chặn trong $L^1$. Với một martingale trên, hãy áp dụng định lý cho $-X$.

::: proposition prop:mconv-supermartingale (Các martingale trên không âm hội tụ)
Cho $(X_n)$ là một martingale trên với $X_n \ge 0$ với mỗi $n$. Khi đó $X_n \to X_\infty$ hầu chắc chắn, và $\mathbb{E}[X_\infty] \le \mathbb{E}[X_0]$.
:::

::: proof
$(-X_n)$ là một martingale dưới với $(-X_n)^+ = 0$, nên @thm:mconv-doob áp dụng được. Theo bổ đề Fatou, $\mathbb{E}[X_\infty] \le \liminf_n \mathbb{E}[X_n] \le \mathbb{E}[X_0]$.
:::

::: lean prop:mconv-supermartingale
:::

## Ba ví dụ

Định lý cho hội tụ hầu chắc chắn và không hơn. Ví dụ thứ nhất cho thấy các kỳ vọng không nhất thiết hội tụ.

::: proposition prop:mconv-not-l1 (Một martingale không hội tụ theo trung bình) {lean="none: thư viện này chưa chứng minh rằng bước ngẫu nhiên công bằng hầu chắc chắn đến được 1"}
Cho $S_n$ là bước ngẫu nhiên công bằng xuất phát từ $0$, cho $\tau = \min\{n : S_n = 1\}$ và $X_n = S_{\tau \wedge n}$. Khi đó $\tau < \infty$ và $X_n \to 1$ hầu chắc chắn, trong khi $\mathbb{E}[X_n] = 0$ với mỗi $n$. Vậy $X_n$ không hội tụ trong $L^1$.
:::

::: proof
$(X_n)$ là một martingale (@prop:mart-stopped) với $X_n \le 1$, nên $\mathbb{E}[X_n^+] \le 1$, và $X_n$ hội tụ hầu chắc chắn tới một giới hạn hữu hạn theo @thm:mconv-doob. Các bước của $X$ là $\pm 1$ cho tới $\tau$ và bằng $0$ sau đó. Một quỹ đạo hội tụ có giá trị nguyên thì là hằng kể từ một thời điểm nào đó, nên $\tau < \infty$, và giới hạn là $X_\tau = 1$. Vì $\mathbb{E}[X_n] = \mathbb{E}[X_0] = 0$, $\mathbb{E}\lvert X_n - 1 \rvert \ge 1 - \mathbb{E}[X_n] = 1$.
:::

Chứng minh lại cho thấy $\tau < \infty$, mà không cần tính toán gì. Kỳ vọng giữ ở mức $0$ vì các bước ngẫu nhiên chưa dừng nằm rất xa bên dưới $0$. Theo nguyên lý phản xạ (D1, Chương 3), $\mathbb{P}(\tau > n) = \mathbb{P}(S_n = 0) = 0.0796$ với $n = 100$, và các bước ngẫu nhiên này có trung bình $-0.9204 / 0.0796 = -11.56$. Hàm Go `StoppedWalk` chạy $100\,000$ bước ngẫu nhiên với hạt giống $5$ và thấy $0.9206$ đã dừng và trung bình $-11.51$ cho các bước ngẫu nhiên còn lại. @fig:mconv-not-l1 cho thấy các quỹ đạo.

::: figure fig:mconv-not-l1 {fig=p3-mconv-not-l1 width=1.0 panels=2}
Bước ngẫu nhiên công bằng bị dừng tại $1$, từ hạt giống numpy $5$. (a) Hai mươi quỹ đạo bị dừng cho tới $n = 400$. Phần lớn đạt tới $1$ sớm, và một số ít lang thang rất xa bên dưới. (b) Với $10\,000$ bước ngẫu nhiên, tỉ lệ đã dừng tính tới thời điểm $n$ (đường cong đi lên) và trung bình của $X_n$ (nằm ngang tại $0$).
:::

::: proposition prop:mconv-polya (Giới hạn của bình Pólya) {lean="none: thư viện này chưa định nghĩa mô hình bình Pólya"}
Trong bình Pólya bắt đầu với $r$ bi đỏ và $b$ bi xanh, $M_n \to M_\infty$ hầu chắc chắn, và $M_\infty$ có mật độ beta $\beta_{r,b}$ của @eq:mconv-mixture. Với $r = b = 1$, giới hạn có phân phối đều trên $[0, 1]$.
:::

::: proof
$(M_n)$ là một martingale với giá trị trong $[0, 1]$, nên nó hội tụ hầu chắc chắn theo @thm:mconv-doob. Cho $f$ liên tục trên $[0, 1]$. Theo @eq:mconv-mixture, $\mathbb{E}[f(M_n)] = \int_0^1 g_n(\theta) \, \beta_{r,b}(\theta) \, d\theta$, trong đó $g_n(\theta) = \mathbb{E}\big[f\big((r + N)/(n + r + b)\big)\big]$ với $N$ có phân phối nhị thức với các tham số $n$ và $\theta$. Theo luật yếu, $(r + N)/(n + r + b) \to \theta$ theo xác suất, nên $g_n(\theta) \to f(\theta)$ theo định lý hội tụ bị chặn. Lại theo định lý hội tụ bị chặn, $\mathbb{E}[f(M_n)] \to \int_0^1 f \beta_{r,b}$. Ngoài ra $\mathbb{E}[f(M_n)] \to \mathbb{E}[f(M_\infty)]$, nên $M_\infty$ có phân phối $\beta_{r,b}$.
:::

Ví dụ thứ ba là quá trình phân nhánh của P1 (@def:branching-process), với phân phối số con $(p_k)$ có trung bình $m \in (0, \infty)$.

::: proposition prop:mconv-branching (Quá trình phân nhánh) {lean="none: thư viện này chưa định nghĩa quá trình phân nhánh"}
Cho $(Z_n)$ là một quá trình phân nhánh có số con trung bình $m \in (0, \infty)$, và $\mathcal{F}_n = \sigma(Z_0, \ldots, Z_n)$.

1. $W_n = Z_n / m^n$ là một martingale không âm, nên $W_n \to W$ hầu chắc chắn.
2. Nếu $m \le 1$ và $p_1 < 1$, thì $Z_n = 0$ với mọi $n$ đủ lớn, hầu chắc chắn.
:::

::: proof
1. Theo $\mathcal{F}_n$, $Z_{n+1}$ là tổng của $Z_n$ số con độc lập, nên $\mathbb{E}[Z_{n+1} \mid \mathcal{F}_n] = m Z_n$, và $W$ là một martingale. Áp dụng @prop:mconv-supermartingale.
2. Giờ $\mathbb{E}[Z_{n+1} \mid \mathcal{F}_n] = m Z_n \le Z_n$, nên $(Z_n)$ là một martingale trên không âm, và nó hội tụ hầu chắc chắn. Các giá trị của nó là số nguyên, nên nó là hằng kể từ một thời điểm nào đó. Cố định $k \ge 1$. Vì $p_1 < 1$, hoặc $p_0 > 0$ hoặc $p_j > 0$ với một $j \ge 2$ nào đó. Vậy $Z_{n+1} \ne k$ khi $Z_n = k$ với một xác suất $c_k > 0$ nào đó, và $\mathbb{P}(Z_N = Z_{N+1} = \cdots = Z_{N+i} = k) \le (1 - c_k)^i$ theo tính chất Markov. Cho $i \to \infty$, và lấy hợp theo $N$: quỹ đạo dừng lại ở $k$ với xác suất $0$. Vậy hằng số đó là $0$.
:::

Phần 2 là phần 2 của @thm:extinction-probability với $m \le 1$, được chứng minh mà không dùng hàm sinh. Với $m > 1$, giới hạn $W$ đo sự tăng trưởng: $Z_n \approx W m^n$. Lấy phân phối số con $p_0 = p_1 = \frac14$ và $p_2 = \frac12$ của P1, với $m = \frac54$ và xác suất tuyệt chủng $q = \frac12$. Phương sai của số con là $\frac{11}{16}$, và $\operatorname{Var}(W_n) = \frac{11}{16} (1 - m^{-n}) / (m(m - 1))$ (@exr:mconv-branching-l2). Hàm Go `Branching` chạy $20\,000$ quá trình trong $30$ thế hệ với hạt giống $6$. Nó thấy trung bình $0.9865$ và phương sai $2.2266$ của $W_{30}$, so với $1$ và $2.1973$, và $Z_{30} = 0$ trong $0.5072$ số lần chạy, so với $\mathbb{P}(Z_{30} = 0) = 0.49997$. @fig:mconv-branching cho thấy hai mươi lần chạy.

::: figure fig:mconv-branching {fig=p3-mconv-branching width=1.0}
$W_n = Z_n / m^n$ với hai mươi quá trình phân nhánh có $p_0 = p_1 = \frac14$, $p_2 = \frac12$ và $m = \frac54$, từ hạt giống numpy $6$. Khoảng một nửa số lần chạy bị tuyệt chủng và cho $W = 0$. Các lần chạy còn lại ổn định ở các mức dương ngẫu nhiên.
:::

::: check chk:mconv-doob
1. Bước ngẫu nhiên công bằng $S_n$ có thỏa mãn điều kiện của @thm:mconv-doob không? Nó có hội tụ không?
2. Cho $X_n = \prod_{k \le n} \xi_k$ với các $\xi_k \ge 0$ độc lập cùng phân phối, có trung bình $1$ và không phải hằng số. Chứng minh rằng $X_n$ hội tụ hầu chắc chắn, và chứng minh rằng giới hạn bằng $0$.
3. Trong @prop:mconv-not-l1, vì sao giới hạn không thỏa mãn $\mathbb{E}[X_\infty] = \mathbb{E}[X_0]$?
:::
