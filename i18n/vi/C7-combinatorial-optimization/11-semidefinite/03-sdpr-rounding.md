---
title: "Một mặt phẳng ngẫu nhiên"
source: content/C7-combinatorial-optimization/11-semidefinite/03-sdpr-rounding.md
source_hash: "c6859e6c"
translator: agent
reviewed_by: ""
---

Hai vectơ đơn vị trong mặt phẳng có góc 60 độ. Ta vẽ một đường thẳng qua tâm theo một hướng ngẫu nhiên. Khi nào nó tách hai đầu mũi tên? Đúng khi nó đi qua góc giữa chúng. Nếu ta quay đường thẳng 180 độ, điều này xảy ra với 60 độ trong số đó, nên xác suất là $\frac{60}{180} = \frac13$.

Trong nhiều chiều hơn, một mặt phẳng qua tâm đóng vai trò của đường thẳng, đó là tập $\{ z : g \cdot z = 0 \}$ với một vectơ $g \neq 0$. Nó được gọi là một siêu phẳng. Chọn $g$ ngẫu nhiên, và cho $i$ dấu của $g \cdot v_i$, trong đó 0 được tính là dấu cộng. Cách làm này được gọi là **phép làm tròn bằng siêu phẳng ngẫu nhiên**. Ta cần các vectơ $g$ không ưu tiên hướng nào.

## Một vectơ không ưu tiên hướng nào

