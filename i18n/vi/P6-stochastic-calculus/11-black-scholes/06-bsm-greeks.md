---
title: Các hệ số Hy Lạp
source: content/P6-stochastic-calculus/11-black-scholes/06-bsm-greeks.md
source_hash: "fe5ad62f"
translator: agent
reviewed_by: ""
---

Một nhà giao dịch đã bán một quyền chọn muốn biết giá của nó thay đổi ra sao khi cổ phiếu, thời gian hoặc độ biến động thay đổi. Các đạo hàm của giá trả lời câu hỏi này, và mỗi đạo hàm được ký hiệu bằng một chữ cái Hy Lạp.

::: definition def:bsm-greeks (Các hệ số Hy Lạp)
Cho $v(t, x)$ là giá của một quyền lợi tài chính tại thời điểm $t$ khi $S_t = x$, tính với độ biến động $\sigma$. Các hệ số delta, gamma, theta và vega của nó là
$$ \Delta = \partial_x v , \qquad \Gamma = \partial_{xx} v , \qquad \Theta = \partial_t v , \qquad \nu = \partial_\sigma v . $$
:::

Chúng được gọi chung là **các hệ số Hy Lạp của quyền chọn** (option Greeks). Theo @thm:bsm-pde, delta là số cổ phiếu trong chiến lược sao chép, và @eq:bsm-pde trở thành $\Theta + \frac12 \sigma^2 x^2 \Gamma + r x \Delta - r v = 0$.

