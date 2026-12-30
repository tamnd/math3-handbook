---
title: Hàng đợi M/M/1
source: content/P3-probability-theory/12-markov-processes/07-mkv-queue.md
source_hash: "c5208de5"
translator: agent
reviewed_by: ""
---

Khách hàng đến một người phục vụ theo một quá trình Poisson cường độ $\lambda = 2$ mỗi phút, và các thời gian phục vụ độc lập với phân phối $\operatorname{Exp}(\mu)$, $\mu = 3$. Họ chờ thành một hàng và được phục vụ theo thứ tự đến. Hàm Go `MM1` chạy hàng đợi này từ trạng thái rỗng với hạt giống $9$.

| chạy đến | số khách trung bình $L$ | thời gian trung bình $W$ | số lần đến mỗi phút | tỉ lệ thời gian có $0, 1, 2, 3, 4$ khách trong hệ thống |
| --- | --- | --- | --- | --- |
| $10^3$ | $1.7278$ | $0.8762$ | $1.9720$ | $0.3682$, $0.2225$, $0.1473$, $0.0927$, $0.0626$ |
| $10^6$ | $1.9958$ | $0.9986$ | $1.9986$ | $0.3339$, $0.2222$, $0.1479$, $0.0986$, $0.0658$ |

Các tỉ lệ tiến tới $\frac13 (\frac23)^k$, số khách trung bình tiến tới $2$, và thời gian trung bình tiến tới $1$. Trong cả hai lần chạy, tích của cường độ đến và $W$ lệch không quá $0.0002$ so với $L$. Mục này giải thích ba sự kiện đó.

::: algorithm alg:mkv-mm1 (Một hàng đợi M/M/1 điều khiển bởi sự kiện) {lean="none: được các phép thử Go kiểm tra"}
```go file=examples/P3/markov/markov.go region=mm1
// MM1 runs an M/M/1 queue that starts empty, with arrivals at rate lambda
// and service at rate mu, up to the time T. It serves the customers in
// order of arrival. It returns the time average of the number in the
// system, the mean time in the system of the customers who leave by T, the
// number of arrivals per unit time, and the fraction of time with k in the
// system for k = 0, ..., 4.
func MM1(rng *rand.Rand, lambda, mu, T float64) (meanQ, meanW, rate float64, frac [5]float64) {
    t := 0.0
    var queue []float64 // arrival times of the customers in the system
    nextA := rng.ExpFloat64() / lambda
    nextD := math.Inf(1)
    area, sumW, left, arrived := 0.0, 0.0, 0, 0
    for {
        next := math.Min(nextA, nextD)
        if next > T {
            next = T
        }
        n := len(queue)
        area += float64(n) * (next - t)
        if n < 5 {
            frac[n] += next - t
        }
        t = next
        if t >= T {
            break
        }
        if nextA <= nextD {
            queue = append(queue, t)
            arrived++
            if len(queue) == 1 {
                nextD = t + rng.ExpFloat64()/mu
            }
            nextA = t + rng.ExpFloat64()/lambda
        } else {
            sumW += t - queue[0]
            left++
            queue = queue[1:]
            if len(queue) > 0 {
                nextD = t + rng.ExpFloat64()/mu
            } else {
                nextD = math.Inf(1)
            }
        }
    }
    for i := range frac {
        frac[i] /= T
    }
    return area / T, sumW / float64(left), float64(arrived) / T, frac
}

```
:::

Gọi $Q_t$ là số khách hàng trong hệ thống, kể cả người đang được phục vụ, tại thời điểm $t$. Đây là **hàng đợi M/M/1**: chữ M thứ nhất nói rằng các lần đến là không nhớ, chữ M thứ hai nói rằng các lần phục vụ cũng vậy, và $1$ là số người phục vụ. Ở một trạng thái $k \ge 1$, lần đến tiếp theo xảy ra sau một thời gian có phân phối $\operatorname{Exp}(\lambda)$, và sự phục vụ đang diễn ra kết thúc sau một thời gian độc lập có phân phối $\operatorname{Exp}(\mu)$. Điều này suy ra từ tính không nhớ (P1, @thm:exponential-memoryless). Sự kiện xảy ra trước trong hai sự kiện đó đến sau một thời gian có phân phối $\operatorname{Exp}(\lambda + \mu)$, và nó là một lần đến với xác suất $\lambda / (\lambda + \mu)$ (@prop:mkv-superposition). Vậy $(Q_t)$ là một xích sinh tử với $\lambda_k = \lambda$ và $\mu_k = \mu$. Các tốc độ của nó bị chặn bởi $\lambda + \mu$, nên cách xây dựng của @def:mkv-continuous-chain dùng được trên tập vô hạn $\{0, 1, 2, \ldots\}$.

::: theorem thm:mkv-mm1 (Hàng đợi M/M/1)
Đặt $\rho = \lambda / \mu$. Nếu $\rho < 1$, có đúng một phân phối $\pi$ với $\pi Q = 0$, đó là phân phối hình học
$$ \pi(k) = (1 - \rho) \rho^k \quad (k \ge 0) , $$
với trung bình $\rho / (1 - \rho) = \lambda / (\mu - \lambda)$. Nếu $\rho \ge 1$, không có phân phối $\pi$ nào với $\pi Q = 0$.
:::

::: proof
Theo @prop:mkv-birth-death-stationary, một phân phối với $\pi Q = 0$ có $\pi(k) = \pi(0) \rho^k$. Tổng $\sum_k \rho^k$ hữu hạn đúng khi $\rho < 1$, và khi đó $\pi(0) = 1 - \rho$. Trung bình là $\sum_k k (1 - \rho) \rho^k = \rho / (1 - \rho)$.
:::

