---
title: "Tính các quy tắc minimax"
source: content/P7-mathematical-statistics/02-decision-theory/09-dcsn-computing.md
source_hash: "8af75163"
translator: agent
reviewed_by: ""
---

Chứng minh của @thm:dcsn-minimax-finite không tìm ra tiên nghiệm bất lợi nhất. Mục này tính tiên nghiệm đó bằng một trò chơi lặp lại.

## Chơi lặp lại

Cho $\Theta = \{\theta_1, \ldots, \theta_k\}$ với $k \ge 2$, cho $\delta_1, \ldots, \delta_J$ là hữu hạn quy tắc, và cho mọi rủi ro $R(\theta_i, \delta_j)$ thuộc $[0, 1]$. Một người chơi giữ một tiên nghiệm và đặt thêm trọng số vào những tham số đã có rủi ro lớn ở các vòng trước, bằng các thừa số mũ [@arorahazankale2012]. Người chơi kia đáp lại mỗi tiên nghiệm bằng một quy tắc tốt nhất.

::: algorithm alg:dcsn-least-favorable (Một tiên nghiệm bất lợi nhất bằng trọng số nhân)
Đầu vào: các rủi ro $R(\theta_i, \delta_j)$, số vòng $N$. Đầu ra: một tiên nghiệm $\bar\pi$, một quy tắc ngẫu nhiên hóa $\bar\delta$, và các cận $V_- \le V_+$.

1. Đặt $\eta = \sqrt{8 \ln k/N}$, và đặt $G_i = 0$ với $i = 1, \ldots, k$.
2. Trong mỗi vòng $t = 1, \ldots, N$, đặt $\pi^{(t)}_i = e^{\eta G_i} / \sum_l e^{\eta G_l}$. Tìm một quy tắc $\delta_{j_t}$ có rủi ro Bayes nhỏ nhất đối với tiên nghiệm $\pi^{(t)}$. Cộng $R(\theta_i, \delta_{j_t})$ vào $G_i$ với mỗi $i$.
3. Đặt $\bar\pi = \frac1N \sum_t \pi^{(t)}$. Cho $\bar\delta$ chọn quy tắc $\delta_j$ với xác suất $\frac1N \, \lvert \{t : j_t = j\} \rvert$.
4. Trả về $V_- = \min_j r(\bar\pi, \delta_j)$ và $V_+ = \max_i R(\theta_i, \bar\delta) = \max_i \frac{G_i}{N}$.
:::

```go file=examples/P7/risk/risk.go region=play
for range rounds {
    p := weights(total, eta)
    j := best(risk, p)
    share[j] += 1 / n
    for i := range p {
        prior[i] += p[i] / n
        total[i] += risk[j][i]
    }
}
```

