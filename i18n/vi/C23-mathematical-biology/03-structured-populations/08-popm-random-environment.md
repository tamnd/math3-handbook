---
title: Tăng trưởng trong một môi trường ngẫu nhiên
source: content/C23-mathematical-biology/03-structured-populations/08-popm-random-environment.md
source_hash: "23224762"
translator: agent
reviewed_by: ""
---

Các năm tốt và các năm xấu đến theo một thứ tự ngẫu nhiên. Cho một quần thể tăng gấp đôi trong một năm tốt và giữ lại $45\%$ số cá thể trong một năm xấu, mỗi loại năm có xác suất $1/2$. Hệ số trung bình là $1.225$ mỗi năm. Quần thể có tăng không?

## Trung bình và đường đi điển hình

::: theorem thm:popm-geometric-mean (Tăng trưởng điển hình và tăng trưởng trung bình) {lean="none: chứng minh dùng luật mạnh số lớn của P3; Mathlib có một luật mạnh số lớn, nhưng không có mô hình này"}
Cho $\lambda_1, \lambda_2, \ldots$ là các biến ngẫu nhiên i.i.d. với $\lambda_1 > 0$ và $\mathbb{E} \lvert \ln \lambda_1 \rvert < \infty$. Cho $N_0 > 0$ là một số, và đặt $N_t = \lambda_t N_{t-1}$ với $t \ge 1$. Khi đó:

1. $\frac1t \ln N_t \to \mathbb{E} \ln \lambda_1$ hầu chắc chắn.
2. $\mathbb{E} N_t = N_0 (\mathbb{E} \lambda_1)^t$, trong đó $\mathbb{E} \lambda_1 \in (0, \infty]$.
3. $e^{\mathbb{E} \ln \lambda_1} \le \mathbb{E} \lambda_1$, với dấu bằng khi và chỉ khi $\lambda_1$ hầu chắc chắn là hằng số.
4. Nếu $\mathbb{E} \ln \lambda_1 < 0$, thì $N_t \to 0$ hầu chắc chắn. Nếu $\mathbb{E} \ln \lambda_1 > 0$, thì $N_t \to \infty$ hầu chắc chắn.
:::

::: proof
*Phần 1.* Ta có $\ln N_t = \ln N_0 + \sum_{s=1}^t \ln \lambda_s$. Các số hạng $\ln \lambda_s$ là i.i.d. và khả tích, nên @prop:slaw-iid-truncation cho $\frac1t \sum_{s \le t} \ln \lambda_s \to \mathbb{E} \ln \lambda_1$ hầu chắc chắn ([[kolmogorov-strong-law|luật mạnh số lớn]]). Ngoài ra $\frac1t \ln N_0 \to 0$.

*Phần 2.* Các thừa số độc lập và $\ge 0$, nên trung bình của tích $N_t = N_0 \lambda_1 \cdots \lambda_t$ là tích của các trung bình. Điều này cũng đúng khi một trung bình bằng $\infty$, theo định lý hội tụ đơn điệu.

*Phần 3.* Đặt $\mu = \mathbb{E} \ln \lambda_1$ và $X = \ln \lambda_1$. Vì $e^y \ge 1 + y$, với dấu bằng chỉ tại $y = 0$, ta có $e^X \ge e^\mu (1 + X - \mu)$, với dấu bằng chỉ ở những nơi $X = \mu$. Lấy trung bình: $\mathbb{E} \lambda_1 \ge e^\mu (1 + \mu - \mu) = e^\mu$. Nếu $\mathbb{E} \lambda_1 = e^\mu$, thì hiệu $e^X - e^\mu(1 + X - \mu) \ge 0$ có trung bình $0$, nên nó bằng $0$ hầu chắc chắn, và $X = \mu$ hầu chắc chắn. Chiều ngược lại là hiển nhiên.

*Phần 4.* Cho $\mu < 0$. Theo phần 1, hầu chắc chắn $\ln N_t \le t \mu / 2$ với mọi $t$ đủ lớn, nên $\ln N_t \to -\infty$. Trường hợp $\mu > 0$ cũng như vậy với $\ln N_t \ge t \mu / 2$.
:::

