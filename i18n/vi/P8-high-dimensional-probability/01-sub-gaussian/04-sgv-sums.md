---
title: "Các tổng"
source: content/P8-high-dimensional-probability/01-sub-gaussian/04-sgv-sums.md
source_hash: "67172168"
translator: agent
reviewed_by: ""
---

Nếu cộng $n$ biến bằng nhau có chuẩn 1 thì tổng có chuẩn $n$. Các biến độc lập có kỳ vọng 0 thì bù trừ lẫn nhau, và chuẩn của tổng của chúng chỉ có cỡ $\sqrt{n}$.

## Chuẩn của một tổng

::: proposition prop:sgv-sum (Tổng độc lập) {lean="none: Mathlib không có chuẩn Orlicz"}
Cho $X_1, \ldots, X_n$ là các biến dưới Gauss độc lập có kỳ vọng 0. Khi đó
$$ \Big\lVert \sum_{i=1}^n X_i \Big\rVert_{\psi_2}^2 \le \frac{16}{3} \sum_{i=1}^n \lVert X_i \rVert_{\psi_2}^2 . $$
:::

::: proof
Đặt $K_i = \lVert X_i \rVert_{\psi_2}$, $V = \sum_i K_i^2$ và $S = \sum_i X_i$. Ta có thể bỏ qua các biến có $K_i = 0$. Hàm sinh mômen của $S$ là tích của $n$ hàm $\mathbb{E}[e^{\lambda X_i}]$ (@thm:mgf-sum-independent). Theo @thm:sgv-equivalence, (3) kéo theo (4), nên
$$ \mathbb{E}[e^{\lambda S}] = \prod_{i=1}^n \mathbb{E}[e^{\lambda X_i}] \le \prod_{i=1}^n e^{K_i^2\lambda^2} = e^{V\lambda^2} \qquad \text{với mọi } \lambda \in \mathbb{R} . $$ {#eq:sgv-sum-mgf}
Đây là phát biểu (4) cho $S$ với hằng số $\sqrt{V}$. Cũng theo định lý đó, (3) đúng cho $S$ với $\frac{4}{\sqrt{3}}\sqrt{V}$.
:::

Vậy bình phương của các chuẩn cộng với nhau, như các phương sai. Nhân tử $\frac{16}{3}$ chỉ xuất hiện một lần, chứ không xuất hiện lại với mỗi số hạng mới.

## Đuôi của một tổng

::: theorem thm:sgv-hoeffding (Bất đẳng thức Hoeffding cho tổng dưới Gauss)
Cho $X_1, \ldots, X_n$ độc lập, có kỳ vọng 0 và $\lVert X_i \rVert_{\psi_2} \le K_i$, trong đó $\sum_i K_i^2 > 0$. Khi đó với mọi $t \ge 0$
$$ \mathbb{P}\Big(\sum_{i=1}^n X_i \ge t\Big) \le \exp\Big(-\frac{t^2}{4\sum_i K_i^2}\Big) , \qquad \mathbb{P}\Big(\Big|\sum_{i=1}^n X_i\Big| \ge t\Big) \le 2\exp\Big(-\frac{t^2}{4\sum_i K_i^2}\Big) . $$
Nếu mọi $K_i \le K$ thì với mọi vectơ $a \in \mathbb{R}^n$ có $a \ne 0$
$$ \mathbb{P}\Big(\Big|\sum_{i=1}^n a_iX_i\Big| \ge t\Big) \le 2\exp\Big(-\frac{t^2}{4K^2|a|^2}\Big) . $$ {#eq:sgv-hoeffding-weights}
:::

::: proof
Đặt $V = \sum_i K_i^2$. Theo cận Chernoff và @eq:sgv-sum-mgf, $\mathbb{P}(S \ge t) \le e^{V\lambda^2 - \lambda t}$ với mọi $\lambda \ge 0$. Số mũ nhỏ nhất tại $\lambda = t/(2V)$, ở đó nó bằng $-t^2/(4V)$. Các biến $-X_i$ thỏa mãn cùng các giả thiết, và hai đuôi cộng lại cho cận thứ hai. Với cận thứ ba, $a_iX_i$ có kỳ vọng 0 và chuẩn không quá $|a_i|K$, và $\sum_i a_i^2K^2 = K^2|a|^2$.
:::

Hằng số này tốt đến đâu? Với các đồng xu trong @sec:sgv-opening, $2H - 1000$ là một tổng của 1000 dấu ngẫu nhiên với $K^2 = 1/\log 2$. Cận cho $\mathbb{P}(2H - 1000 \ge 200)$ là $e^{-10\log 2} = 2^{-10} \approx 9.8 \cdot 10^{-4}$. Số mũ này nhỏ hơn số mũ 20 của P1 tới $\frac{2}{\log 2} \approx 2.9$ lần.

Với một dấu ngẫu nhiên, $\mathbb{E}[e^{\lambda\varepsilon_1}] = \cosh\lambda \le e^{\lambda^2/2}$, vì $(2k)! \ge 2^k\,k!$ trong chuỗi mũ. Vậy (4) đúng với $K^2 = \frac{1}{2}$, và chứng minh trên cho ta số mũ tốt nhất:
$$ \mathbb{P}\Big(\Big|\sum_i a_i\varepsilon_i\Big| \ge t\Big) \le 2e^{-t^2/(2|a|^2)} , \qquad \Big\lVert \sum_i a_i\varepsilon_i \Big\rVert_{\psi_2} \le \sqrt{\tfrac{8}{3}}\,|a| . $$ {#eq:sgv-signs}
Ở đây không thể thay $\sqrt{8/3}$ bằng một số nhỏ hơn. Với $a = (1, \ldots, 1)/\sqrt{n}$, các tổng hội tụ theo phân phối đến một biến Gauss chuẩn tắc $g$. Gọi $s$ là một cận trên chung cho chuẩn của các tổng này. Với mỗi $m$, hàm $x \mapsto \min(e^{x^2/s^2}, m)$ bị chặn và liên tục, và kỳ vọng của hàm đó không vượt quá 2 với mỗi tổng, nên cũng không vượt quá 2 với $g$. Cho $m \to \infty$. Khi đó $\mathbb{E}\exp(g^2/s^2) \le 2$, nên $s \ge \sqrt{8/3}$.

## Các mômen của một tổng

Với một biến Gauss có kỳ vọng 0, mọi chuẩn $\lVert \cdot \rVert_{L^p}$ so sánh được với nhau. Điều này cũng đúng với các tổng $\sum_i a_iX_i$ của những biến độc lập có kỳ vọng 0, phương sai 1 và chuẩn dưới Gauss không quá $K$, đều theo số các số hạng và theo các hệ số.

::: theorem thm:sgv-khinchin (Bất đẳng thức Khinchin cho tổng dưới Gauss) {lean="none: không có trong Mathlib"}
Cho $X_1, \ldots, X_n$ độc lập với $\mathbb{E}[X_i] = 0$, $\mathbb{E}[X_i^2] = 1$ và $\lVert X_i \rVert_{\psi_2} \le K$. Cho $a \in \mathbb{R}^n$ và đặt $S = \sum_i a_iX_i$. Khi đó
$$ |a| \le \lVert S \rVert_{L^p} \le 2K\sqrt{p}\,|a| \quad (p \ge 2) , \qquad (4K)^{2 - 4/p}\,|a| \le \lVert S \rVert_{L^p} \le |a| \quad (0 < p < 2) . $$
:::

Ta gọi kết quả này là **bất đẳng thức Khinchin cho tổng dưới Gauss**. Với $p \ge 2$, ta có ngay cận dưới, còn cận trên đến từ đuôi trong @thm:sgv-hoeffding. Với $p < 2$, ta có ngay cận trên. Để có cận dưới, ta cần loại trừ khả năng $S$ gần 0 trong phần lớn các trường hợp. Lý do là mômen cấp bốn của $S$ không lớn hơn nhiều so với bình phương của mômen cấp hai.

::: proof
Vì các $X_i$ độc lập, có kỳ vọng 0 và phương sai 1, ta có $\mathbb{E}[S^2] = \sum_i a_i^2 = |a|^2$. Theo bất đẳng thức Jensen, chuẩn $\lVert S \rVert_{L^p}$ tăng theo $p$. Điều này cho cận dưới khi $p \ge 2$ và cận trên khi $p < 2$.

Xét $p \ge 2$ và $a \ne 0$. Theo @eq:sgv-hoeffding-weights, phát biểu (1) của @thm:sgv-equivalence đúng cho $S$ với hằng số $2K|a|$. Khi $p \ge 2$, bước từ (1) đến (2) có hằng số 1. Vậy $\lVert S \rVert_{L^p} \le 2K\sqrt{p}\,|a|$.

Xét $0 < p < 2$ và $a \ne 0$. Chọn $\theta \in (0, 1)$ sao cho $\frac{1}{2} = \frac{\theta}{p} + \frac{1 - \theta}{4}$, tức là $\theta = \frac{p}{4 - p}$. Áp dụng bất đẳng thức Hölder (@thm:lsp-holder) cho $S^2 = |S|^{2\theta}\,|S|^{2(1 - \theta)}$ với các số mũ $\frac{p}{2\theta}$ và $\frac{4}{2(1 - \theta)}$, có tổng các nghịch đảo bằng 1, ta được
$$ |a| = \lVert S \rVert_{L^2} \le \lVert S \rVert_{L^p}^\theta\,\lVert S \rVert_{L^4}^{1 - \theta} \le \lVert S \rVert_{L^p}^\theta\,(4K|a|)^{1 - \theta} . $$
Trong bước cuối ta đã dùng phần đầu với $p = 4$. Từ đó rút ra $\lVert S \rVert_{L^p}$. Vì $\frac{1 - \theta}{\theta} = \frac{4}{p} - 2$, ta được $\lVert S \rVert_{L^p} \ge (4K)^{-(4/p - 2)}\,|a|$.
:::

Hằng số trong cận dưới phụ thuộc vào $K$ và $p$, nhưng không phụ thuộc vào $n$ hay $a$. Không thể tránh sự phụ thuộc vào $K$ (@exr:sgv-khinchin-l1). Với các dấu ngẫu nhiên và $p = 1$, hằng số tốt nhất là $1/\sqrt{2}$, và @exr:sgv-best-constant chứng minh điều đó.

@fig:sgv-sums cho thấy sự tăng của các mômen. Với nhiều dấu, chuẩn $L^p$ đi theo chuẩn của một biến Gauss, vốn gần với $\sqrt{p/e}$.

::: figure fig:sgv-sums {fig=p8-sgv-sums width=0.8}
Chuẩn $\lVert S_n \rVert_{L^p}/\sqrt{n}$ của một tổng $S_n$ gồm $n$ dấu ngẫu nhiên theo $\sqrt{p}$, với $n = 10$ (các chấm phía dưới) và $n = 100$ (các chấm phía trên). Đường cong nét liền là $\lVert g \rVert_{L^p}$ với $g$ là một biến Gauss chuẩn tắc. Đường nét đứt là $\sqrt{p}$, tức cỡ trong định lý.
:::

::: check chk:sgv-sums
1. Cho $g_1, \ldots, g_n$ là các biến Gauss chuẩn tắc độc lập. Hãy so sánh $\lVert \sum_i g_i \rVert_{\psi_2}$ với cận của @prop:sgv-sum. Cận này lớn hơn chuẩn đó bao nhiêu lần?
2. Hãy nêu ví dụ hai biến phụ thuộc nhau, có kỳ vọng 0, sao cho bất đẳng thức sai khi thay $\frac{16}{3}$ bằng 1.
:::
