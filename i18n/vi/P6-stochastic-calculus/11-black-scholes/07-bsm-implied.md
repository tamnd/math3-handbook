---
title: Độ biến động ngụ ý
source: content/P6-stochastic-calculus/11-black-scholes/07-bsm-implied.md
source_hash: "fe76de09"
translator: agent
reviewed_by: ""
---

Công thức @eq:bsm-formula có một đầu vào mà thị trường không cho thấy: độ biến động $\sigma$. Lãi suất, giá cổ phiếu, giá thực hiện và ngày đáo hạn đều đã biết. Vì vậy các nhà giao dịch dùng công thức theo chiều ngược lại, và yết giá một quyền chọn mua bằng độ biến động cho ra giá của nó.

::: proposition prop:bsm-implied-unique (Độ biến động ngụ ý tồn tại và duy nhất)
Cố định $x > 0$, $K > 0$, $\tau > 0$ và $r$, và gọi $c(\sigma)$ là giá quyền chọn mua @eq:bsm-formula xem như một hàm của $\sigma > 0$. Khi đó $c$ liên tục và tăng ngặt, $c(\sigma) \to (x - K e^{-r \tau})^+$ khi $\sigma \to 0$, và $c(\sigma) \to x$ khi $\sigma \to \infty$. Vì vậy với mỗi giá $p$ thỏa mãn $(x - K e^{-r \tau})^+ < p < x$, có đúng một $\sigma > 0$ sao cho $c(\sigma) = p$.
:::

::: proof
Theo @prop:bsm-greeks, ta có $c'(\sigma) = \nu = x \varphi(d_1) \sqrt \tau > 0$, nên $c$ liên tục và tăng ngặt. Viết $a = \log(x/K) + r \tau$, nên $d_{1,2} = a/(\sigma \sqrt \tau) \pm \frac12 \sigma \sqrt \tau$.

Khi $\sigma \to \infty$, ta có $d_1 \to \infty$ và $d_2 \to -\infty$, nên $c \to x \cdot 1 - K e^{-r \tau} \cdot 0 = x$. Khi $\sigma \to 0$, có ba trường hợp.

1. Nếu $a > 0$ thì $d_1, d_2 \to \infty$ và $c \to x - K e^{-r \tau}$, một số dương vì $a > 0$ có nghĩa là $x > K e^{-r \tau}$.
2. Nếu $a < 0$ thì $d_1, d_2 \to -\infty$ và $c \to 0$, và ở đây $x - K e^{-r \tau} < 0$.
3. Nếu $a = 0$ thì $d_1, d_2 \to 0$ và $c \to \frac12 (x - K e^{-r \tau}) = 0$.

Trong mỗi trường hợp, giới hạn là $(x - K e^{-r \tau})^+$. Định lý giá trị trung gian cho một nghiệm của $c(\sigma) = p$, và tính tăng ngặt làm cho nghiệm đó là duy nhất.
:::

::: definition def:bsm-implied-volatility (Độ biến động ngụ ý)
Với một quyền chọn mua có giá $p$ nằm trong khoảng của @prop:bsm-implied-unique, số $\sigma$ với $c(\sigma) = p$ là độ biến động ngụ ý của nó.
:::

Số $\sigma$ này là **độ biến động ngụ ý** (implied volatility) của giá đó. Khoảng này không phải là một hạn chế trong thực tế: một giá quyền chọn mua nằm ngoài khoảng sẽ cho một cơ hội kinh doanh chênh lệch giá, vì quyền chọn mua có giá trị nhỏ hơn cổ phiếu và lớn hơn hợp đồng kỳ hạn (forward) $x - K e^{-r \tau}$ (@exr:bsm-forward).

::: algorithm alg:bsm-implied (Độ biến động ngụ ý)
Hàm `ImpliedVol` của `examples/P6/blackscholes` trước hết nhân đôi một cận trên `hi` cho đến khi giá nằm trong $[c(\mathtt{lo}), c(\mathtt{hi})]$. Sau đó nó thực hiện các bước Newton $\sigma - (c(\sigma) - p)/\nu$ và giữ khoảng chứa nghiệm; một bước ra khỏi khoảng này được thay bằng trung điểm của khoảng.

