---
title: "Bài tập"
source: content/N16-ergodic-theory/06-continued-fraction-digits/exercises.md
source_hash: "c9ced4d9"
translator: agent
reviewed_by: ""
---

::: exercise exr:gkm-sqrt2 {level=1}
Tìm bốn chữ số đầu tiên của $\sqrt 2 - 1$. Những chữ số nào có tần suất dương, và vì sao điều này không mâu thuẫn với @cor:gkm-frequencies?
:::

::: exercise exr:gkm-interval-111 {level=1}
Tìm khoảng $I(1, 1, 1)$, độ dài và độ đo Gauss của nó. Tìm cả độ đo Gauss của $[0, \frac12]$, và so sánh nó với độ dài.
:::

::: exercise exr:gkm-ten {level=1}
Trong các chữ số của hầu mọi số, tỉ lệ các chữ số ít nhất bằng $10$ là bao nhiêu? So sánh nó với $m \{ a_1 \ge 10 \}$.
:::

::: exercise exr:gkm-pair {level=2}
Tính tần suất của cặp $(1, 1)$ trong các chữ số của hầu mọi số. Sau một chữ số $1$, khả năng gặp một chữ số $1$ cao hơn hay thấp hơn?
:::

::: exercise exr:gkm-arithmetic {level=2}
Chứng minh rằng $\frac1n (a_1 + \dots + a_n) \to \infty$ với hầu mọi $x$.
:::

::: exercise exr:gkm-harmonic {level=2}
Chứng minh rằng trung bình điều hòa $n \big/ \sum_{j \le n} \frac{1}{a_j}$ có cùng một giới hạn $H$ với hầu mọi $x$. Viết $\frac1H$ thành một chuỗi. Giá trị của nó là $H = 1.7454\dots$
:::

::: exercise exr:gkm-error-rate {level=2}
Chứng minh rằng $\frac1n \log \lvert x - \frac{p_n}{q_n} \rvert \to - \frac{\pi^2}{6 \log 2}$ với hầu mọi $x$.
:::

::: exercise exr:gkm-pair-law {level=2}
Cho $x$ có phân phối $\mu$. Chứng minh rằng với mỗi hàm liên tục $f : [0, 1]^2 \to \mathbb{R}$, trung bình của $f \big( G^n x, \frac{q_{n-1}(x)}{q_n(x)} \big)$ dần tới $\int f \, d\widehat\mu$. Gợi ý: chọn cả $y$ ngẫu nhiên, và dùng @prop:gkm-extension.
:::

::: exercise exr:gkm-quadratic {level=3}
Cho $x \in X$. Chứng minh rằng các chữ số của $x$ lặp lại từ một vị trí nào đó trở đi khi và chỉ khi $x$ là một số vô tỉ bậc hai. Gợi ý: nếu $A x^2 + B x + C = 0$, hãy tìm một phương trình bậc hai cho mỗi $G^n x$, và chỉ ra rằng các số nguyên trong đó luôn bị chặn.
:::

::: exercise exr:gkm-periodic {level=3}
Cho các chữ số của $x$ lặp lại từ một vị trí nào đó trở đi, với chu kỳ $b_1, \dots, b_r$. Tìm giới hạn của trung bình nhân của các chữ số. Với mỗi $M$, tìm một số vô tỉ bậc hai có giới hạn lớn hơn $M$, và một số có giới hạn cách $K_0$ không quá $10^{-6}$.
:::

::: exercise exr:gkm-even {level=3}
Trong các chữ số của hầu mọi số, tỉ lệ các chữ số chẵn là bao nhiêu? Viết nó thành $\log_2$ của một tích, và tìm tích ấy bằng các công thức $\Gamma(s + 1) = s \, \Gamma(s)$ và $\frac{\Gamma(n + s)}{\Gamma(n)} n^{-s} \to 1$.
:::

::: exercise exr:gkm-bounded {level=3}
Cho $x$ là số vô tỉ và $M = \limsup a_n < \infty$. Chứng minh rằng $\frac{1}{M + 2} \le \liminf_{q \to \infty} q^2 \min_p \lvert x - \frac pq \rvert \le \frac1M$. Nếu $a_n \le M$ với mọi $n \ge 1$, chứng minh rằng $\lvert x - \frac pq \rvert \ge \frac{1}{(M + 2) q^2}$ với mọi phân số.
:::

::: exercise exr:gkm-log {level=3}
Chứng minh rằng với hầu mọi $x$ có vô hạn phân số với $\lvert x - \frac pq \rvert < \frac{1}{q^2 \log q}$. Hãy suy ra điều này từ @thm:gkm-borel-bernstein và @thm:gkm-levy, không dùng @thm:gkm-khinchin-approx.
:::

::: exercise exr:gkm-monotone {level=3}
Cho $P$ là toán tử chuẩn hóa của @eq:gkm-operator. Chứng minh rằng $Pf$ không tăng nếu $f$ không giảm. Kết luận rằng $m \{ G^n x < t \} - \log_2(1 + t)$ có dấu $(-1)^{n+1}$ hoặc bằng $0$, với mỗi $t$.
:::

::: exercise exr:gkm-largest {level=4 source=iosifescukraaikamp2002}
Gọi $L_n$ là chữ số lớn nhất trong $n$ chữ số đầu tiên. Chứng minh rằng $\mu \{ x : L_n(x) \le \frac{s n}{\log 2} \} \to e^{-1/s}$ với mỗi $s > 0$. Gợi ý: cắt $1, \dots, n$ thành $k$ khối có khoảng trống ở giữa, và dùng @lem:gkm-contraction.
:::

::: exercise exr:gkm-nearest {level=4 source=nakada1981}
Cho $T : [0, \frac12] \to [0, \frac12]$ với $T0 = 0$ là ánh xạ đưa $x$ tới khoảng cách từ $\frac1x$ đến số nguyên gần nhất. Chứng minh rằng $T$ bảo toàn độ đo xác suất với mật độ
$$ \frac{1}{\log \varphi} \Big( \frac{1}{\varphi + x} + \frac{1}{\varphi^2 - x} \Big) , \qquad \varphi = \frac{1 + \sqrt 5}{2} . $$
:::

::: exercise exr:gkm-cube-root {level=2 compute=true}
Tính các chữ số của $\sqrt[3]{2}$ mà $10^4$ chữ số thập phân đầu tiên của nó xác định. So sánh với Mục 6.5 các tỉ lệ của các chữ số từ $1$ đến $5$, trung bình nhân, $\frac1n \log q_n$ và số chữ số ứng với mỗi chữ số thập phân.
:::

::: exercise exr:gkm-lean {level=2 lean=true}
Cho $a : \mathbb{N} \to \mathbb{Z}$, và định nghĩa $p_n$ và $q_n$ bằng @eq:gkm-recurrence, bắt đầu từ $p_{-1} = 1$, $q_{-1} = 0$, $p_0 = 0$, $q_0 = 1$. Chứng minh trong Lean với Mathlib rằng $p_{n-1} q_n - p_n q_{n-1} = (-1)^n$.
:::

## Cùng trao đổi

Một người bạn tính một triệu chữ số của liên phân số của một hằng số mới. Trung bình nhân là $2.6855$, và người bạn nói: “Vậy hằng số này tuân theo luật Gauss.” Phép tính ấy đã cho thấy điều gì?