::: proposition prop:dcsn-play (Khoảng cách sau N vòng) {lean="none: Mathlib có bổ đề Hoeffding, nhưng không có trò chơi lặp lại"}
Gọi $V$ là rủi ro lớn nhất nhỏ nhất của các hỗn hợp ngẫu nhiên hóa của $\delta_1, \ldots, \delta_J$. Các số trong @alg:dcsn-least-favorable thỏa mãn
$$ V_- \le V \le V_+ \le V_- + \sqrt{\frac{\ln k}{2N}} . $$ {#eq:dcsn-gap}
:::

::: proof
Một hỗn hợp có rủi ro lớn nhất không nhỏ hơn rủi ro Bayes của nó đối với $\bar\pi$, và rủi ro Bayes này ít nhất là $V_-$. Quy tắc $\bar\delta$ là một hỗn hợp có rủi ro lớn nhất $V_+$. Điều này chứng minh hai bất đẳng thức đầu.

Gọi $G_i^{(t)}$ là giá trị của $G_i$ sau $t$ vòng, và đặt $W_t = \sum_i e^{\eta G_i^{(t)}}$. Khi đó $W_0 = k$, và $W_t/W_{t - 1} = \sum_i \pi^{(t)}_i e^{\eta R(\theta_i, \delta_{j_t})}$. Đây là trung bình của $e^{\eta Y}$ với một biến $Y$ có giá trị trong $[0, 1]$ và trung bình $\rho_t = r(\pi^{(t)}, \delta_{j_t})$. Theo @lem:lln-hoeffding-lemma cho $Y - \rho_t$, nó không vượt quá $e^{\eta \rho_t + \eta^2/8}$. Nhân qua mọi vòng và dùng $W_N \ge e^{\eta N V_+}$:
$$ \eta N V_+ \le \ln k + \eta \sum_{t = 1}^N \rho_t + \frac{\eta^2 N}{8} . $$
Vì $\delta_{j_t}$ là một quy tắc tốt nhất đối với $\pi^{(t)}$, ta có $\rho_t \le r(\pi^{(t)}, \delta_j)$ với mọi $j$. Lấy trung bình theo $t$, ta được $\frac1N \sum_t \rho_t \le r(\bar\pi, \delta_j)$ với mọi $j$, nên nó không vượt quá $V_-$. Do đó $V_+ \le V_- + \frac{\ln k}{\eta N} + \frac{\eta}{8}$. Với $\eta$ đã chọn, cả hai số hạng là $\sqrt{\ln k/(8N)}$.
:::

Với các đồng xu có xác suất ngửa $\frac12$ và $\frac34$ và $16$ kiểm định không ngẫu nhiên hóa dựa trên ba lần tung, $N = 100{,}000$ vòng cho $V_- = 0.3382$ và $V_+ = 0.3383$. Giá trị chính xác là $\frac{23}{68} = 0.33824$. Tiên nghiệm là $\bar\pi = (0.529, 0.471)$, và các tỉ lệ là $0.431$ với $m = 3$ và $0.569$ với $m = 2$, như trong @ex:dcsn-coin. Cận @eq:dcsn-gap cho khoảng cách là $0.0019$. Để có đáp án chính xác, người ta giải một quy hoạch tuyến tính.

## Một trung bình chuẩn trong một khoảng

Cho $X$ có phân phối $N(\theta, 1)$, trong đó ta biết $\theta$ thuộc $[-m, m]$, và cho tổn thất là sai số bình phương.

Lấy tiên nghiệm có khối lượng $\frac12$ tại $m$ và tại $-m$. Các giá trị hợp lý tỉ lệ với $e^{mx}$ và $e^{-mx}$, nên trung bình hậu nghiệm là $\delta_m(x) = m \tanh(mx)$. Rủi ro của nó như nhau tại hai đầu mút. Nếu rủi ro không lớn hơn ở bên trong khoảng thì $\delta_m$ là minimax theo @thm:dcsn-minimax. Ta tính rủi ro bằng tích phân số.

| $m$ | rủi ro của $\delta_m$ tại $\pm m$ | rủi ro của $\delta_m$ tại $0$ | quy tắc $cX$ tốt nhất | rủi ro lớn nhất của $\delta_m$ |
| --- | --- | --- | --- | --- |
| $0.5$ | $0.1990$ | $0.0434$ | $0.2000$ | tại hai đầu mút |
| $1$ | $0.4496$ | $0.3943$ | $0.5000$ | tại hai đầu mút |
| $1.5$ | $0.4438$ | $1.2165$ | $0.6923$ | tại $0$ |

Quy tắc $cX$ có rủi ro $c^2 + (1 - c)^2 \theta^2$. Giá trị lớn nhất của nó trên $[-m, m]$ nhỏ nhất khi $c = \frac{m^2}{1 + m^2}$, và khi đó nó là $\frac{m^2}{1 + m^2}$, cột thứ tư. George Casella và William Strawderman chứng minh rằng $\delta_m$ là minimax với $m \le m_0$, trong đó $m_0 \approx 1.0567$ [@casellastrawderman1981]. Với $m = 1.5$, rủi ro tại $0$ lớn hơn cả rủi ro của chính $X$ (@fig:dcsn-bounded-mean). Trong @exr:dcsn-three-points, một tiên nghiệm có thêm điểm thứ ba tại $0$ cho một giá trị minimax gần $0.556$.

::: figure fig:dcsn-bounded-mean {fig=p7-dcsn-bounded-mean width=1.0 panels=2}
(a) Các quy tắc $m \tanh(mx)$ với $m = 0.5$, $1$ và $1.5$. Đường nét chấm là quy tắc $x$. (b) Rủi ro của chúng với $\lvert \theta \rvert \le m$. Với $m = 0.5$ và $m = 1$, rủi ro lớn nhất tại hai đầu mút của khoảng (các điểm). Với $m = 1.5$, nó lớn nhất tại $0$.
:::

::: check chk:dcsn-computing
1. Theo @eq:dcsn-gap cần bao nhiêu vòng nếu $k = 2$ và khoảng cách phải không quá $0.001$?
2. Các rủi ro của một bài toán thuộc $[0, 5]$. Ta dùng @alg:dcsn-least-favorable như thế nào, và cận cho khoảng cách là gì?
3. Chứng minh rằng $\lvert \delta_m(x) \rvert < m$, và $\delta_m(x)/x \to m^2$ khi $x \to 0$. So sánh điều này với quy tắc $cX$ tốt nhất với $m$ nhỏ.
:::