::: lean thm:mkv-mm1
:::

Với $\lambda = 2$ và $\mu = 3$, ta có $\rho = \frac23$, $\pi(k) = \frac13 (\frac23)^k$ và trung bình là $2$, như trong bảng. Người phục vụ bận trong tỉ lệ $1 - \pi(0) = \rho$ của thời gian. Với $\rho > 1$, hàng đợi tiến tới $\infty$. Với $\rho = 1$, nó quay về $0$ lặp đi lặp lại, nhưng thời gian trung bình để quay về là vô hạn. @fig:mkv-queue vẽ một quỹ đạo và các tỉ lệ thời gian.

::: figure fig:mkv-queue {fig=p3-mkv-queue width=1.0 panels=2}
Hàng đợi M/M/1 với $\lambda = 2$ và $\mu = 3$, từ hạt giống numpy $9$. (a) Số khách trong hệ thống theo thời gian, đến $t = 100$, từ một hàng đợi rỗng. (b) Các tỉ lệ thời gian có $k$ khách trong hệ thống trong một lần chạy đến $t = 100\,000$, với $k \le 8$, cùng với phân phối hình học $\frac13 (\frac23)^k$ vẽ bằng các chấm.
:::

Các tỉ lệ thời gian của một lần chạy dài tiến tới $\pi$. Đây là định lý ergodic cho các xích thời gian liên tục, mà P4 chứng minh [@norris1997, Chapter 3]. Thời gian trung bình trong hệ thống suy ra từ một quy tắc đúng cho hầu như mọi hàng đợi.

::: proposition prop:mkv-little (Định luật Little) {lean="none: chứng minh cần các cận của diện tích dưới đường đi của hàng đợi, mà thư viện này chưa chứng minh"}
Xét một hàng đợi bắt đầu từ trạng thái rỗng, trong đó các khách hàng rời đi theo thứ tự đến của họ, như khi có một người phục vụ. Gọi $a_n$ là thời điểm đến và $W_n$ là thời gian trong hệ thống của khách hàng thứ $n$, và gọi $Q_t$ là số khách trong hệ thống tại thời điểm $t$. Giả sử rằng, dọc theo một quỹ đạo, $a_n / n \to 1 / \lambda$ và $\frac1n \sum_{i=1}^{n} W_i \to W$ với $0 < \lambda, W < \infty$. Khi đó
$$ L = \lim_{T \to \infty} \frac1T \int_0^T Q_t \, dt \quad \text{tồn tại, và} \quad L = \lambda W . $$
:::

::: proof
Khách hàng $i$ ở trong hệ thống trong khoảng $[a_i, a_i + W_i)$, nên $Q_t$ đếm các $i$ có $t$ nằm trong khoảng này. Gọi $A(T)$ là số lần đến tính đến $T$, và $D(T)$ là số khách hàng rời đi tính đến $T$. Do thứ tự rời đi, đây là $D(T)$ khách hàng đầu tiên. Tích phân $Q_t$ trên $[0, T]$ cộng lại thời gian mà mỗi khách hàng ở trong hệ thống trước $T$, nên
$$ \sum_{i \le D(T)} W_i \le \int_0^T Q_t \, dt \le \sum_{i \le A(T)} W_i . $$
Bây giờ $A(T) / T \to \lambda$, vì $a_n / n \to 1 / \lambda$, và do đó vế phải chia cho $T$ tiến tới $\lambda W$. Vì $\frac1n \sum_{i \le n} W_i$ hội tụ, nên $W_n / n \to 0$, do đó các thời điểm rời đi $a_n + W_n$ cũng thỏa $(a_n + W_n) / n \to 1 / \lambda$. Vậy cũng có $D(T) / T \to \lambda$, và vế trái chia cho $T$ tiến tới $\lambda W$.
:::

Với hàng đợi M/M/1 có $\rho < 1$, ta có $L = \rho / (1 - \rho)$ và cường độ đến là $\lambda$. Lý thuyết ergodic của P4 cũng chứng minh rằng trung bình $W$ của các thời gian trong hệ thống tồn tại. Thừa nhận điều này, mệnh đề cho
$$ W = \frac{L}{\lambda} = \frac{1}{\mu - \lambda} . $$
Với $\lambda = 2$ và $\mu = 3$, giá trị này là $1$, so với $0.9986$ trong lần chạy dài. Các bất đẳng thức của chứng minh đúng với mọi $T$, nên $L$ và tích của cường độ đến với $W$ chỉ khác nhau bởi các khách hàng còn trong hệ thống tại $T$. Đó là lý do chúng khớp nhau sát đến vậy trong bảng.

P4 đi xa hơn. Nó nghiên cứu các mạng hàng đợi, trong đó các khách hàng rời một người phục vụ sẽ đến xếp hàng ở một người phục vụ khác, và các hàng đợi với phân phối đến và phân phối phục vụ tổng quát. Đây không phải là các xích Markov, và lý thuyết đổi mới thay thế vai trò của ma trận Q.

::: check chk:mkv-queue
1. Với $\lambda = 2$ và $\mu = 3$, hãy tìm xác suất để một người quan sát tại một thời điểm ngẫu nhiên thấy ít nhất $3$ khách hàng.
2. Điều gì xảy ra với $L$ và $W$ khi $\lambda$ tăng lên tới $\mu$? Hãy tìm $L$ với $\rho = 0.9$ và $\rho = 0.99$.
3. Một cửa hàng trung bình có $10$ khách hàng bên trong, và mỗi giờ có $40$ khách hàng bước vào. Trung bình một khách hàng ở lại bao lâu?
:::
