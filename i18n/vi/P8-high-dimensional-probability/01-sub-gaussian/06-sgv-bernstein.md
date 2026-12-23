---
title: "Bất đẳng thức Bernstein"
source: content/P8-high-dimensional-probability/01-sub-gaussian/06-sgv-bernstein.md
source_hash: "11f40db3"
translator: agent
reviewed_by: ""
---

Cận $\mathbb{E}[e^{\lambda X}] \le e^{K^2\lambda^2}$ chỉ đúng khi $|\lambda| \le \frac{1}{K}$, và điều này giải thích hai chế độ trong @sec:sgv-opening. Phương pháp Chernoff cần một $\lambda$ tỉ lệ với độ lệch $t$. Khi $t$ nhỏ, giá trị $\lambda$ đó được phép dùng, và kết quả là $e^{-ct^2}$. Khi $t$ lớn, giá trị tốt nhất được phép dùng là đầu mút của khoảng, không phụ thuộc vào $t$, và kết quả là $e^{-ct}$.

## Các số hạng dưới mũ

::: theorem thm:sgv-bernstein (Bất đẳng thức Bernstein cho tổng) {lean="none: Mathlib không có chuẩn Orlicz"}
Cho $X_1, \ldots, X_n$ độc lập, có kỳ vọng 0 và $\lVert X_i \rVert_{\psi_1} \le K_i$, trong đó $K_i > 0$. Đặt $V = \sum_i K_i^2$ và $M = \max_i K_i$. Khi đó với mọi $t \ge 0$
$$ \mathbb{P}\Big(\sum_{i=1}^n X_i \ge t\Big) \le \exp\Big(-\min\Big(\frac{t^2}{4V}, \frac{t}{2M}\Big)\Big) . $$ {#eq:sgv-bernstein}
Nếu mọi $K_i \le K$ thì với mọi vectơ $a \in \mathbb{R}^n$ có $a \ne 0$
$$ \mathbb{P}\Big(\Big|\sum_{i=1}^n a_iX_i\Big| \ge t\Big) \le 2\exp\Big(-\min\Big(\frac{t^2}{4K^2|a|^2}, \frac{t}{2K\max_i|a_i|}\Big)\Big) . $$ {#eq:sgv-bernstein-weights}
:::

Định lý này và định lý tiếp theo là **bất đẳng thức Bernstein cho tổng**.

::: proof
Đặt $S = \sum_i X_i$. Theo @prop:sgv-psi1, $\mathbb{E}[e^{\lambda X_i}] \le e^{K_i^2\lambda^2}$ với $0 \le \lambda \le \frac{1}{M}$, vì $\frac{1}{M} \le \frac{1}{K_i}$. Tính độc lập và cận Chernoff cho
$$ \mathbb{P}(S \ge t) \le e^{V\lambda^2 - \lambda t} \qquad \text{với } 0 \le \lambda \le \frac{1}{M} . $$
Nếu $t \le 2V/M$ thì $\lambda = t/(2V)$ được phép dùng, và số mũ là $-t^2/(4V)$. Nếu $t > 2V/M$, lấy $\lambda = \frac{1}{M}$. Khi đó $V < tM/2$, và số mũ là $\frac{V}{M^2} - \frac{t}{M} < \frac{t}{2M} - \frac{t}{M} = -\frac{t}{2M}$. Trong cả hai trường hợp số mũ không vượt quá $-\min(t^2/(4V), t/(2M))$.

Để có cận thứ hai, áp dụng cận thứ nhất cho các biến $a_iX_i$ có $a_i \ne 0$ và cho các biến $-a_iX_i$, có chuẩn không quá $|a_i|K$.
:::

Hai đại lượng trong hàm min bằng nhau tại $t = 2V/M$, tức $2nK$ khi có $n$ số hạng cùng chuẩn $K$. Nếu mỗi số hạng có phương sai cỡ $K^2$ thì hình chuông kéo dài đến khoảng $\sqrt{n}$ độ lệch chuẩn. Nếu biết hàm sinh mômen thì một ước lượng trực tiếp cho các hằng số tốt hơn.

::: example ex:sgv-chi-squared (Phân phối khi bình phương)
Đặt $Y = g_1^2 + \cdots + g_n^2$, với các biến Gauss chuẩn tắc độc lập. Khi đó $Y$ có phân phối khi bình phương với $n$ bậc tự do (@def:cl-chi-squared), kỳ vọng $n$ và phương sai $2n$. Với $0 \le \lambda \le \frac{1}{4}$
$$ \log\mathbb{E}\big[e^{\lambda(g^2 - 1)}\big] = -\lambda - \frac{1}{2}\log(1 - 2\lambda) = \sum_{k \ge 2} \frac{(2\lambda)^k}{2k} \le \frac{1}{4}\sum_{k \ge 2}(2\lambda)^k = \frac{\lambda^2}{1 - 2\lambda} \le 2\lambda^2 . $$
Cận trên này cũng đúng với $-\frac{1}{4} \le \lambda < 0$, vì khi đó chuỗi không vượt quá số hạng đầu $\lambda^2$ của nó. Vậy chứng minh của định lý dùng được với $K_i^2 = 2$ và $M = 4$, và cho
$$ \mathbb{P}(|Y - n| \ge t) \le 2\exp\Big(-\min\Big(\frac{t^2}{8n}, \frac{t}{8}\Big)\Big) . $$ {#eq:sgv-chi-squared}
Nói riêng, $\mathbb{P}(|Y - n| \ge \delta n) \le 2e^{-\delta^2n/8}$ với $0 \le \delta \le 1$.

Với $n = 100$ và $t = 10$, đuôi chính xác $0.232$ gần với đuôi Gauss $0.240$ có phương sai 200. Với $t = 100$, hai số là $1.2 \cdot 10^{-8}$ và $7.7 \cdot 10^{-13}$. @fig:sgv-two-regimes vẽ cả hai chế độ.
:::

::: figure fig:sgv-two-regimes {fig=p8-sgv-two-regimes width=1.0 panels=2}
Hai chế độ. (a) Số mũ $\min(t^2/(4V), t/(2M))$ của bất đẳng thức Bernstein với $V = 1$ và $M = 1$ (nét liền). Nó đi theo parabol cho đến $t = 2V/M = 2$ và sau đó đi theo đường thẳng; các phần nét đứt không được dùng. (b) Đuôi $\mathbb{P}(Y \ge 100 + t)$ của phân phối khi bình phương với 100 bậc tự do (chấm), một đuôi Gauss có cùng phương sai (nét đứt), và cận $\exp(-\min(t^2/800, t/8))$ (nét liền), trên thang lôgarit.
:::

## Các số hạng bị chặn có phương sai nhỏ

Bất đẳng thức Hoeffding cho các biến bị chặn không dùng phương sai, và với một biến cố hiếm, cận này lớn hơn nhiều so với xác suất thật. Định lý thứ hai của Bernstein dùng phương sai ở gần kỳ vọng, và chỉ khi ở xa kỳ vọng mới dùng đến cận của các số hạng.

::: theorem thm:sgv-bernstein-bounded (Bất đẳng thức Bernstein cho các số hạng bị chặn) {lean="none: không có trong Mathlib"}
Cho $X_1, \ldots, X_n$ độc lập, có kỳ vọng 0 và $|X_i| \le M$ hầu chắc chắn, và giả sử $\sigma^2 = \sum_i \mathbb{E}[X_i^2] > 0$. Khi đó với mọi $t \ge 0$
$$ \mathbb{P}\Big(\sum_{i=1}^n X_i \ge t\Big) \le \exp\Big(-\frac{t^2}{2(\sigma^2 + Mt/3)}\Big) . $$ {#eq:sgv-bernstein-bounded}
:::

::: proof
Với $k \ge 2$ ta có $\mathbb{E}[X_i^k] \le M^{k-2}\,\mathbb{E}[X_i^2]$ và $k! \ge 2 \cdot 3^{k-2}$. Chuỗi hội tụ đều, vì $X_i$ bị chặn. Vậy với $0 \le \lambda < 3/M$
$$ \mathbb{E}[e^{\lambda X_i}] = 1 + \sum_{k \ge 2} \frac{\lambda^k\,\mathbb{E}[X_i^k]}{k!} \le 1 + \frac{\lambda^2\,\mathbb{E}[X_i^2]}{2}\sum_{k \ge 2}\Big(\frac{\lambda M}{3}\Big)^{k-2} \le \exp\Big(\frac{\lambda^2\,\mathbb{E}[X_i^2]}{2(1 - \lambda M/3)}\Big) . $$
Đặt $D = \sigma^2 + Mt/3$ và $\lambda = t/D$. Khi đó $\lambda M/3 < 1$ và $1 - \lambda M/3 = \sigma^2/D$. Nhân $n$ cận với nhau và dùng cận Chernoff. Số mũ không vượt quá
$$ \frac{\lambda^2\sigma^2}{2(1 - \lambda M/3)} - \lambda t = \frac{\lambda^2D}{2} - \lambda t = \frac{t^2}{2D} - \frac{t^2}{D} = -\frac{t^2}{2D} . $$
:::

Cận này gần với $e^{-t^2/(2\sigma^2)}$ khi $t$ nhỏ và gần với $e^{-3t/(2M)}$ khi $t$ lớn. Áp dụng định lý cho $-X_i$, ta chặn được đuôi dưới.

::: check chk:sgv-bernstein
1. Đặt $X_i = \xi_i - 1$ với $n$ biến độc lập $\xi_i$ có phân phối mũ với kỳ vọng 1. Với những $t$ nào thì @eq:sgv-bernstein, dùng $\lVert X_i \rVert_{\psi_1} \le 4$, lấy số hạng $t/(2M)$?
2. Xét một tổng của 10000 biến độc lập có kỳ vọng 0, giá trị trong $[-1, 1]$ và phương sai $0.01$ mỗi biến. Hãy so sánh các cận của Hoeffding và của Bernstein khi $t = 50$.
:::