Vậy trung bình tăng với tốc độ $\ln \mathbb{E} \lambda$. Nhưng hầu hết mọi đường đi tăng với tốc độ $\mathbb{E} \ln \lambda$, và tốc độ này nhỏ hơn, trừ khi mọi năm đều như nhau. Số $e^{\mathbb{E} \ln \lambda}$ là trung bình nhân của hệ số. Năm 1969, Lewontin và Cohen nêu điểm này bằng những lời sau. "Even though the expectation of population size may grow infinitely large with time, the probability of extinction may approach unity, owing to the difference between the geometric and arithmetic mean growth rates" (Mặc dù kỳ vọng của cỡ quần thể có thể lớn vô hạn theo thời gian, xác suất tuyệt chủng có thể dần tới một, do sự khác nhau giữa tốc độ tăng trưởng trung bình nhân và tốc độ tăng trưởng trung bình cộng) [@lewontincohen1969, Abstract].

::: example ex:popm-good-bad (Hai loại năm)
Cho $\lambda = 2$ hoặc $\lambda = 0.45$, mỗi giá trị với xác suất $1/2$. Khi đó $\mathbb{E} \lambda = 1.225$, và $\mathbb{E} N_{20} = 1.225^{20} N_0 = 57.9 \, N_0$. Nhưng
$$ \mathbb{E} \ln \lambda = \tfrac12 (\ln 2 + \ln 0.45) = \tfrac12 \ln 0.9 = -0.0527 , $$
nên hầu hết mọi đường đi dần tới $0$, với hệ số điển hình $e^{-0.0527} = 0.9487$ mỗi năm. Sau 20 năm có 10 năm tốt, $N_{20} = 0.9^{10} N_0 = 0.349 \, N_0$. Một đường đi có $k$ năm tốt trong 20 năm chỉ đạt tới trung bình $57.9 \, N_0$ nếu $2^k \, 0.45^{20 - k} \ge 1.225^{20}$, tức là $k \ge 14$. Điều này có xác suất $2^{-20} \sum_{k=14}^{20} \binom{20}{k} = 0.058$. Trung bình cao là nhờ một ít đường đi may mắn này.
:::

@fig:popm-random cho thấy các đường đi của ví dụ này.

::: figure fig:popm-random {fig=c23-popm-random width=0.7}
Hai mươi đường đi của $\ln N_t$ cho @ex:popm-good-bad, với $N_0 = 1$ và $t = 0, 1, \dots, 100$. Đường thẳng phía trên là $t \ln 1.225$, lôgarit của trung bình $\mathbb{E} N_t$. Đường thẳng phía dưới là $t \, \mathbb{E} \ln \lambda = -0.0527 \, t$, đường đi điển hình của @thm:popm-geometric-mean.
:::

::: pitfall pit:popm-many-populations (Nhiều quần thể trong một môi trường)
Trung bình $\mathbb{E} N_t$ là trung bình trên nhiều quần thể, mỗi quần thể gặp dãy năm riêng của nó. Các cây trên cùng một cánh đồng gặp cùng các năm. Khi đó tổng của chúng là một đường đi, và nó theo tốc độ $\mathbb{E} \ln \lambda$, chứ không theo $\ln \mathbb{E} \lambda$. Trong @ex:popm-good-bad, một cánh đồng một triệu cây vẫn bị tuyệt chủng, vì mọi cây đều có cùng hệ số trong mỗi năm.
:::

## Các ma trận ngẫu nhiên

Khi có các lớp, mỗi năm có ma trận dự phóng $A_t$ riêng của nó, và $n(t) = P_t \, n(0)$ với $P_t = A_t \cdots A_1$. Cố định một chuẩn trên $\mathbb{R}^m$ và chuẩn toán tử của nó trên các ma trận, là chuẩn dưới nhân tính: $\lVert M M' \rVert \le \lVert M \rVert \, \lVert M' \rVert$. Viết $\ln 0 = -\infty$ và $\ln^+ x = \max(0, \ln x)$. Tốc độ của các trung bình đến từ một bổ đề về dãy số.

::: lemma lem:popm-fekete (Các dãy dưới cộng tính) {lean="none: Mathlib có bổ đề Fekete cho các dãy số thực, Subadditive.tendsto_lim, nhưng không cho giá trị âm vô cùng"}
Cho $a_t \in [-\infty, \infty)$ với $t \ge 1$, sao cho $a_{s+t} \le a_s + a_t$ với mọi $s, t \ge 1$. Khi đó $a_t / t \to \gamma = \inf_{t \ge 1} a_t / t$, một giới hạn trong $[-\infty, \infty)$.
:::

