---
title: Định luật Little và hàng đợi M/G/1
source: content/P4-stochastic-processes/07-renewal-theory/07-renw-queues.md
source_hash: "dae51883"
translator: agent
reviewed_by: ""
---

P3 đã chứng minh định luật Little $L = \lambda W$ cho các khách rời đi theo thứ tự đến. Kết quả đó cần giả thiết cường độ đến $\lambda$ và thời gian trung bình $W$ trong hệ thống tồn tại dưới dạng giới hạn (@prop:mkv-little). Với một hàng đợi trống đi trống lại nhiều lần, lý thuyết đổi mới chứng minh rằng cả hai giới hạn đều tồn tại, và nó không cần đến thứ tự.

## Định luật Little

Khách thứ $i$ đến tại thời điểm $a_i$, với $0 \le a_1 \le a_2 \le \cdots$, và ở trong hệ thống trong thời gian $W_i \ge 0$. Số khách trong hệ thống tại thời điểm $t$ là $Q_t = \#\{i : a_i \le t < a_i + W_i\}$, còn $A(t) = \#\{i : a_i \le t\}$ đếm các lần đến. Ta giả thiết rằng hệ thống tái sinh khi nó trống:

> Có một quá trình đổi mới $(S_n)$ với $\mu < \infty$ và các số nguyên $\nu_n \ge 1$ sao cho $\nu_n$ khách đến trong $[S_{n-1}, S_n)$, và tất cả họ đều rời đi trước $S_n$. Gọi $V_n$ là tổng các thời gian $W_i$ của họ. Các bộ ba $(X_n, \nu_n, V_n)$ là i.i.d. với $\mathbb{E}[\nu_1] < \infty$ và $\mathbb{E}[V_1] < \infty$.

Ta gọi một hệ thống như vậy là một *hàng đợi có tái sinh*. Số người phục vụ và thứ tự phục vụ là tùy ý.