```go file=examples/P6/blackscholes/blackscholes.go region=implied
for i := 0; i < 100 && hi-lo > 1e-15; i++ {
    c := Call(s, k, t, r, sigma)
    if c > price {
        hi = sigma
    } else {
        lo = sigma
    }
    _, _, vega, _ := Greeks(s, k, t, r, sigma)
    next := sigma - (c-price)/vega
    if !(next > lo && next < hi) {
        next = 0.5 * (lo + hi)
    }
    if math.Abs(next-sigma) < 1e-14 {
        return next
    }
    sigma = next
}
```
:::

Với giá $10.4506$ của Mục 11.1, hàm trả về $0.2$. Nếu thị trường tuân theo @eq:bsm-stock thì mọi quyền chọn mua trên cổ phiếu đó sẽ có cùng một độ biến động ngụ ý. Các thị trường thực tế cho thấy một đường cong theo giá thực hiện, gọi là nụ cười (smile) hoặc độ lệch (skew) của độ biến động, và đường cong này thay đổi theo ngày đáo hạn. Để khớp với mọi quyền chọn mua cùng một lúc, một mô hình cho phép độ biến động phụ thuộc vào thời gian và giá.

::: definition def:bsm-local-volatility (Độ biến động địa phương)
Cho $\sigma(t, x) > 0$ là một hàm sao cho phương trình
$$ dS_t = r S_t \, dt + \sigma(t, S_t) S_t \, dW_t , \qquad S_0 = s_0 , $$ {#eq:bsm-local-volatility}
với một chuyển động Brown $W$ dưới $\mathbb{Q}$ có một nghiệm, và nghiệm đó duy nhất theo phân phối. Khi đó $\sigma(t, x)$ là một **độ biến động địa phương** (local volatility), và giá của một quyền chọn mua là $C(T, K) = e^{-rT} \, \mathbb{E}_{\mathbb{Q}} (S_T - K)^+$.
:::

Dupire phát hiện rằng giá của các quyền chọn mua với mọi giá thực hiện và mọi ngày đáo hạn xác định lại hàm này. Giả sử phân phối của $S_T$ có mật độ với mỗi $T > 0$, và $C$ thuộc $C^{1,2}$ theo $(T, K)$ trên $(0, \infty)^2$. Điều này đúng, chẳng hạn, khi $\sigma$ bị chặn và có một cận dưới dương, và $(t, y) \mapsto \sigma(t, e^y)$ trơn với các đạo hàm bị chặn. Khi đó các giá thỏa mãn phương trình tiến (forward equation)
$$ \partial_T C = \frac12 \sigma(T, K)^2 K^2 \, \partial_{KK} C - r K \, \partial_K C , \qquad C(0, K) = (s_0 - K)^+ , $$ {#eq:bsm-dupire}
theo các biến $T$ và $K$, và do đó
$$ \sigma(T, K)^2 = \frac{2 \big( \partial_T C + r K \, \partial_K C \big)}{K^2 \, \partial_{KK} C} $$
ở những nơi $\partial_{KK} C > 0$ [@dupire1994]. Ta chỉ phát biểu điều này và không chứng minh.

::: example ex:bsm-cev (Độ lệch sinh ra từ một độ biến động địa phương)
Lấy $\sigma(x) = 0.2 \sqrt{100/x}$, nên $\sigma(x) x = 2 \sqrt x$ và $\sigma(100) = 0.2$, với $s_0 = 100$, $r = 0.05$ và $T = 1$. Phương trình $dS = r S \, dt + 2 \sqrt{\lvert S \rvert} \, dW$ có một nghiệm mạnh duy nhất, theo định lý Yamada-Watanabe và các hệ quả của nó [@karatzasshreve1991, Chapter 5]. Ta chỉ dùng mô hình này để lấy số; chương trình dừng một quỹ đạo khi nó chạm $0$. Chương trình giải @eq:bsm-dupire trên các giá thực hiện từ $0$ đến $300$ với $600$ ô và $10000$ bước thời gian hiện, và tính độ biến động ngụ ý của mỗi giá.

| giá thực hiện $K$ | $C(1, K)$ | độ biến động ngụ ý | $\sigma(K)$ |
|---|---|---|---|
| $60$ | $42.9632$ | $0.2266$ | $0.2582$ |
| $80$ | $24.7523$ | $0.2114$ | $0.2236$ |
| $100$ | $10.4534$ | $0.2001$ | $0.2000$ |
| $120$ | $2.9481$ | $0.1911$ | $0.1826$ |
| $140$ | $0.5412$ | $0.1838$ | $0.1690$ |

Hàm $\sigma$ này không bị chặn gần $0$, và một quỹ đạo có thể chạm $0$, nên các điều kiện ở trên không còn đúng gần $0$. Bảng chỉ dùng @eq:bsm-dupire tại các giá thực hiện cách xa $0$, và phép kiểm tra sau đây là bằng chứng của ta cho các số trong bảng. Một lược đồ Euler cho cổ phiếu với $20000$ quỹ đạo và $200$ bước (hạt giống $1106$) cho $10.4277$ với sai số chuẩn $0.0979$ tại $K = 100$, phù hợp với bảng. Độ biến động ngụ ý giảm theo giá thực hiện, như $\sigma$, nhưng chậm hơn: tại $K$ nó gần với độ biến động địa phương tại $(100 + K)/2$, điểm giữa của giá ban đầu và giá thực hiện (@fig:bsm-skew).
:::

::: figure fig:bsm-skew {fig=p6-bsm-skew width=0.8}
Độ biến động ngụ ý của các giá quyền chọn mua trong mô hình độ biến động địa phương $\sigma(x) = 0.2 \sqrt{100/x}$ theo giá thực hiện từ $60$ đến $150$ (nét liền, có các chấm tại các giá thực hiện được tính), và chính độ biến động địa phương $\sigma(K)$ (nét đứt). Cả hai giảm từ trái sang phải và đi qua $0.2$ tại $100$; đường nét đứt dốc hơn.
:::

Thị trường của @eq:bsm-stock có một cổ phiếu và một chuyển động Brown. Với các quá trình giá tổng quát, @thm:bsm-no-arbitrage có một định lý đảo của Delbaen và Schachermayer. Cho các giá chiết khấu là các semimartingale bị chặn địa phương. Khi đó, tồn tại một độ đo tương đương mà dưới nó các giá này là martingale địa phương khi và chỉ khi không có bữa trưa miễn phí với rủi ro tiến tới không (free lunch with vanishing risk) [@delbaenschachermayer1994]. Điều kiện này nói rằng không có dãy chiến lược chấp nhận được nào có đồng thời hai tính chất sau: phần âm của các khoản lãi cuối cùng dần tới $0$ một cách đều, và các khoản lãi hội tụ hầu chắc chắn tới một giới hạn $\ge 0$ và dương với xác suất dương. Ta chỉ phát biểu điều này và không chứng minh.

Gatheral, Jaisson và Rosenbaum phát hiện trong dữ liệu thị trường rằng lôgarit của độ biến động thực hiện (realized volatility) biến thiên như một chuyển động Brown phân thứ với chỉ số Hurst gần $0.1$, gồ ghề hơn nhiều so với một quá trình khuếch tán [@gatheraljaissonrosenbaum2018]. Các mô hình độ biến động gồ ghề (rough volatility) như vậy thuộc về quyển dự kiến C35 Tính bất định của mô hình và độ biến động gồ ghề.

::: check chk:bsm-implied
1. Một quyền chọn mua với $x = K = 100$, $\tau = 1$ và $r = 0.05$ được yết giá $p = 4$. Vì sao nó không có độ biến động ngụ ý?
2. Quyền chọn mua ở Mục 11.1 được yết giá $10.5506$, cao hơn giá của nó ứng với $\sigma = 0.2$ một lượng $0.1$. Dùng vega $37.524$ để ước lượng độ biến động ngụ ý của nó bằng một bước Newton.
:::