::: proof
Mỗi $a_t / t \ge \gamma$, nên chỉ cần chỉ ra $\limsup a_t / t \le c$ với mỗi số thực $c > \gamma$. Chọn $k$ với $a_k / k < c$. Mỗi $t > k$ có dạng $t = q k + j$ với $q \ge 1$ và $1 \le j \le k$, và bất đẳng thức cho $a_t \le q a_k + a_j$. Nếu $a_k = -\infty$, thì $a_t = -\infty$ với mọi $t > k$. Nếu không, đặt $M = \max(0, a_1, \ldots, a_k) < \infty$. Khi đó $a_t / t \le (q k / t)(a_k / k) + M / t$. Khi $t \to \infty$, $q k / t \to 1$ và $M / t \to 0$, nên $\limsup a_t / t \le a_k / k < c$.
:::

::: proposition prop:popm-random-matrices (Tăng trưởng với các ma trận ngẫu nhiên) {lean="none: chứng minh là bổ đề dưới cộng tính ở trên, với các giá trị trong tập số thực mở rộng mà dạng của Mathlib không nhận"}
Cho $A_1, A_2, \ldots$ là các ma trận thực ngẫu nhiên cỡ $m \times m$, i.i.d., với $\mathbb{E} \ln^+ \lVert A_1 \rVert < \infty$, và đặt $a_t = \mathbb{E} \ln \lVert P_t \rVert$.

1. Mỗi $a_t$ nằm trong $[-\infty, \infty)$, và $\frac1t a_t \to \gamma = \inf_t a_t / t$, với $-\infty \le \gamma < \infty$.
2. (Chỉ phát biểu.) Hầu chắc chắn, $\frac1t \ln \lVert P_t \rVert \to \gamma$.
3. Cho mọi $A_t \ge 0$, cho $n(0) > 0$, và lấy chuẩn $\lVert x \rVert_1 = \sum_i \lvert x_i \rvert$. Khi đó $\frac1t \ln \lVert n(t) \rVert_1 - \frac1t \ln \lVert P_t \rVert \to 0$ với mọi đường đi, trong đó hiệu được hiểu là $0$ nếu $P_t = 0$.
:::

Phần 2 là một định lý của Furstenberg và Kesten. Ta lấy nó từ Cohen, người phát biểu nó cho các dãy dừng và nêu dạng của nó cho các ma trận i.i.d. [@cohen1988, Theorem C, page 72]. Ta không chứng minh phần 2 ở đây. Số $\gamma$ là tốc độ tăng trưởng ngẫu nhiên của quần thể, và $e^\gamma$ đóng vai trò của $\lambda$.

::: proof
*Phần 1.* Vì chuẩn là dưới nhân tính, $\ln^+ \lVert P_t \rVert \le \sum_{s \le t} \ln^+ \lVert A_s \rVert$, và vế phải có trung bình hữu hạn. Vậy $a_t < \infty$. Ngoài ra $P_{s+t} = Q \, P_s$ với $Q = A_{s+t} \cdots A_{s+1}$, nên $\ln \lVert P_{s+t} \rVert \le \ln \lVert Q \rVert + \ln \lVert P_s \rVert$. Các ma trận $A_{s+1}, \ldots, A_{s+t}$ là i.i.d. với phân phối của $A_1$, nên $Q$ có phân phối của $P_t$ và $\mathbb{E} \ln \lVert Q \rVert = a_t$. Do đó $a_{s+t} \le a_t + a_s$, và @lem:popm-fekete cho giới hạn.

*Phần 3.* Với một ma trận $M \ge 0$, chuẩn toán tử ứng với $\lVert \cdot \rVert_1$ là tổng cột lớn nhất, $\max_j (\mathbf{1}^{\mathsf T} M)_j$. Đặt $c_1 = \min_j n_j(0) > 0$ và $c_2 = \sum_j n_j(0)$. Vì $n(t) = P_t n(0) \ge 0$,
$$ c_1 \lVert P_t \rVert \le \mathbf{1}^{\mathsf T} P_t \, n(0) = \lVert n(t) \rVert_1 \le c_2 \lVert P_t \rVert . $$
Lấy lôgarit và chia cho $t$. Nếu $P_t = 0$, cả hai lôgarit đều bằng $-\infty$, và hiệu bằng $0$ theo quy ước của ta.
:::