::: theorem thm:renw-little (Định luật Little) {lean="none: chứng minh dựa vào định lý đổi mới có thưởng, mà Lean chưa có"}
Trong một hàng đợi có tái sinh, các giới hạn sau tồn tại hầu chắc chắn:
$$ \lambda = \lim_{t \to \infty} \frac{A(t)}{t} = \frac{\mathbb{E}[\nu_1]}{\mu} , \qquad W = \lim_{n \to \infty} \frac1n \sum_{i=1}^n W_i = \frac{\mathbb{E}[V_1]}{\mathbb{E}[\nu_1]} , \qquad L = \lim_{t \to \infty} \frac1t \int_0^t Q_s \, ds = \frac{\mathbb{E}[V_1]}{\mu} . $$ {#eq:renw-little}
Vậy $L = \lambda W$. Đây là **định luật Little**.
:::

::: proof
*Cường độ.* Số $A(t)$ nằm giữa $\nu_1 + \cdots + \nu_{N_t}$ và cùng tổng đó cộng thêm số hạng kế tiếp. Sau khi chia cho $t$, hai tổng có cùng giới hạn $\mathbb{E}[\nu_1] / \mu$ theo @thm:renw-reward, vì $\nu_{N_t + 1} / t \to 0$ như trong chứng minh của @prop:renw-regenerative.

*Số khách.* Các khách của chu kỳ $n$ chỉ ở trong hệ thống trong $[S_{n-1}, S_n)$. Vậy $\int_{S_{n-1}}^{S_n} Q_s \, ds$ là tổng các thời gian của họ, tức là $V_n$. Như trong chứng minh của @prop:renw-regenerative, giới hạn là $\mathbb{E}[V_1]/\mu$.

*Thời gian trong hệ thống.* Ta đếm theo khách thay vì theo thời gian. Các tổng $M_k = \nu_1 + \cdots + \nu_k$ tạo thành một quá trình đổi mới với các khoảng cách $\nu_k$, và $V_k$ là một phần thưởng của chu kỳ thứ $k$ của nó. Tổng $\sum_{i \le n} W_i$ nằm giữa tổng phần thưởng của các chu kỳ đã hoàn tất tới $n$ và cùng tổng đó cộng thêm một chu kỳ. Vậy @thm:renw-reward cho giới hạn $\mathbb{E}[V_1] / \mathbb{E}[\nu_1]$ khi $n$ chạy qua các số nguyên.

Tích của hai giới hạn đầu là giới hạn thứ ba.
:::

@fig:renw-little minh họa ý tưởng của chứng minh. Diện tích giữa hai bậc thang của các lần đến và các lần rời đi có thể cắt thành các cột, cho ra $\int Q$, hoặc thành các hàng, cho ra $\sum W_i$.

::: figure fig:renw-little {fig=p4-renw-little width=1.0}
Các lần đến (bậc thang trên) và các lần rời đi (bậc thang dưới) trong hai chu kỳ của một hàng đợi có một người phục vụ. Một cột của vùng tô đậm tại thời điểm $t$ có chiều cao $Q_t$. Một hàng có độ dài $W_i$ nếu các khách rời đi theo thứ tự đến. Diện tích của mỗi chu kỳ là $V_n$.
:::

## Hàng đợi M/G/1

**Hàng đợi M/G/1** có một người phục vụ. Các khách đến theo một quá trình Poisson cường độ $\lambda$, và các thời gian phục vụ $B_1, B_2, \ldots$ của họ là i.i.d. với một phân phối tổng quát trên $(0, \infty)$, độc lập với các lần đến. Hàng đợi bắt đầu trống, và ta phục vụ theo thứ tự đến. Chữ M là viết tắt của “memoryless” (không nhớ), chữ G là viết tắt của “general” (tổng quát). Cường độ tải $\rho = \lambda \, \mathbb{E}[B_1]$ là số lần đến trung bình trong một lần phục vụ, và ta giả thiết $\rho < 1$.

Với một phân phối tổng quát của $B$, số khách trong hệ thống không phải là một quá trình Markov, vì quá khứ của lần phục vụ đang diễn ra có ảnh hưởng. Kendall chỉ quan sát hàng đợi tại các thời điểm có một khách rời đi [@kendall1951]. Gọi $D_n$ là số khách mà khách thứ $n$ để lại phía sau. Khách kế tiếp rời đi được phục vụ sau đó, và trong lần phục vụ này có $J_{n+1}$ khách mới đến. Vậy
$$ D_{n+1} = \max(D_n - 1, 0) + J_{n+1} , \qquad D_0 = 0 . $$ {#eq:renw-departures}
Các $J_n$ là i.i.d., vì chúng đếm các lần đến trong các giai đoạn phục vụ rời nhau. Với điều kiện $B = b$, số $J$ có phân phối Poisson với trung bình $\lambda b$. Vậy $(D_n)$ là một xích Markov trên $\mathbb{N}$, gọi là *xích Markov nhúng*. Chương 3 đã nghiên cứu nó cho $J$ có phân phối Poisson, tức là trường hợp thời gian phục vụ là hằng số. Ở đây
$$ \mathbb{E}[J] = \rho , \qquad \mathbb{E}[J(J - 1)] = \lambda^2 \, \mathbb{E}[B^2] . $$ {#eq:renw-arrival-moments}

::: proposition prop:renw-pollaczek-khinchine (Công thức Pollaczek-Khinchine) {lean="none: chứng minh dựa vào lý thuyết ergodic của xích Markov, mà Lean chưa có"}
Cho $\rho < 1$ và $\mathbb{E}[B^2] < \infty$. Xích Markov nhúng tối giản, không tuần hoàn và hồi quy dương. Phân phối dừng $\pi$ của nó có $\pi(0) = 1 - \rho$ và trung bình
$$ \sum_{j \ge 0} j \, \pi(j) = \rho + \frac{\lambda^2 \, \mathbb{E}[B^2]}{2 (1 - \rho)} . $$ {#eq:renw-pk}
Trung bình này cũng là số khách trung bình về lâu dài $L$ trong hệ thống.
:::

::: proof
*Tính hồi quy.* Vì $B > 0$ nên mỗi giá trị của $J$ có xác suất dương. Vậy từ $0$ xích đến được mỗi trạng thái trong một bước, và từ $j \ge 1$ nó đi tới $j - 1$ trong một bước với xác suất dương. Xích tối giản, và nó không tuần hoàn vì $P(0, 0) > 0$. Với $V(j) = j$ và $j \ge 1$, độ trôi là $PV(j) - V(j) = \rho - 1 < 0$, và $PV(0) = \rho$. Theo tiêu chuẩn Foster (@thm:drift-foster), xích hồi quy dương.

*Phân phối dừng.* Đặt $G(s) = \sum_j \pi(j) s^j$ và $K(s) = \mathbb{E}[s^J]$ với $0 \le s < 1$. Nếu $D$ có phân phối $\pi$ và độc lập với $J$ thì $\max(D - 1, 0) + J$ có phân phối $\pi$. Với $0 < s < 1$, điều này được viết thành
$$ G(s) = \Big( \pi(0) + \frac{G(s) - \pi(0)}{s} \Big) K(s) , \qquad \text{nên} \qquad G(s) \, \big( K(s) - s \big) = \pi(0) (1 - s) K(s) . $$ {#eq:renw-pk-transform}
Đặt $u = 1 - s$. Theo @eq:renw-arrival-moments, $K(1 - u) = 1 - \rho u + \frac12 \kappa u^2 + o(u^2)$ với $\kappa = \lambda^2 \mathbb{E}[B^2]$, khi $u \to 0$. Vậy $K(s) - s = (1 - \rho) u + \frac12 \kappa u^2 + o(u^2)$. Chia @eq:renw-pk-transform cho $u$ và cho $u \to 0$: đẳng thức $G(1) = 1$ cho $1 - \rho = \pi(0)$. Tiếp theo,
$$ \frac{1 - G(s)}{u} = \frac{K(s) - s - (1 - \rho) u K(s)}{u \, (K(s) - s)} = \frac{\frac12 \kappa u^2 + \rho (1 - \rho) u^2 + o(u^2)}{(1 - \rho) u^2 + o(u^2)} \to \rho + \frac{\kappa}{2 (1 - \rho)} . $$
Vế trái là $\sum_j \pi(j) (1 + s + \cdots + s^{j-1})$, đại lượng này tăng tới $\sum_j j \, \pi(j)$ khi $s \to 1$, theo định lý hội tụ đơn điệu. Điều này chứng minh @eq:renw-pk.

*Hàng đợi tái sinh.* Gọi $S_n$ là thời điểm người phục vụ rảnh lần thứ $n$. Các lần đến sau $S_n$ tạo thành một quá trình Poisson mới, độc lập với quá khứ, và các thời gian phục vụ sắp tới cũng là mới. Vậy các chu kỳ là i.i.d. Số khách $\nu_1$ trong một chu kỳ là thời điểm quay lại $0$ của xích Markov nhúng, nên $\mathbb{E}[\nu_1] = 1/\pi(0) = 1/(1 - \rho)$ theo @eq:cmc-kac. Một chu kỳ gồm một khoảng rảnh có trung bình $1/\lambda$ và $\nu_1$ lần phục vụ. Biến cố $\{\nu_1 \ge i\}$ được quyết định trước khi lần phục vụ khách thứ $i$ bắt đầu, nên như trong đẳng thức Wald, $\mu = \frac1\lambda + \mathbb{E}[B] \, \mathbb{E}[\nu_1] = \frac{1}{\lambda (1 - \rho)}$. Vậy cường độ đến trong @eq:renw-little là $\mathbb{E}[\nu_1]/\mu = \lambda$.

*Hai trung bình trùng nhau.* Các khách mà khách thứ $i$ để lại phía sau là những người đã đến trong thời gian $W_i$. Thời gian này chỉ phụ thuộc vào các lần đến tới $a_i$ và vào các lần phục vụ $B_1, \ldots, B_i$, và biến cố $\{\nu_1 \ge i\}$ cũng vậy. Các lần đến về sau độc lập với cả hai. Vậy $\mathbb{E}[D_i \mathbf{1}_{\{\nu_1 \ge i\}}] = \lambda \, \mathbb{E}[W_i \mathbf{1}_{\{\nu_1 \ge i\}}]$, và lấy tổng theo $i$ ta được $\mathbb{E}[\sum_{i=1}^{\nu_1} D_i] = \lambda \, \mathbb{E}[V_1]$. Vì $D_0 = D_{\nu_1} = 0$ nên vế trái bằng $\mathbb{E}[\nu_1] \sum_j j \, \pi(j)$ theo @eq:cmc-excursion-measure và @thm:cmc-invariant-measure. Nó hữu hạn, nên $\mathbb{E}[V_1] < \infty$ và @thm:renw-little áp dụng được. Do đó $\sum_j j \, \pi(j) = \lambda \, \mathbb{E}[V_1] / \mathbb{E}[\nu_1] = \lambda W = L$.
:::

Phân phối của thời gian phục vụ chỉ tham gia qua hai mômen đầu tiên của nó. Với cùng một cường độ tải, các lần phục vụ thất thường làm hàng chờ dài hơn (@fig:renw-mg1), và lý do là nghịch lý kiểm tra. Một khách thấy người phục vụ đang bận phải chờ phần còn lại của một lần phục vụ đã bắt đầu, và phần còn lại này có trung bình $\mathbb{E}[B^2] / (2 \mathbb{E}[B])$. Thừa số $1/(1 - \rho)$ đến từ các khách đứng trước (@exr:renw-pk-wait).

::: algorithm alg:renw-mg1 (Mô phỏng một hàng đợi M/G/1)
Trạng thái là danh sách các thời điểm rời đi của các khách trong hệ thống. Chương trình tìm $L$ dưới dạng một diện tích và $W$ dưới dạng một trung bình theo khách.

```go file=examples/P4/renewal/renewal.go region=mg1
// MG1 returns the mean number L in the system up to the arrival of customer n, and the mean time W in the system of
// the n customers. The arrivals have the rate lambda.
func MG1(rng *rand.Rand, lambda float64, service Law, n int) (L, W float64) {
    arrival, free, area := 0.0, 0.0, 0.0
    var leave []float64 // the departure times of the customers in the system, in order
    for range n {
        next := arrival + rng.ExpFloat64()/lambda
        area += float64(len(leave)) * (next - arrival)
        for len(leave) > 0 && leave[0] <= next {
            area -= next - leave[0]
            leave = leave[1:]
        }
        arrival = next
        free = max(free, arrival) + service(rng) // the server is free again
        leave = append(leave, free)
        W += free - arrival
    }
    return area / arrival, W / float64(n)
}
```
:::

::: lean alg:renw-mg1
:::

Với các lần phục vụ có trung bình 1 và cường độ đến $\lambda = 0.8$, một lần chạy với một triệu khách từ hạt giống 4 cho

| phân phối của thời gian phục vụ | $\mathbb{E}[B^2]$ | $L$ theo @eq:renw-pk | $L$, mô phỏng | $\lambda W$, mô phỏng |
| --- | --- | --- | --- | --- |
| hằng | $1$ | $2.4$ | $2.404$ | $2.402$ |
| mũ | $2$ | $4$ | $3.963$ | $3.964$ |
| gamma với tham số hình dạng $\frac12$ | $3$ | $5.6$ | $5.609$ | $5.609$ |

Hai cột cuối đến từ cùng một quỹ đạo, nên chúng khớp với nhau tốt hơn so với khớp với công thức.

::: figure fig:renw-mg1 {fig=p4-renw-mg1 width=0.9}
Số khách trung bình $L$ trong một hàng đợi M/G/1 theo cường độ tải $\rho$, với ba phân phối thời gian phục vụ có cùng trung bình. Các chấm là các giá trị mô phỏng của bảng.
:::

::: check chk:renw-queues
1. Một bệnh viện có 40 bệnh nhân đến mỗi ngày, và mỗi bệnh nhân nằm viện trung bình 6 ngày. Trung bình có bao nhiêu giường đang được dùng?
2. Trong một hàng đợi M/G/1 với $\rho = 0.5$, hãy so sánh $L$ khi thời gian phục vụ là hằng số và khi nó có phân phối mũ.
3. Hãy áp dụng định luật Little cho riêng người phục vụ, không phải cho cả hàng đợi. Nó cho biết gì về tỉ lệ thời gian mà người phục vụ bận?
:::