Điền vào $g = (g_1, \dots, g_r)$ các số độc lập có phân phối chuẩn tắc. Với hai số trong đó, mật độ đồng thời là
$$ \frac{1}{\sqrt{2\pi}} e^{-a^2/2} \cdot \frac{1}{\sqrt{2\pi}} e^{-b^2/2} = \frac{1}{2\pi} e^{-(a^2 + b^2)/2} . $$ {#eq:sdpr-density}
Nó chỉ phụ thuộc khoảng cách đến gốc tọa độ. Vậy một phép quay của mặt phẳng không làm thay đổi nó. Các số có phân phối đều trên $[-1, 1]$ thì sẽ ưu tiên các góc của một hình vuông. @fig:sdpr-plane cho thấy hai vectơ và một mặt phẳng ngẫu nhiên giữa chúng.

::: figure fig:sdpr-plane {fig=c7-sdpr-plane width=0.9}
(a) Một mặt phẳng ngẫu nhiên và vectơ pháp tuyến $g$ của nó tách $u$ khỏi $v$. (b) Hình nhìn trong mặt phẳng của $u$ và $v$. Hình chiếu của $g$ có một hướng $\varphi$ phân phối đều trên đường tròn. Nếu hướng này ở trong một trong hai cung đậm có độ dài $\theta$, thì $g \cdot u$ và $g \cdot v$ khác dấu.
:::

::: lemma lem:sdpr-angle (Góc quyết định) {lean="none: Mathlib có InnerProductGeometry.angle, nhưng không có phát biểu nào về các dấu của một vectơ ngẫu nhiên chuẩn"}
Cho $u, v \in \mathbb{R}^r$ là các vectơ đơn vị có góc $\theta \in [0, \pi]$, tức là $\cos \theta = u \cdot v$. Cho các tọa độ của $g \in \mathbb{R}^r$ là các số độc lập có phân phối chuẩn tắc. Khi đó $g \cdot u$ và $g \cdot v$ khác 0 với xác suất 1, và chúng khác dấu với xác suất $\frac{\theta}{\pi}$.
:::

::: proof
*Quay.* Ta quay không gian cho đến khi $u$ và $v$ ở một vị trí đơn giản. Một phép quay trong mặt phẳng của hai tọa độ $i, j$ thay $(g_i, g_j)$ bằng một cặp có cùng mật độ đồng thời @eq:sdpr-density, theo @thm:jd-change-of-variables. Vậy cặp mới lại gồm hai số độc lập có phân phối chuẩn tắc (@thm:independence-product-density). Nó chỉ được tính từ $g_i$ và $g_j$, nên nó độc lập với các tọa độ khác. Nếu ta quay $g$, $u$ và $v$ cùng nhau, thì các tích trong $g \cdot u$ và $g \cdot v$ giữ nguyên.

Giả sử $r \ge 2$. Một phép quay có thể đưa một cặp $(a, b)$ thành $(\sqrt{a^2 + b^2}, 0)$. Vậy các phép quay của các tọa độ $1, k$ với $k = 2, \dots, r$ làm cho $u = (1, 0, \dots, 0)$. Sau đó các phép quay của các tọa độ $2, k$ với $k = 3, \dots, r$ không làm $u$ di chuyển, và chúng làm cho $v = (\cos\theta, \pm\sin\theta, 0, \dots, 0)$. Nếu dấu là dấu trừ, hãy thay $g_2$ bằng $-g_2$ và thay tọa độ thứ hai của $v$ bằng số đối của nó. Việc này không làm thay đổi tích trong nào, và $-g_2$ cũng có phân phối chuẩn tắc.

*Hai chiều.* Bây giờ $g \cdot u = g_1$ và $g \cdot v = g_1 \cos\theta + g_2 \sin\theta$. Trong tọa độ cực, $(g_1, g_2) = R \, (\cos\varphi, \sin\varphi)$ với $R > 0$, và góc $\varphi$ phân phối đều trên $(0, 2\pi)$ (@ex:jd-polar-normal). Do đó $g \cdot u = R \cos \varphi$ và $g \cdot v = R \cos(\varphi - \theta)$. Mỗi số trong hai số này chỉ bằng 0 tại hai góc $\varphi$, và các góc đó có xác suất 0. Số thứ nhất dương trên nửa đường tròn quanh hướng 0, số thứ hai dương trên nửa đường tròn quanh hướng $\theta$. Hai nửa đường tròn khác nhau ở hai cung có độ dài $\theta$, xem @fig:sdpr-plane. Vậy các dấu khác nhau với xác suất $\frac{2\theta}{2\pi} = \frac\theta\pi$. Điều này cũng đúng với $\theta = 0$ và với $\theta = \pi$. Nếu $r = 1$, thì $u$ và $v$ là $1$ hoặc $-1$. Hai dấu luôn bằng nhau với $\theta = 0$ và luôn khác nhau với $\theta = \pi$, trừ khi $g = 0$.
:::

## Thuật toán

::: algorithm alg:sdpr-goemans-williamson (Goemans và Williamson)
**Đầu vào.** Một đồ thị có các trọng số $w \ge 0$.

**Đầu ra.** Một lát cắt $\delta(U)$.

1. Giải bài toán quy hoạch @eq:sdpr-cut-program. Lấy một nghiệm $v_1, \dots, v_n \in \mathbb{R}^r$.
2. Chọn $g \in \mathbb{R}^r$ có các tọa độ độc lập với phân phối chuẩn tắc.
3. Trả về $\delta(U)$ với $U = \{ i : g \cdot v_i \ge 0 \}$.
:::

Chương trình thực hiện các bước 2 và 3 nhiều lần và giữ lát cắt tốt nhất. Hàm `Side` tính $U$.

```go file=examples/C7/maxcut/rounding.go region=random-plane
for range planes {
    g := RandomVector(len(v[0]), rng)
    side := Side(v, g)
    cuts = append(cuts, Cut(edges, side))
    if best == nil || Cut(edges, side) > Cut(edges, best) {
        best = side
    }
}
```

Bây giờ với mỗi cạnh ta có hai con số. Bài toán quy hoạch gán giá trị $\frac12 (1 - \cos\theta)$ cho một cạnh có góc $\theta$, và mặt phẳng ngẫu nhiên tách cạnh này với xác suất $\frac\theta\pi$. Ta có thể mất bao nhiêu trên một cạnh? Thương xấu nhất có một tên riêng:
$$ \alpha_{\mathrm{GW}} = \min_{0 < \theta \le \pi} \frac{\theta / \pi}{(1 - \cos\theta)/2} > 0.87856 . $$ {#eq:sdpr-alpha}
Giá trị nhỏ nhất tồn tại, vì thương này liên tục và tiến đến vô cực khi $\theta \to 0$. @prop:sdpr-constant tính nó.

::: theorem thm:sdpr-goemans-williamson (Goemans và Williamson) {lean="none: Mathlib không có thuật toán xấp xỉ; các phần là @lem:sdpr-angle và @prop:sdpr-constant"}
Cho $w \ge 0$ là các trọng số trên các cạnh của một đồ thị, và cho $v_1, \dots, v_n$ là các vectơ đơn vị có giá trị $Z = \sum_{ij} w_{ij} \frac12 (1 - v_i \cdot v_j)$ trong @eq:sdpr-cut-program. Khi đó phép làm tròn bằng siêu phẳng ngẫu nhiên cho một lát cắt có trọng số kỳ vọng
$$ \mathbb{E}[w(\delta(U))] = \sum_{ij} w_{ij} \frac{\theta_{ij}}{\pi} \ge \alpha_{\mathrm{GW}} \, Z , \qquad \theta_{ij} = \arccos(v_i \cdot v_j) . $$
Với một nghiệm tối ưu của bài toán quy hoạch, trọng số này ít nhất là $\alpha_{\mathrm{GW}} \operatorname{sdp}(G, w) \ge \alpha_{\mathrm{GW}} \operatorname{opt}$.
:::

::: proof
Trọng số của lát cắt là tổng của $w_{ij}$ trên các cạnh bị tách. Theo @lem:sdpr-angle, cạnh $ij$ bị tách với xác suất $\frac{\theta_{ij}}{\pi}$. Giá trị kỳ vọng của một tổng là tổng các giá trị kỳ vọng (@thm:linearity-expectation), và điều này cho đẳng thức. Các biến cố của những cạnh khác nhau không cần độc lập.

Theo @eq:sdpr-alpha, $\frac{\theta}{\pi} \ge \alpha_{\mathrm{GW}} \frac{1 - \cos\theta}{2}$ với $0 < \theta \le \pi$. Với $\theta = 0$, cả hai vế bằng 0. Nhân với $w_{ij} \ge 0$ rồi lấy tổng trên mọi cạnh. Câu cuối suy ra từ $\operatorname{opt} \le \operatorname{sdp}(G, w)$.
:::

Định lý so sánh lát cắt với giá trị của bài toán quy hoạch, không chỉ với giá trị tối ưu. Vậy cận này cũng tốt: từ $\operatorname{opt} \ge \mathbb{E}[w(\delta(U))]$ ta được
$$ \alpha_{\mathrm{GW}} \operatorname{sdp}(G, w) \le \operatorname{opt} \le \operatorname{sdp}(G, w) . $$ {#eq:sdpr-sandwich}

::: example ex:sdpr-pentagon (Chu trình có năm đỉnh)
Lấy các vectơ của @fig:sdpr-opening. Cả năm góc đều là $\frac{4\pi}{5}$. Lát cắt kỳ vọng là $5 \cdot \frac45 = 4$, và giá trị của bài toán quy hoạch là $5 \cdot \frac12 (1 - \cos \frac{4\pi}{5}) = 4.5225\ldots$ Thương là $0.88445\ldots$, cao hơn $\alpha_{\mathrm{GW}}$ một chút.
:::

::: pitfall pit:sdpr-negative (Trọng số âm)
Chứng minh nhân một bất đẳng thức với $w_{ij}$, nên nó cần $w_{ij} \ge 0$. Lấy một tam giác với $w_{12} = 1$ và $w_{13} = w_{23} = -1$. Nếu 1 và 2 bị tách, thì 3 bị tách khỏi một trong hai đỉnh đó, và lát cắt có trọng số 0. Mọi lát cắt khác có trọng số nhiều nhất là 0. Bây giờ cho $v_3$ là một vectơ đơn vị trong mặt phẳng, và quay nó 60 độ sang trái và sang phải để được $v_1$ và $v_2$. Giá trị là $\frac34 - \frac14 - \frac14 = \frac14$. Vậy $\operatorname{opt} = 0$ và $\operatorname{sdp}(G, w) \ge \frac14$, nên không thể thay $\alpha_{\mathrm{GW}}$ bằng một hằng số dương nào.
:::

## Một lần chạy và nhiều lần chạy

Định lý nói về một giá trị trung bình. Một lần chạy riêng lẻ bảo đảm điều gì? Gọi $W = \sum_{ij} w_{ij}$ là tổng trọng số, với $W > 0$, và gọi $m$ là trọng số kỳ vọng của lát cắt. Ta có $\operatorname{opt} \ge \frac12 W$ theo @eq:sdpr-coin, nên $m \ge \frac12 \alpha_{\mathrm{GW}} W > 0.43 \, W$. Trọng số còn thiếu $W - w(\delta(U))$ ít nhất là 0. Theo bất đẳng thức Markov (@thm:markov-inequality), với $0 < \varepsilon \le 1$, xác suất để một lần chạy cho kết quả dưới $(1 - \varepsilon) m$ nhiều nhất là
$$ \frac{W - m}{W - (1 - \varepsilon) m} = 1 - \frac{\varepsilon m}{W - (1 - \varepsilon) m} \le 1 - 0.43 \, \varepsilon . $$ {#eq:sdpr-runs}
Vậy xác suất để cả 1000 lần chạy độc lập với $\varepsilon = 0.01$ đều thất bại nhiều nhất là $0.9957^{1000} < 0.014$. Trong thực tế, vài lần chạy là đủ. @exr:sdpr-derandomize cho thấy cách thay mặt phẳng ngẫu nhiên bằng một phép tính.

Một mặt phẳng ngẫu nhiên có tọa độ thực chỉ là một mô hình lý tưởng. Máy tính có các số giả ngẫu nhiên với hữu hạn chữ số. Một sai số làm tròn chỉ có thể đặt $i$ sai phía nếu $g \cdot v_i$ gần 0, và xác suất để $\lvert g \cdot v_i \rvert \le 10^{-10}$ nhỏ hơn $10^{-10}$. Ta không tính sai số này trong các định lý của chương.

::: check chk:sdpr-rounding
1. Hai vectơ có tích trong bằng 0. Bài toán quy hoạch gán giá trị nào cho một cạnh giữa chúng, và xác suất để một mặt phẳng ngẫu nhiên tách chúng là bao nhiêu?
2. Trong một đồ thị hai phía, bài toán quy hoạch có một nghiệm tối ưu với $v_i = \pm e$ cho một vectơ đơn vị $e$. @alg:sdpr-goemans-williamson trả về gì với nghiệm này?
3. Mọi vectơ của một nghiệm bằng nhau. Kết quả là lát cắt nào, và vì sao điều này không mâu thuẫn với định lý?
4. Với góc $\theta \in (0, \pi]$ nào thì bài toán quy hoạch và mặt phẳng cho cùng một số?
:::
