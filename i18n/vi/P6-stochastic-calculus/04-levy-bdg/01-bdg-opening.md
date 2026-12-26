---
title: Hai câu hỏi về một martingale
source: content/P6-stochastic-calculus/04-levy-bdg/01-bdg-opening.md
source_hash: "7e6a4b7b"
translator: agent
reviewed_by: ""
---

Cho $B$ là một chuyển động Brown xuất phát từ $0$, và đặt $\operatorname{sgn}(x) = 1$ với $x > 0$ và $\operatorname{sgn}(x) = -1$ với $x \le 0$, như trong @ex:itoi-sign. Quá trình
$$ Y_t = \int_0^t \operatorname{sgn}(B_s) \, dB_s $$ {#eq:bdg-sgn}
là một martingale địa phương liên tục có móc $\langle Y \rangle_t = \int_0^t \operatorname{sgn}(B_s)^2 \, ds = t$ (@prop:itoi-stopping). Vậy $Y$ là một martingale bị chặn trong $L^2$ trên mỗi đoạn $[0, T]$, và $\mathbb{E} Y_t^2 = t$ (@prop:qvs-h2-bracket). Đây là hai mômen đầu của một chuyển động Brown, nhưng chúng chưa nói rằng $Y_t$ có phân phối chuẩn, hay các số gia của $Y$ độc lập. Hàm dưới dấu tích phân đổi dấu mỗi lần $B$ đi qua $0$, và @fig:bdg-sgn-integral cho thấy $Y_t$ không phải là một hàm của $B_t$.

::: example ex:bdg-sgn-sample (Phân phối của tích phân dấu)
Lấy $10000$ quỹ đạo của $B$ trên $[0, 1]$, mỗi quỹ đạo có $1000$ bước, và tính các tổng trái của @eq:bdg-sgn. Các giá trị $Y_1$ có trung bình mẫu $-0.0072$ với sai số chuẩn $0.0100$, trung bình của bình phương là $0.9995$ và trung bình của lũy thừa bậc bốn là $3.0394$. Một biến chuẩn tắc có các mômen này lần lượt là $0$, $1$ và $3$. Tỉ lệ các giá trị có $Y_1 \le 1$ là $0.8437$, cách $\Phi(1) = 0.8413$ một khoảng bằng $0.7$ sai số chuẩn. @fig:bdg-histogram so sánh biểu đồ tần suất với mật độ chuẩn.
:::

::: figure fig:bdg-histogram {fig=p6-bdg-histogram width=0.75}
Biểu đồ tần suất của $10000$ giá trị $Y_1$ trong @ex:bdg-sgn-sample, được chia tỉ lệ để có diện tích $1$, và mật độ chuẩn tắc (nét đứt).
:::

::: algorithm alg:bdg-sgn (Tích phân dấu dọc theo một quỹ đạo)
Hàm `SgnIntegral` đọc một quỹ đạo trên một lưới và trả về các tổng trái tích lũy của $\operatorname{sgn}(B) \, dB$.

```go file=examples/P6/maxima/maxima.go region=sgn
for k := 0; k+1 < len(b); k++ {
    y[k+1] = y[k] + Sgn(b[k])*(b[k+1]-b[k])
}
```
:::

Câu hỏi thứ nhất là $Y$ có phải là một chuyển động Brown hay không. Mục 4.2 trả lời câu hỏi này cho mọi martingale địa phương liên tục: câu trả lời là có ngay khi móc bằng $t$. Chứng minh áp dụng công thức Itô cho hàm mũ $e^{i u Y_t + u^2 t/2}$.

Câu hỏi thứ hai là về độ lớn. Với một martingale địa phương liên tục $M$ xuất phát từ $0$ và một thời điểm dừng $\tau$, cực đại $M^*_\tau = \sup_{t \le \tau} \lvert M_t \rvert$ lớn đến đâu khi biết móc $\langle M \rangle_\tau$? Với $p = 2$, câu trả lời suy ra từ Chương 1. Nếu $\mathbb{E} \langle M \rangle_\tau < \infty$, thì quá trình được dừng $M^\tau$ thuộc $\mathbb{H}^2$ với $\mathbb{E} M_\tau^2 = \mathbb{E} \langle M \rangle_\tau$, và bất đẳng thức Doob @eq:qvs-doob-infinity cho
$$ \mathbb{E} \langle M \rangle_\tau \le \mathbb{E} (M^*_\tau)^2 \le 4 \, \mathbb{E} \langle M \rangle_\tau . $$ {#eq:bdg-two}
Với $p = 1$ bất đẳng thức Doob không còn đúng, và với $p < 1$ hoàn toàn không có bất đẳng thức cực đại nào kiểu Doob. Mục 4.5 chứng minh rằng $(M^*_\tau)^p$ và $\langle M \rangle_\tau^{p/2}$ vẫn có trung bình so sánh được với nhau với mỗi $p > 0$.

::: check chk:bdg-opening
1. Cho $H_s = \operatorname{sgn}(B_s)$ với $s \le 1$ và $H_s = 2$ với $s > 1$. Móc của $\int_0^t H \, dB$ là gì?
2. Với $M = B$ và $\tau = 1$, hai vế của @eq:bdg-two cho gì, và giá trị $\mathbb{E} (B^*_1)^2 = 1.8319$ của Mục 4.6 nằm ở đâu?
:::
