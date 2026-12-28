---
title: Giá của một quyền chọn mua
source: content/P6-stochastic-calculus/11-black-scholes/01-bsm-opening.md
source_hash: "7eb9269c"
translator: agent
reviewed_by: ""
---

Giả sử giá của một cổ phiếu tuân theo $dS_t = \mu S_t \, dt + \sigma S_t \, dB_t$ với $S_0 = 100$, và một trái phiếu tăng như $e^{rt}$. Một quyền chọn mua kiểu châu Âu với giá thực hiện $K = 100$ và ngày đáo hạn $T = 1$ chi trả $(S_1 - 100)^+$ tại thời điểm $1$. Lấy $r = 0.05$ và $\sigma = 0.2$. Giá hợp lý của quyền chọn mua hôm nay là bao nhiêu?

Phỏng đoán đầu tiên là khoản chi trả trung bình, chiết khấu theo trái phiếu. Theo @prop:ssde-gbm, $\log S_1$ có phân phối chuẩn với trung bình $\log 100 + \mu - \sigma^2/2$ và phương sai $\sigma^2$, nên trung bình của $(S_1 - 100)^+$ là một tích phân Gauss. Với $\mu = 0.1$, giá phỏng đoán $e^{-r} \, \mathbb{E} (S_1 - 100)^+$ bằng $13.950$. Nó tăng theo $\mu$, và điều đó là tất nhiên: một cổ phiếu tăng giá nhanh hơn thì trung bình chi trả nhiều hơn.

Câu trả lời của chương này thì khác. Giá là
$$ C = S_0 \Phi(d_1) - K e^{-rT} \Phi(d_2) , \qquad d_1 = \frac{\log(S_0/K) + (r + \sigma^2/2) T}{\sigma \sqrt T} , \quad d_2 = d_1 - \sigma \sqrt T , $$ {#eq:bsm-opening}
và đây là công thức của Black và Scholes (@thm:bsm-formula). Ở đây $d_1 = 0.35$, $d_2 = 0.15$ và $C = 10.4506$, với mọi giá trị của $\mu$.

::: example ex:bsm-opening-price (Giá của quyền chọn mua)
Với $S_0 = K = 100$, $T = 1$, $r = 0.05$ và $\sigma = 0.2$, ta có $\log(S_0/K) = 0$ và $d_1 = (0.05 + 0.02)/0.2 = 0.35$, nên $d_2 = 0.15$. Vì $\Phi(0.35) = 0.63683$, $\Phi(0.15) = 0.55962$ và $e^{-0.05} = 0.95123$, ta được
$$ C = 100 \cdot 0.63683 - 100 \cdot 0.95123 \cdot 0.55962 = 10.4506 . $$
Trung bình chiết khấu của khoản chi trả dưới phân phối thật là $13.950$ với $\mu = 0.1$. Giá $10.4506$ là trung bình chiết khấu dưới một phân phối mà ở đó cổ phiếu tăng với tốc độ $r$ thay cho $\mu$.
:::

::: algorithm alg:bsm-call (Giá của một quyền chọn mua)
Hàm `Call` của `examples/P6/blackscholes` trả về @eq:bsm-opening cho giá cổ phiếu `s`, giá thực hiện `k`, thời gian `t` còn lại đến ngày đáo hạn, lãi suất `r` và độ biến động `sigma`. `Phi` được tính từ hàm sai số bù.

```go file=examples/P6/blackscholes/blackscholes.go region=call
d1, d2 := D(s, k, t, r, sigma)
return s*Phi(d1) - k*math.Exp(-r*t)*Phi(d2)
```
:::

Vì sao tỉ suất sinh lợi trung bình có thể biến mất khỏi công thức? Sau đây là ý tưởng, và các Mục 11.2 đến 11.5 làm cho nó chính xác. Giả sử giá của quyền chọn mua tại thời điểm $t$ là $v(t, S_t)$ với một hàm trơn $v$. Hãy giữ một quyền chọn mua và bán $\Delta_t = \partial_x v(t, S_t)$ cổ phiếu. Trong một khoảng thời gian ngắn, thay đổi của danh mục đầu tư này là
$$ dv - \Delta_t \, dS_t = \Big( \partial_t v + \frac12 \sigma^2 S_t^2 \, \partial_{xx} v \Big) dt + (\partial_x v - \Delta_t) \, dS_t , $$
theo công thức Itô, và số hạng cuối bằng $0$. Danh mục này không có rủi ro trong khoảng $dt$, nên nó phải sinh lợi với lãi suất $r$ của trái phiếu. Nếu điều đó sai, người ta có thể đi vay với lãi suất $r$ để mua nó, hoặc bán nó rồi cho vay với lãi suất $r$, và có lãi mà không chịu rủi ro. Tốc độ $\mu$ chỉ xuất hiện qua $dS_t$, và phép phòng hộ đã khử $dS_t$. Vì vậy $v$ là nghiệm của một phương trình không chứa $\mu$ (@exr:bsm-hedged-portfolio).

Lập luận trên giả sử rằng có một giá và giá đó trơn. Chương này đi theo chiều ngược lại. Nó dựng một danh mục đầu tư gồm cổ phiếu và trái phiếu có giá trị tại $T$ bằng khoản chi trả, không thêm tiền vào và không rút tiền ra sau thời điểm ban đầu. Khi đó chi phí của danh mục này là giá duy nhất không tạo ra cơ hội kinh doanh chênh lệch giá. Công cụ để dựng nó là định lý biểu diễn Itô, còn độ đo dùng để tính chi phí của nó đến từ định lý Girsanov.

::: check chk:bsm-opening
1. Tính $d_1$ và $d_2$ khi $S_0 = 110$ và các số khác như trong @ex:bsm-opening-price.
2. Khi $T \to 0$, giá @eq:bsm-opening dần tới giá trị nào với $S_0 > K$, và với $S_0 < K$?
:::