Với $m = 1$, mệnh đề cho $\gamma = \mathbb{E} \ln \lambda_1$, như trong @thm:popm-geometric-mean. Nếu $\mathbb{E} A_1$ hữu hạn, các trung bình $\mathbb{E} P_t = (\mathbb{E} A_1)^t$ tăng như $\rho(\mathbb{E} A_1)^t$ theo @thm:man-gelfand, trong khi đường đi điển hình tăng như $e^{\gamma t}$.

## Những hạt chờ đợi

Một cây hằng năm sống một mùa, nhưng hạt của nó có thể chờ trong đất. Mỗi năm, một tỉ lệ $g \in [0, 1]$ của số hạt nảy mầm. Một hạt nảy mầm cho một số ngẫu nhiên $Y_t$ hạt mới. Một hạt chờ đợi sống sót trong đất với xác suất $\sigma > 0$. Vậy
$$ N_{t+1} = \big( g Y_t + (1 - g) \sigma \big) N_t , \qquad \Lambda(g) = \mathbb{E} \ln \big( g Y + (1 - g) \sigma \big) . $$ {#eq:popm-seed-bank}
Theo @thm:popm-geometric-mean, $\Lambda(g)$ là tốc độ tăng trưởng của hầu hết mọi đường đi khi các sản lượng $Y_t$ là i.i.d. với phân phối của $Y$ và $\Lambda(g)$ hữu hạn.

::: proposition prop:popm-seed-bank (Khi nào nên giữ hạt trong đất) {lean="none: Mathlib có các hàm lõm và các tích phân, nhưng không có mô hình này"}
Cho $\sigma > 0$, và cho $Y \ge 0$ là một biến ngẫu nhiên với $\mathbb{E} Y < \infty$. Đặt $\sigma / 0 = \infty$.

1. $\Lambda$ hữu hạn trên $[0, 1)$, $\Lambda(1) = \mathbb{E} \ln Y \in [-\infty, \infty)$, và $\Lambda$ lõm trên $[0, 1]$.
2. Hệ số trung bình $g \, \mathbb{E} Y + (1 - g) \sigma$ là tuyến tính theo $g$. Nếu $\mathbb{E} Y > \sigma$, nó lớn nhất tại $g = 1$.
3. $\Lambda(g) \le \Lambda(1)$ với mọi $g \in [0, 1]$ khi và chỉ khi $\mathbb{E}(\sigma / Y) \le 1$.
:::

::: proof
*Phần 1.* Với $g < 1$, $(1 - g) \sigma \le g Y + (1 - g) \sigma \le Y + \sigma$, và $\ln (Y + \sigma) \le Y + \sigma$ có trung bình hữu hạn. Vậy $\Lambda(g)$ hữu hạn. Với mỗi giá trị $y$ của $Y$, hàm $g \mapsto \ln(g y + (1 - g) \sigma)$ là lôgarit của một hàm afin dương trên $[0, 1)$, nên nó lõm, và cũng lõm trên $[0, 1]$ với các giá trị trong $[-\infty, \infty)$. Trung bình của các hàm lõm là hàm lõm.

*Phần 2.* Điều này hiển nhiên từ tính tuyến tính.

*Phần 3.* Đặt $\phi_y(g) = \ln(g y + (1 - g) \sigma)$, và trước hết cho $\mathbb{E}(\sigma / Y) < \infty$. Khi đó $Y > 0$ hầu chắc chắn. Vì $\ln y \ge 1 - 1/y$, ta được $\Lambda(1) \ge 1 - \mathbb{E}(1/Y) > -\infty$. Với $y > 0$, hàm $\phi_y$ lõm và khả vi trên $[0, 1]$, với $\phi_y'(1) = 1 - \sigma / y$. Vậy độ dốc $q_y(g) = (\phi_y(1) - \phi_y(g)) / (1 - g)$ không tăng theo $g \in [0, 1)$, và nó dần tới $1 - \sigma / y$ khi $g \uparrow 1$. Nó nhiều nhất là $q_y(0) = \ln(y / \sigma) \le y / \sigma$, một đại lượng có trung bình hữu hạn. Theo định lý hội tụ đơn điệu cho một họ giảm có một cận trên khả tích,
$$ \frac{\Lambda(1) - \Lambda(g)}{1 - g} = \mathbb{E} \, q_Y(g) \to 1 - \mathbb{E}(\sigma / Y) \quad (g \uparrow 1) , $$
và vế trái không tăng theo $g$. Vậy nó $\ge 0$ với mọi $g < 1$ khi và chỉ khi giới hạn của nó $\ge 0$, tức là $\mathbb{E}(\sigma / Y) \le 1$.

Bây giờ cho $\mathbb{E}(\sigma / Y) = \infty$. Nếu $\Lambda(1) = -\infty$, thì $\Lambda(0) = \ln \sigma > \Lambda(1)$. Nếu $\Lambda(1)$ hữu hạn, thì $Y > 0$ hầu chắc chắn, và lập luận ở trên cho giới hạn $1 - \mathbb{E}(\sigma / Y) = -\infty$. Vậy $\Lambda(g) > \Lambda(1)$ với $g$ gần $1$. Trong cả hai trường hợp, $g = 1$ không phải là một điểm lớn nhất.
:::

Một đặc điểm làm giảm hệ số trung bình nhưng làm tăng tốc độ $\mathbb{E} \ln \lambda$ của đường đi điển hình là **rải rủi ro**. Childs, Metcalf và Rees viết rằng "the canonical example of diversified bet-hedging is seed dormancy in annual plants" (ví dụ kinh điển của sự rải rủi ro theo kiểu đa dạng hóa là sự ngủ nghỉ của hạt ở các cây hằng năm), theo Cohen [@childsmetcalfrees2010, Section 2; @cohen1966b]. Họ cho điều kiện $s \mathbb{E}[1/F_t] > 1$ để một sự trì hoãn nào đó là tốt nhất, với $s$ là tỉ lệ sống sót trong đất và $F_t$ là sản lượng [@childsmetcalfrees2010, Section 3]. Đây là phần 3 với $\sigma = s$ và $Y = F_t$.

::: example ex:popm-seed-bank (Hai năm tốt trong ba năm)
Cho $\sigma = 1$, và cho $Y = 3$ với xác suất $2/3$ và $Y = 0.1$ với xác suất $1/3$. Khi đó $\mathbb{E} Y = 2.03 > \sigma$, nên hệ số trung bình lớn nhất tại $g = 1$. Nhưng $\mathbb{E}(\sigma / Y) = \frac23 \cdot \frac13 + \frac13 \cdot 10 = 3.56 > 1$, nên $g = 1$ không phải là tốt nhất cho đường đi điển hình. Ở đây
$$ \Lambda(g) = \tfrac23 \ln(1 + 2g) + \tfrac13 \ln(1 - 0.9 g) , \qquad \Lambda'(g) = \frac{4/3}{1 + 2g} - \frac{0.3}{1 - 0.9 g} . $$
$\Lambda'(g) = 0$ cho $4 (1 - 0.9 g) = 0.9 (1 + 2g)$, nên $g = 31/54 = 0.574$.

| $g$ | $0$ | $0.25$ | $0.5$ | $0.574$ | $0.75$ | $1$ |
| --- | --- | --- | --- | --- | --- | --- |
| $\Lambda(g)$ | 0 | 0.185 | 0.263 | 0.267 | 0.236 | $-0.035$ |

Với $g = 0.574$, đường đi điển hình tăng $e^{0.267} = 1.31$ lần mỗi năm. Với $g = 1$, nó bị tuyệt chủng, mặc dù hệ số trung bình của nó là $2.03$.
:::

```go file=examples/C23/structured/random.go region=seedbank
// SeedRate returns E ln(g Y + (1 - g) sigma) for a yield Y that takes the value y[k] with
// the probability p[k], and the survival sigma of a seed in the soil.
func SeedRate(g, sigma float64, y, p []float64) float64 {
    s := 0.0
    for k := range y {
        s += p[k] * math.Log(g*y[k]+(1-g)*sigma)
    }
    return s
}
```

Phép thử `TestSeedBank` tìm $g$ tốt nhất bằng một phép tìm kiếm trên $[0, 1]$, cách này dùng được vì $\Lambda$ lõm, và so sánh nó với $31/54$.

::: check chk:popm-random-environment
1. Trong @ex:popm-good-bad, tại sao mọi đường đi có 13 năm tốt trong 20 năm đều kết thúc dưới trung bình?
2. Cho $\sigma = 1$ và $Y = y > 1$ là hằng số. Giá trị $g$ nào là tốt nhất, và điều này có khớp với @prop:popm-seed-bank không?
3. Tại sao phần 3 của @prop:popm-random-matrices cần $n(0) > 0$ chứ không chỉ $n(0) \ge 0$?
:::
