---
title: Các độ đo bất biến
source: content/P4-stochastic-processes/02-countable-chains/04-cmc-invariant.md
source_hash: "d8b34b88"
translator: agent
reviewed_by: ""
---

Trên một tập hữu hạn, một xích tối giản có một phân phối dừng duy nhất. P1 đã dựng nó từ các chuyến đi: số lần thăm $y$ trung bình trong một chuyến đi từ $x$, chia cho thời gian quay lại trung bình (@thm:stationary-exists-unique). Trên một tập đếm được, các số trung bình đó vẫn có nghĩa, nhưng tổng $m_x$ của chúng có thể vô hạn. Vì vậy ta bỏ điều kiện tổng khối lượng bằng $1$.

::: definition def:cmc-invariant-measure (Độ đo bất biến của xích)
Cho $P$ là một ma trận chuyển trên một tập đếm được $S$. Một **độ đo bất biến của xích** với ma trận $P$ là một hàm $\lambda : S \to [0, \infty)$, không đồng nhất bằng $0$, thỏa mãn
$$ \sum_{x \in S} \lambda(x) \, P(x, y) = \lambda(y) \quad \text{với mỗi } y \in S . $$ {#eq:cmc-invariant}
Viết theo dạng hàng, điều kiện này là $\lambda P = \lambda$.
:::

::: lean def:cmc-invariant-measure
:::

Tổng trong @eq:cmc-invariant có các số hạng trong $[0, \infty)$, nên nó có một giá trị trong $[0, \infty]$ với mỗi $\lambda$, và điều kiện đòi hỏi giá trị đó bằng $\lambda(y)$. Một độ đo bất biến với $\sum_x \lambda(x) = 1$ là một phân phối dừng (@def:stationary-distribution). Nếu $\sum_x \lambda(x)$ hữu hạn thì $\lambda / \sum_x \lambda(x)$ là một phân phối dừng. Nếu tổng này vô hạn thì không có bội nào của $\lambda$ là một phân phối. Quy nạp theo $n$ cho $\lambda P^n = \lambda$ với mỗi $n$.

Cố định một trạng thái $x$, và cho $\tau_x^+$ là thời điểm quay lại đầu tiên của nó (@def:cmc-return-time). Độ đo chuyến đi của $x$ đếm các lần thăm mỗi trạng thái trong chuyến đi đầu tiên từ $x$:
$$ \mu_x(y) = \mathbb{E}_x\Big[\sum_{k=0}^{\tau_x^+ - 1} \mathbf{1}_{\{X_k = y\}}\Big] = \sum_{k=0}^{\infty} \mathbb{P}_x(X_k = y, \ k < \tau_x^+) . $$ {#eq:cmc-excursion-measure}
Dạng thứ hai suy ra từ định lý Tonelli cho tổng các số hạng không âm. Độ đo này có $\mu_x(x) = 1$, vì lần thăm $x$ duy nhất trước $\tau_x^+$ là tại thời điểm $0$. Lấy tổng theo $y$ là đếm mọi thời điểm trước $\tau_x^+$, nên
$$ \sum_{y \in S} \mu_x(y) = \mathbb{E}_x[\tau_x^+] = m_x . $$ {#eq:cmc-excursion-mass}

::: theorem thm:cmc-invariant-measure (Độ đo chuyến đi là bất biến) {lean="none: độ đo bất biến dựng từ các chuyến đi cần lý thuyết hồi quy cho xích, mà Mathlib không có"}
Cho $P$ tối giản và hồi quy, và cho $x \in S$. Khi đó $\mu_x$ là một độ đo bất biến với $\mu_x(x) = 1$ và $0 < \mu_x(y) < \infty$ với mỗi $y$. Mỗi độ đo bất biến $\lambda$ có $0 < \lambda(x) < \infty$ và $\lambda = \lambda(x) \, \mu_x$.
:::

::: proof
Viết $\tau = \tau_x^+$. Xích hồi quy, nên dưới $\mathbb{P}_x$ ta có $\tau < \infty$ và $X_\tau = x = X_0$ hầu chắc chắn. Vậy số lần thăm $y$ tại các thời điểm $0, \ldots, \tau - 1$ bằng số lần thăm tại các thời điểm $1, \ldots, \tau$, và
$$ \mu_x(y) = \sum_{n=1}^{\infty} \mathbb{P}_x(X_n = y, \ n \le \tau) . $$
Biến cố $\{n \le \tau\} = \{\tau \le n - 1\}^c$ thuộc $\mathcal{F}_{n-1}$. Theo tính Markov tại thời điểm $n - 1$,
$$ \mathbb{P}_x(X_n = y, \ n \le \tau) = \sum_{z \in S} \mathbb{P}_x(X_{n-1} = z, \ n - 1 < \tau) \, P(z, y) . $$
Lấy tổng theo $n \ge 1$ và đổi thứ tự của các tổng, vốn có các số hạng không âm. Cùng với @eq:cmc-excursion-measure, ta được $\mu_x(y) = \sum_z \mu_x(z) P(z, y)$, nên $\mu_x P = \mu_x$.

Cho $y \in S$. Do tính tối giản, có $n$ và $m$ với $P^n(x, y) > 0$ và $P^m(y, x) > 0$. Khi đó $\mu_x(y) = (\mu_x P^n)(y) \ge \mu_x(x) P^n(x, y) > 0$, và $1 = \mu_x(x) = (\mu_x P^m)(x) \ge \mu_x(y) P^m(y, x)$. Vậy $\mu_x(y) \le 1 / P^m(y, x) < \infty$.

Cho $\lambda$ là một độ đo bất biến, và trước hết giả sử $\lambda(x) = 1$. Tách tổng trong @eq:cmc-invariant tại $z = x$, và làm tương tự với mỗi $\lambda(z)$ với $z \ne x$. Sau $n$ bước như vậy,
$$ \lambda(y) = \sum_{k=1}^{n} \mathbb{P}_x(X_k = y, \ k \le \tau) + \sum_{z_1, \ldots, z_n \ne x} \lambda(z_n) P(z_n, z_{n-1}) \cdots P(z_1, y) \ge \sum_{k=1}^{n} \mathbb{P}_x(X_k = y, \ k \le \tau) , $$
vì số hạng thứ $k$ của tổng thứ nhất là tổng của $P(x, z_{k-1}) P(z_{k-1}, z_{k-2}) \cdots P(z_1, y)$ theo $z_1, \ldots, z_{k-1} \ne x$. Cho $n \to \infty$. Theo phần đầu của chứng minh, vế phải tiến đến $\mu_x(y)$, nên $\lambda \ge \mu_x$. Bây giờ $\nu = \lambda - \mu_x$ nhận giá trị trong $[0, \infty)$, thỏa mãn $\nu P = \nu$, và $\nu(x) = 0$. Với mỗi $z$, chọn $m$ với $P^m(z, x) > 0$. Khi đó $0 = \nu(x) = (\nu P^m)(x) \ge \nu(z) P^m(z, x)$, nên $\nu(z) = 0$. Vậy $\lambda = \mu_x$.

Cùng lập luận đó với $\nu = \lambda$ chứng tỏ rằng $\lambda(x) = 0$ kéo theo $\lambda = 0$, mà hàm này không phải là một độ đo bất biến. Vậy $\lambda(x) > 0$, và trường hợp $\lambda(x) = 1$ áp dụng cho $\lambda / \lambda(x)$ cho $\lambda = \lambda(x) \mu_x$.
:::

Vậy một xích tối giản hồi quy có một độ đo bất biến duy nhất, sai khác một thừa số dương. Việc chọn $x$ chỉ thay đổi thừa số đó: $\mu_y = \mu_x / \mu_x(y)$. Đoạn mã ước lượng $\mu_x$ bằng cách chạy các chuyến đi và đếm các lần thăm.

::: algorithm alg:cmc-excursion-measure (Ước lượng độ đo chuyến đi) {lean="none: chứng minh rằng phương pháp đúng dựa vào sự kiện các chuyến đi độc lập cùng phân phối, mà Lean chưa có"}
```go file=examples/P4/chains/chains.go region=excursion-measure
// ExcursionMeasure runs the chain from x until it has come back to x runs times. It returns the mean number of
// visits to each state y in one excursion, counting the time 0 and not the return, and the mean length of an
// excursion, which estimates the mean return time m_x.
func ExcursionMeasure(rng *rand.Rand, step Step, x, runs int) (mu map[int]float64, meanLen float64) {
    mu = map[int]float64{}
    steps := 0
    for r := 0; r < runs; r++ {
        y := x
        for {
            mu[y]++
            y = step(rng, y)
            steps++
            if y == x {
                break
            }
        }
    }
    for y := range mu {
        mu[y] /= float64(runs)
    }
    return mu, float64(steps) / float64(runs)
}
```
:::

::: example ex:cmc-reflected-invariant (Bước ngẫu nhiên phản xạ)
Với bước ngẫu nhiên phản xạ @eq:cmc-reflected-walk, đặt $r = p / (1 - p)$. Độ đo $\lambda(k) = r^k$ là bất biến. Tại $y \ge 1$, tổng trong @eq:cmc-invariant bằng $r^{y-1} p + r^{y+1} (1 - p) = r^y \big((1 - p) + p\big) = r^y$, và tại $y = 0$ nó bằng $(1 - p) + r (1 - p) = 1$. Với $p = 0.4$ bước ngẫu nhiên là hồi quy, như @prop:cmc-birth-death chứng tỏ, nên $\mu_0(y) = (\frac23)^y$ theo @thm:cmc-invariant-measure. Hàm `ExcursionMeasure` với hạt giống $2$ và $10^5$ chuyến đi cho $\mu_0(1) \approx 0.6706$ và $\mu_0(2) \approx 0.4441$, so với $0.6667$ và $0.4444$. Độ dài trung bình $2.9996$ mà hàm này cho gần với $m_0 = \sum_y (\frac23)^y = 3$, như @eq:cmc-excursion-mass và @eq:cmc-reflected-m0 dự đoán (@fig:cmc-invariant).
:::

::: figure fig:cmc-invariant {fig=p4-cmc-invariant width=1.0}
Số lần thăm $y$ trung bình trong một chuyến đi từ $0$ của bước ngẫu nhiên phản xạ với $p = 0.4$. Các cột tính từ $20\,000$ chuyến đi với hạt giống numpy $4$, và các chấm là $\mu_0(y) = (\frac23)^y$. Chia cho $m_0 = 3$, các cột ước lượng phân phối dừng $\pi(y) = \frac13 (\frac23)^y$.
:::

Một xích tạm thời cũng có thể có các độ đo bất biến, nhưng chúng không nhất thiết là bội của nhau.

::: proposition prop:cmc-transient-invariant (Các độ đo bất biến của một bước ngẫu nhiên tạm thời)
Cho $0 < p < 1$ với $p \ne \frac12$, và cho $q = 1 - p$. Bước ngẫu nhiên trên $\mathbb{Z}$ với $P(x, x + 1) = p$ và $P(x, x - 1) = q$ là tạm thời. Cả $\lambda_1(x) = 1$ lẫn $\lambda_2(x) = (p/q)^x$ đều là độ đo bất biến, và không độ đo nào là bội của độ đo kia.
:::

::: proof
Viết $X_n = X_0 + \xi_1 + \cdots + \xi_n$ với các bước i.i.d. $\xi_k = \pm 1$ có kỳ vọng $p - q \ne 0$. Theo luật mạnh (@thm:slaw-kolmogorov), $X_n / n \to p - q$ hầu chắc chắn. Vậy $\lvert X_n \rvert \to \infty$, và bước ngẫu nhiên thăm $0$ hữu hạn lần. Theo @prop:markov-returns-geometric, trạng thái $0$ là tạm thời, và mọi trạng thái khác cũng vậy. Tại $y$, tổng trong @eq:cmc-invariant bằng $\lambda(y - 1) p + \lambda(y + 1) q$. Với $\lambda_1$, tổng này bằng $p + q = 1$. Với $\lambda_2$, nó bằng $(p/q)^{y} (q + p) = (p/q)^y$. Tỉ số $\lambda_2 / \lambda_1$ không phải là hằng số, vì $p \ne q$.
:::

::: lean prop:cmc-transient-invariant
:::

Khi $p = \frac12$, hai độ đo trùng nhau, và bước ngẫu nhiên là hồi quy (@thm:polya-recurrence). Khi đó, theo @thm:cmc-invariant-measure, độ đo đếm là độ đo bất biến duy nhất của nó, sai khác một thừa số, và $\mu_0(y) = 1$ với mỗi $y$. Một chuyến đi của bước ngẫu nhiên đơn giản từ $0$ thăm mỗi trạng thái $y$ trung bình một lần, dù $y$ ở xa đến đâu.

::: check chk:cmc-invariant
1. Hãy tìm mọi độ đo bất biến của xích mưa @eq:cmc-rain-chain.
2. Hãy chứng tỏ rằng bước ngẫu nhiên trên $\mathbb{Z}$ với $p = \frac12$ không có phân phối dừng.
3. Một xích trên $\mathbb{N}$ đi từ mỗi $k$ sang $k + 1$ với xác suất $1$. Hãy chứng tỏ rằng nó không có độ đo bất biến nào.
:::
