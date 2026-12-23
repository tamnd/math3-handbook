---
title: "Các biến cố hiếm"
source: content/P8-high-dimensional-probability/01-sub-gaussian/07-sgv-bennett.md
source_hash: "045859a1"
translator: agent
reviewed_by: ""
---

Tổng của nhiều biến chỉ thị độc lập, ứng với những biến cố hiếm, gần như có phân phối Poisson. Đuôi trên của nó giảm như $k^{-k}$, nhưng bất đẳng thức Bernstein chỉ cho $e^{-3t/(2M)}$ khi $t$ lớn. Một ước lượng chính xác hơn của cùng hàm sinh mômen đó cho đúng đuôi này.

## Bất đẳng thức Bennett

Hàm của mục này là
$$ h(u) = (1 + u)\log(1 + u) - u , \qquad u \ge 0 . $$ {#eq:sgv-h}
Hàm này có $h(0) = h'(0) = 0$ và $h''(u) = \frac{1}{1 + u}$. Vậy $h(u) \approx \frac{u^2}{2}$ khi $u$ nhỏ, và $h$ tăng như $u\log u$.

::: theorem thm:sgv-bennett (Bất đẳng thức Bennett)
Cho $X_1, \ldots, X_n$ độc lập, có kỳ vọng 0 và $X_i \le M$ hầu chắc chắn với một $M > 0$ nào đó. Giả sử $\sigma^2 = \sum_i \mathbb{E}[X_i^2]$ hữu hạn và dương. Khi đó với mọi $t \ge 0$
$$ \mathbb{P}\Big(\sum_{i=1}^n X_i \ge t\Big) \le \exp\Big(-\frac{\sigma^2}{M^2}\,h\Big(\frac{Mt}{\sigma^2}\Big)\Big) . $$ {#eq:sgv-bennett}
:::

Đây là **bất đẳng thức Bennett**. Bất đẳng thức này chỉ cần một cận từ phía trên. Chứng minh so sánh $e^x$ với một parabol tiếp xúc với nó tại 0.

::: proof
Hàm $\varphi(x) = (e^x - 1 - x)/x^2$, với $\varphi(0) = \frac{1}{2}$, tăng trên $\mathbb{R}$. Thật vậy, công thức Taylor cho $\varphi(x) = \int_0^1 (1 - s)e^{sx}\,ds$, và hàm dưới dấu tích phân tăng theo $x$. Vậy với $\lambda \ge 0$ ta có $\varphi(\lambda X_i) \le \varphi(\lambda M)$, và
$$ e^{\lambda X_i} = 1 + \lambda X_i + \lambda^2X_i^2\,\varphi(\lambda X_i) \le 1 + \lambda X_i + X_i^2\,\frac{e^{\lambda M} - 1 - \lambda M}{M^2} . $$
Lấy kỳ vọng và dùng $1 + x \le e^x$. Tích theo $i$ cho
$$ \mathbb{E}\Big[e^{\lambda\sum_i X_i}\Big] \le \exp\Big(\frac{\sigma^2}{M^2}\big(e^{\lambda M} - 1 - \lambda M\big)\Big) . $$ {#eq:sgv-bennett-mgf}
Đặt $u = Mt/\sigma^2$. Theo cận Chernoff, xác suất không vượt quá $\exp\big(\frac{\sigma^2}{M^2}(e^{\lambda M} - 1 - \lambda M - \lambda Mu)\big)$. Giá trị nhỏ nhất đạt được tại $\lambda M = \log(1 + u)$. Ở đó biểu thức trong ngoặc là $u - (1 + u)\log(1 + u) = -h(u)$.
:::

Bất đẳng thức Bennett chứa @thm:sgv-bernstein-bounded, vì
$$ h(u) \ge \frac{u^2}{2(1 + u/3)} \qquad (u \ge 0) . $$ {#eq:sgv-h-lower}
Để thấy điều này, đặt $f(u) = (6 + 2u)h(u) - 3u^2$. Khi đó $f(0) = f'(0) = 0$, và $f''(u) = 4\log(1 + u) - \frac{4u}{1 + u} \ge 0$, nên $f \ge 0$.

## Phân phối Poisson

Một biến Poisson đã quy tâm không bị chặn, nên không áp dụng được định lý cho nó. Nhưng công thức @eq:sgv-bennett-mgf đúng cho biến đó với $\sigma^2 = \mu$ và $M = 1$, và đúng với dấu bằng. Vậy phân phối Poisson là trường hợp để thử cận này.

::: proposition prop:sgv-poisson (Đuôi của phân phối Poisson) {lean="none: không có trong Mathlib"}
Cho $X$ có phân phối Poisson với kỳ vọng $\mu > 0$, và cho $k \ge \mu$ là một số nguyên với $k \ge 1$. Khi đó
$$ \frac{1}{e\sqrt{k}}\exp\Big(-\mu\,h\Big(\frac{k}{\mu} - 1\Big)\Big) \le \mathbb{P}(X \ge k) \le \exp\Big(-\mu\,h\Big(\frac{k}{\mu} - 1\Big)\Big) . $$
:::

::: proof
Hàm sinh mômen là $\mathbb{E}[e^{\lambda(X - \mu)}] = \exp(\mu(e^\lambda - 1 - \lambda))$. Đây là vế phải của @eq:sgv-bennett-mgf với $\sigma^2 = \mu$ và $M = 1$, nên phần cuối của chứng minh trước cho cận trên với $u = \frac{k - \mu}{\mu}$. Để có cận dưới, một số hạng là đủ. Theo @thm:stirling, tỉ số $k!/(\sqrt{2\pi k}\,(k/e)^k)$ giảm theo $k$. Vậy tỉ số này không vượt quá giá trị $e/\sqrt{2\pi}$ của nó tại $k = 1$, và $k! \le e\sqrt{k}\,(k/e)^k$. Do đó
$$ \mathbb{P}(X = k) = \frac{e^{-\mu}\mu^k}{k!} \ge \frac{1}{e\sqrt{k}}\exp\Big(k - \mu - k\log\frac{k}{\mu}\Big) = \frac{1}{e\sqrt{k}}\exp\Big(-\mu\,h\Big(\frac{k}{\mu} - 1\Big)\Big) . $$
:::

::: example ex:sgv-poisson (Gấp rưỡi)
Một máy chủ nhận trung bình 100 yêu cầu trong một giây, theo phân phối Poisson. Xác suất để có ít nhất 150 yêu cầu là bao nhiêu? Bennett cho $e^{-100h(1/2)} = 2.0 \cdot 10^{-5}$. Cận Bernstein với $\sigma^2 = 100$ và $M = 1$ cho $e^{-2500/(2 \cdot 116.7)} = 2.2 \cdot 10^{-5}$. Xác suất chính xác là $1.9 \cdot 10^{-6}$. Đuôi Gauss có cùng phương sai, bằng $2.9 \cdot 10^{-7}$, thì quá nhỏ.

Hai cận này chỉ khác nhau ít, vì $u = \frac{1}{2}$ nhỏ. Với kỳ vọng 1 và ngưỡng 10 ta có $u = 9$. Bennett cho $8.1 \cdot 10^{-7}$, Bernstein cho $4.0 \cdot 10^{-5}$, và giá trị chính xác là $1.1 \cdot 10^{-7}$. @fig:sgv-bennett vẽ cả hai trường hợp.
:::

::: figure fig:sgv-bennett {fig=p8-sgv-bennett width=1.0 panels=2}
Đuôi $\mathbb{P}(X \ge k)$ của một biến Poisson (các chấm), cận Bennett (nét liền) và cận Bernstein (nét đứt) trên thang lôgarit. (a) Kỳ vọng 100 và $k$ đến 200, cùng một đuôi Gauss có cùng phương sai (đường chấm chấm). (b) Kỳ vọng 1 và $k$ đến 16.
:::

## Bậc của các đỉnh trong một đồ thị ngẫu nhiên

Nối mỗi cặp trong $n$ đỉnh với xác suất $p$, một cách độc lập, trong đó $0 < p < 1$. Ta viết $G(n, p)$ cho đồ thị ngẫu nhiên này. Bậc $D_i$ là số cạnh tại đỉnh $i$, một biến nhị thức với $n - 1$ phép thử và kỳ vọng $d = (n - 1)p$. Có phải mọi đỉnh đều có bậc gần như nhau không?

::: proposition prop:sgv-degrees (Đồ thị dày và đồ thị thưa) {lean="none: không có trong Mathlib"}
1. Với $0 < \delta \le 1$ ta có $\mathbb{P}(\max_{i \le n}|D_i - d| \ge \delta d) \le 2n\,e^{-\delta^2d/3}$. Vậy nếu $d \ge 6\delta^{-2}\log n$ thì với xác suất ít nhất là $1 - \frac{2}{n}$, mọi bậc nằm giữa $(1 - \delta)d$ và $(1 + \delta)d$.
2. Cho $\mu > 0$ cố định và $p = \mu/(n - 1)$, để $d = \mu$. Với mỗi số nguyên $k \ge 0$ cố định, xác suất để có ít nhất một đỉnh bậc $k$ tiến tới 1 khi $n \to \infty$.
:::

::: proof
1. Biến $D_i - d$ là một tổng của $n - 1$ biến độc lập có kỳ vọng 0 và giá trị trong $[-1, 1]$, với tổng phương sai $d(1 - p) \le d$. Theo @thm:sgv-bernstein-bounded với $t = \delta d$ và $M = 1$, mỗi đuôi trong hai đuôi của nó không vượt quá
$$ \exp\Big(-\frac{\delta^2d^2}{2(d + \delta d/3)}\Big) \le \exp\Big(-\frac{3\delta^2d}{8}\Big) \le \exp\Big(-\frac{\delta^2d}{3}\Big) . $$
Cận hợp theo $n$ đỉnh và hai đuôi cho khẳng định cần chứng minh. Nếu $d \ge 6\delta^{-2}\log n$ thì cận này không vượt quá $2n \cdot n^{-2}$.

2. @exr:sgv-sparse-degrees chứng minh điều này bằng bất đẳng thức Chebyshev cho số các đỉnh bậc $k$.
:::

Khi $d$ là hằng số và $n$ lớn, có những đỉnh cô lập, và có những đỉnh có bậc lớn hơn mười lần bậc trung bình. Với $n = 1000$ và $d = 5$, kỳ vọng của số đỉnh cô lập là $1000\,(1 - p)^{999} = 6.65$, và kỳ vọng của số đỉnh có bậc ít nhất là 13 bằng $1.96$. @fig:sgv-degrees so sánh hai đồ thị có 1000 đỉnh.

::: figure fig:sgv-degrees {fig=p8-sgv-degrees width=1.0 panels=2}
Bậc của các đỉnh trong hai đồ thị ngẫu nhiên có 1000 đỉnh, chia cho kỳ vọng $d$. Mỗi chấm là một đỉnh, và đường nét đứt ở mức 1. (a) $p = \frac{1}{2}$, nên $d = 499.5$: mọi bậc cách kỳ vọng không quá 15 phần trăm. (b) $d = 5$: các bậc chạy từ 0 đến hơn hai lần kỳ vọng.
:::

::: check chk:sgv-bennett
1. Một trang sách có trung bình một lỗi in, theo phân phối Poisson. Hãy chặn xác suất có ít nhất 5 lỗi in bằng @prop:sgv-poisson. Giá trị chính xác là $3.7 \cdot 10^{-3}$.
2. Trong một đồ thị có $n = 10^6$ đỉnh, theo mệnh đề, $d$ phải lớn bao nhiêu để mọi bậc cách $d$ không quá 10 phần trăm với xác suất ít nhất là $1 - 2 \cdot 10^{-6}$?
:::