::: proposition prop:bsm-greeks (Các hệ số Hy Lạp của quyền chọn mua)
Với quyền chọn mua của @thm:bsm-formula và $\tau = T - t > 0$, ta có
$$ \Delta = \Phi(d_1) , \quad \Gamma = \frac{\varphi(d_1)}{x \sigma \sqrt \tau} , \quad \nu = x \varphi(d_1) \sqrt \tau , \quad \Theta = -\frac{x \varphi(d_1) \sigma}{2 \sqrt \tau} - r K e^{-r \tau} \Phi(d_2) . $$ {#eq:bsm-greeks}
:::

::: proof
Trước hết, $x \varphi(d_1) = K e^{-r \tau} \varphi(d_2)$. Thật vậy, $d_1^2 - d_2^2 = (d_1 - d_2)(d_1 + d_2) = \sigma \sqrt \tau (2 d_1 - \sigma \sqrt \tau) = 2 \log(x/K) + 2 r \tau$, nên $\varphi(d_2)/\varphi(d_1) = e^{(d_1^2 - d_2^2)/2} = x e^{r \tau}/K$.

Cho $y$ là một trong các biến $x$, $\sigma$ và $t$. Lấy đạo hàm của @eq:bsm-formula, ta được
$$ \partial_y C = x \varphi(d_1) \, \partial_y d_1 - K e^{-r \tau} \varphi(d_2) \, \partial_y d_2 + R_y = x \varphi(d_1) \, \partial_y (d_1 - d_2) + R_y , $$
trong đó $R_y$ gom các đạo hàm của các thừa số $x$ và $K e^{-r \tau}$: $R_x = \Phi(d_1)$, $R_\sigma = 0$ và $R_t = -r K e^{-r \tau} \Phi(d_2)$. Vì $d_1 - d_2 = \sigma \sqrt{T - t}$, ta có $\partial_x(d_1 - d_2) = 0$, $\partial_\sigma (d_1 - d_2) = \sqrt \tau$ và $\partial_t (d_1 - d_2) = -\sigma/(2 \sqrt \tau)$. Từ đó ta được $\Delta$, $\nu$ và $\Theta$. Khi đó $\Gamma = \partial_x \Phi(d_1) = \varphi(d_1) \partial_x d_1 = \varphi(d_1)/(x \sigma \sqrt \tau)$.
:::

::: example ex:bsm-greeks (Các hệ số Hy Lạp của quyền chọn mua ở Mục 11.1)
Với $x = K = 100$, $\tau = 1$, $r = 0.05$ và $\sigma = 0.2$, ta có $d_1 = 0.35$ và $\varphi(0.35) = 0.37524$. Vậy $\Delta = \Phi(0.35) = 0.6368$, $\Gamma = 0.37524/20 = 0.01876$, $\nu = 37.524$ và $\Theta = -3.7524 - 0.05 \cdot 95.123 \cdot 0.55962 = -6.414$. Phương trình đúng: $\Theta + \frac12 \cdot 0.04 \cdot 10^4 \cdot \Gamma + 0.05 \cdot 100 \cdot \Delta - 0.05 \cdot 10.4506 = 0$, sai khác phần làm tròn. Nhà giao dịch đã bán quyền chọn mua giữ $0.6368$ cổ phiếu. Nếu cổ phiếu tăng $1$, giá quyền chọn mua tăng khoảng $0.64$. Nếu độ biến động tăng từ $0.20$ lên $0.21$, giá đó tăng khoảng $0.38$. Mỗi ngày trôi qua làm giá đó giảm khoảng $6.414/365 = 0.018$.
:::

@fig:bsm-greeks vẽ $\Delta$ và $\Gamma$. Khi đến gần ngày đáo hạn, delta dần tới hàm bậc thang $\mathbf{1}\{x > K\}$, và gamma tập trung tại giá thực hiện.

::: figure fig:bsm-greeks {fig=p6-bsm-greeks width=0.95}
(a) Delta $\Phi(d_1)$ của quyền chọn mua với giá thực hiện $100$ theo giá cổ phiếu từ $60$ đến $140$, với $T = 1$ (nét liền) và $T = 0.1$ (nét đứt), $r = 0.05$ và $\sigma = 0.2$. Cả hai đi lên từ gần $0$ đến gần $1$, và đường cong ứng với $T = 0.1$ dốc hơn. (b) Gamma với cùng hai ngày đáo hạn đó. Mỗi đường có một đỉnh: đỉnh ứng với $T = 1$ thấp và rộng, tại khoảng $90$, còn đỉnh ứng với $T = 0.1$ nằm gần giá thực hiện, cao gấp khoảng ba lần và hẹp hơn nhiều.
:::

Phép phòng hộ của @thm:bsm-pde cần độ biến động thật $\sigma$. Một nhà giao dịch không biết nó thì dùng một số khác $s > 0$: người đó bán quyền lợi tài chính với giá $u(0, s_0)$ tính bằng $s$ và giữ $\partial_x u(t, S_t)$ cổ phiếu. Kết quả tiếp theo tính phần lãi hoặc lỗ của người đó.

::: proposition prop:bsm-wrong-volatility (Phòng hộ với độ biến động sai)
Cho $h$ là một hàm lồi trên $(0, \infty)$ và Lipschitz với hằng số $L$, chẳng hạn khoản chi trả của một quyền chọn mua hoặc một quyền chọn bán. Cho $s > 0$, gọi $u$ là hàm @eq:bsm-price-function với $s$ thay cho $\sigma$, và đặt $\Gamma^s_t = \partial_{xx} u(t, S_t)$. Chiến lược với $V_0 = u(0, s_0)$, $\xi_t = \partial_x u(t, S_t)$ khi $t < T$ và $\widetilde V_t = V_0 + \int_0^t \xi \, d\widetilde S$ là tự tài trợ, và
$$ V_T - h(S_T) = \frac12 \int_0^T e^{r(T - t)} \, \Gamma^s_t \, S_t^2 \, (s^2 - \sigma^2) \, dt \qquad \text{hầu chắc chắn} . $$ {#eq:bsm-wrong-volatility}
Ở đây $\Gamma^s_t \ge 0$. Vì vậy một phép phòng hộ với độ biến động cao hơn độ biến động thật thì có lãi, và một phép phòng hộ với độ biến động thấp hơn thì lỗ, trừ khi $h$ là hàm affin.
:::

::: proof
Cho $Y$ như trong chứng minh của @thm:bsm-pde với $s$ thay cho $\sigma$. Khi đó $u(t, x) = e^{-r \tau} \, \mathbb{E} h(x e^Y)$, và $\lvert h(x e^Y) - h(x' e^Y) \rvert \le L \lvert x - x' \rvert e^Y$ với $\mathbb{E} e^Y = e^{r \tau}$, nên $\lvert \partial_x u \rvert \le L$. Do đó $\int_0^T \xi_t^2 S_t^2 \, dt \le L^2 T \max_{t \le T} S_t^2 < \infty$, và với $\psi_t = \widetilde V_t - \xi_t \widetilde S_t$, @prop:bsm-discounted cho thấy chiến lược là tự tài trợ. Với mỗi $y$, hàm $x \mapsto h(x e^y)$ lồi, nên trung bình $u(t, \cdot)$ lồi và $\partial_{xx} u \ge 0$.

Hàm $u$ là nghiệm của @eq:bsm-pde với $s$ thay cho $\sigma$. Công thức Itô (@cor:itof-time) dưới $\mathbb{P}$, với $d\langle S \rangle = \sigma^2 S^2 \, dt$, cho ta, khi $t < T$, như trong chứng minh của @thm:bsm-pde,
$$ e^{-rt} u(t, S_t) = u(0, s_0) + \int_0^t \partial_x u \, d\widetilde S + \int_0^t e^{-rq} \Big( \partial_t u - r u + r S_q \partial_x u + \frac12 \sigma^2 S_q^2 \partial_{xx} u \Big) dq , $$
với $u$ và các đạo hàm của nó lấy tại $(q, S_q)$. Theo phương trình của $u$, hàm dưới dấu tích phân cuối là $\frac12 e^{-rq} (\sigma^2 - s^2) S_q^2 \partial_{xx} u$. Lấy $\widetilde V_t$ trừ đi đẳng thức này, ta được
$$ \widetilde V_t - e^{-rt} u(t, S_t) = \frac12 \int_0^t e^{-rq} \, \Gamma^s_q \, S_q^2 \, (s^2 - \sigma^2) \, dq \qquad (t < T) . $$
Cho $t \to T$. Vế trái dần tới $\widetilde V_T - e^{-rT} h(S_T)$, nhờ tính liên tục của $\widetilde V$ và phần 1 của @thm:bsm-pde. Hàm dưới dấu tích phân ở vế phải cùng dấu với $s^2 - \sigma^2$ với mọi $q$, nên các tích phân hội tụ tới tích phân trên $[0, T]$ theo @thm:mct-monotone. Nhân hai vế với $e^{rT}$.
:::

Phần lãi hoặc lỗ lớn nhất ở nơi gamma lớn, tức là gần giá thực hiện khi sắp đến ngày đáo hạn. Một nhà giao dịch bán quyền chọn và phòng hộ chúng bằng một độ biến động cao hơn độ biến động mà cổ phiếu thể hiện sẽ có lãi hầu chắc chắn, và đổi lại người mua phải trả giá cao hơn (@exr:bsm-wrong-vol-gain). El Karoui, Jeanblanc-Picqué và Shreve nghiên cứu công thức này và tính bền vững của phép phòng hộ khi độ biến động là ngẫu nhiên [@elkarouijeanblancshreve1998].

Một phép phòng hộ thực tế chỉ được tái cân bằng tại hữu hạn thời điểm. Tại mỗi thời điểm $t_i = iT/n$, nó giữ lượng cổ phiếu bằng delta $\partial_x v(t_i, S_{t_i})$ cho đến thời điểm tiếp theo, và giữ phần giá trị còn lại trong trái phiếu.

::: algorithm alg:bsm-hedge (Phòng hộ delta với thời gian rời rạc)
Hàm `HedgePath` của `examples/P6/blackscholes` đi theo một quỹ đạo của cổ phiếu dưới $\mathbb{P}$ với tỉ suất sinh lợi trung bình `mu`, xuất phát từ giá trị `value[0]`, giá của quyền chọn mua. Giữa hai thời điểm tái cân bằng liên tiếp, cổ phiếu thay đổi theo một bước chính xác của @eq:bsm-stock.

```go file=examples/P6/blackscholes/blackscholes.go region=hedge
for i := 0; i < n; i++ {
    delta, _, _, _ := Greeks(stock[i], k, t-float64(i)*h, r, sigma)
    bond := value[i] - delta*stock[i]
    stock[i+1] = stock[i] * math.Exp((mu-sigma*sigma/2)*h+sigma*math.Sqrt(h)*src.Normal())
    value[i+1] = delta*stock[i+1] + bond*math.Exp(r*h)
    if i+1 < n {
        price[i+1] = Call(stock[i+1], k, t-float64(i+1)*h, r, sigma)
    } else {
        price[n] = math.Max(stock[n]-k, 0)
    }
}
```
:::

::: example ex:bsm-hedge-path (Một quỹ đạo được phòng hộ)
Với hạt giống $1105$, $\mu = 0.1$ và $252$ thời điểm tái cân bằng, quyền chọn mua ở Mục 11.1 được phòng hộ dọc theo một quỹ đạo. Cổ phiếu kết thúc tại $S_1 = 86.6511$, nên quyền chọn mua chi trả $0$, và danh mục đầu tư kết thúc tại $V_1 = 0.3423$ (@fig:bsm-hedge). Trên $10000$ quỹ đạo, với các hạt giống $1102$, $1103$ và $1104$ cho $12$, $52$ và $252$ thời điểm, sai số $V_T - (S_T - K)^+$ có trung bình và độ lệch chuẩn như dưới đây; trung bình cách $0$ không quá hai sai số chuẩn.

| số thời điểm $n$ | trung bình (sai số chuẩn) | độ lệch chuẩn | độ lệch chuẩn nhân với $\sqrt n$ |
|---|---|---|---|
| $12$ | $-0.0032$ $(0.0187)$ | $1.8652$ | $6.461$ |
| $52$ | $-0.0111$ $(0.0093)$ | $0.9270$ | $6.685$ |
| $252$ | $0.0012$ $(0.0044)$ | $0.4392$ | $6.973$ |

Độ lệch chuẩn giảm như $n^{-1/2}$, nên muốn giảm một nửa sai số thì cần số thời điểm gấp bốn lần (@fig:bsm-hedging-error).
:::

::: figure fig:bsm-hedge {fig=p6-bsm-hedge width=0.95}
(a) Một quỹ đạo của cổ phiếu dưới $\mathbb{P}$ trên $[0, 1]$ với $252$ thời điểm tái cân bằng (hạt giống $1105$), từ $100$ đến $86.6511$, và giá thực hiện $100$ (nét đứt). (b) Giá trị $V_t$ của phép phòng hộ delta (nét liền) và giá $v(t, S_t)$ của quyền chọn mua (nét đứt) dọc theo cùng quỹ đạo đó. Hai đường cong luôn gần nhau và kết thúc gần $0$: $V_1 = 0.3423$ và khoản chi trả là $0$.
:::

::: figure fig:bsm-hedging-error {fig=p6-bsm-hedging-error width=0.95}
Biểu đồ tần suất của sai số phòng hộ $V_T - (S_T - K)^+$ trên $10000$ quỹ đạo với (a) $12$, (b) $52$ và (c) $252$ thời điểm tái cân bằng, với cùng thang ngang từ $-6$ đến $6$. Mỗi biểu đồ có tâm gần $0$, và độ phân tán giảm: độ lệch chuẩn đi từ $1.87$ xuống $0.93$ và $0.44$. Có $59$ sai số với $12$ thời điểm và $2$ sai số với $52$ thời điểm nằm ngoài $[-6, 6]$; chúng không được vẽ.
:::

::: check chk:bsm-greeks
1. Chứng tỏ rằng gamma và vega của một quyền chọn mua thỏa mãn $\nu = \sigma \tau x^2 \Gamma$, và kiểm tra điều đó với các số của @ex:bsm-greeks.
2. Trong @eq:bsm-wrong-volatility, lấy $s = \sigma$. Công thức nói gì?
:::
