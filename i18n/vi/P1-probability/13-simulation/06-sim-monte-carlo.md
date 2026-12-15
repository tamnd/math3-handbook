---
title: Ước lượng Monte Carlo và sai số của chúng
source: content/P1-probability/13-simulation/06-sim-monte-carlo.md
source_hash: "c0aa158d"
translator: agent
reviewed_by: ""
---

Một mô phỏng thường kết thúc bằng một con số: một kỳ vọng, một xác suất, một tích phân. Chương 10 ước lượng những con số như vậy bằng các trung bình mẫu, với một khoảng sai số từ bất đẳng thức Hoeffding cho các biến bị chặn (@alg:monte-carlo). Chương 11 cho một khoảng sai số sắc hơn từ định lý giới hạn trung tâm (@ex:clt-monte-carlo). Mục này gộp hai điều đó lại thành sai số chuẩn của một ước lượng Monte Carlo, rồi chỉ ra hai cách làm sai số nhỏ hơn với cùng số mẫu.

## Ước lượng và sai số của nó

::: definition def:monte-carlo-estimator (Ước lượng Monte Carlo)
Cho $X_1, X_2, \dots$ độc lập với phân phối của $X$, và cho $h$ là một hàm với $\mathbb{E}[h(X)^2] < \infty$. **Ước lượng Monte Carlo** của $\theta = \mathbb{E}[h(X)]$ từ $n$ mẫu là
$$ \hat\theta_n = \frac1n \sum_{k=1}^{n} h(X_k) . $$
Với phương sai mẫu $s_n^2 = \frac{1}{n - 1} \sum_{k=1}^{n} \big( h(X_k) - \hat\theta_n \big)^2$, số $s_n / \sqrt n$ là [sai số chuẩn]{.idx} của ước lượng.
:::

Ước lượng này bao quát nhiều trường hợp. Một xác suất $\mathbb{P}(X \in A)$ là kỳ vọng của $h = \mathbf{1}_A$. Một tích phân $\int_0^1 h(u) \, du$ là $\mathbb{E}[h(U)]$ với một biến đều $U$. Lấy một đại lượng mà một mô phỏng tính ra, chẳng hạn độ dài của một hàng đợi sau một giờ. Kỳ vọng của nó là $\mathbb{E}[h(U_1, U_2, \dots)]$, trong đó $h$ chạy mô phỏng trên các số đều mà nó rút ra.

::: theorem thm:monte-carlo-error (Sai số của một ước lượng Monte Carlo)
Cho $\hat\theta_n$ là ước lượng Monte Carlo của $\theta = \mathbb{E}[h(X)]$, và cho $\sigma^2 = \operatorname{Var}(h(X))$. Khi đó:

1. $\mathbb{E}[\hat\theta_n] = \theta$ và $\operatorname{Var}(\hat\theta_n) = \sigma^2 / n$.
2. $\hat\theta_n \to \theta$ hầu chắc chắn khi $n \to \infty$.
3. Nếu $\sigma > 0$, thì với mỗi $z > 0$,
$$ \mathbb{P}\Big( |\hat\theta_n - \theta| \le z \frac{\sigma}{\sqrt n} \Big) \to 2\Phi(z) - 1 \quad \text{khi } n \to \infty . $$
:::

::: proof
Các biến $Y_k = h(X_k)$ độc lập với phân phối của $h(X)$ (@prop:jd-functions-independent), với kỳ vọng $\theta$ và phương sai $\sigma^2$. Phần 1 là tính tuyến tính của kỳ vọng và @thm:variance-of-sum cho các biến độc lập: $\operatorname{Var}(\hat\theta_n) = \frac{1}{n^2} \cdot n \sigma^2$. Phần 2 là luật mạnh số lớn (@thm:strong-law) cho các $Y_k$. Với phần 3, tổng chuẩn hóa $Z_n = \sqrt n (\hat\theta_n - \theta) / \sigma$ hội tụ theo phân phối đến $\mathcal N(0, 1)$ theo @thm:clt. Vì $\Phi$ liên tục, $\mathbb{P}(-z \le Z_n \le z) \to \Phi(z) - \Phi(-z) = 2\Phi(z) - 1$.
:::

Trong thực hành $\sigma$ chưa biết, và chương trình dùng $s_n$ thay cho nó. Khi đó khoảng $\hat\theta_n \pm 1.96 \, s_n / \sqrt n$ có mức tiệm cận $0.95$, như @def:confidence-interval và nhận xét sau nó đã nói. Đây là khoảng sai số của một ước lượng Monte Carlo: hãy báo cáo ước lượng cùng với sai số chuẩn của nó, và người đọc có thể tự lập khoảng.

Ba sự kiện suy ra từ định lý, và chúng chi phối thực hành mô phỏng.

- Sai số giảm như $1/\sqrt n$. Thêm một chữ số đúng cần gấp 100 lần số mẫu.
- Hằng số là độ lệch chuẩn $\sigma$ của một mẫu. Để giảm sai số đi một nửa, ta có thể lấy gấp bốn lần số mẫu, hoặc tìm một biến có cùng kỳ vọng và độ lệch chuẩn bằng một nửa.
- Tốc độ không phụ thuộc vào số chiều. Một tổng Riemann trên một lưới có $n$ điểm trong $d$ chiều có sai số bậc $n^{-1/d}$ với một hàm trơn, còn Monte Carlo giữ được $n^{-1/2}$. Trong 1 chiều, Monte Carlo thua quy tắc hình thang. Trong 10 chiều, nó thắng.

Các hàm `MonteCarlo` và `estimate` của `examples/P1/sampling` tính ước lượng và sai số chuẩn của nó.

```go file=examples/P1/sampling/sampling.go region=monte-carlo
x := make([]float64, n)
for k := range x {
    x[k] = h(rng.Float64())
}
return estimate(x)
```

::: example ex:sim-mc-exp (Một ví dụ mẫu: trung bình của e^U)
Ước lượng $\theta = \mathbb{E}[e^U] = \int_0^1 e^u \, du = e - 1 \approx 1.718282$. Phương sai của một mẫu là
$$ \sigma^2 = \mathbb{E}[e^{2U}] - (e - 1)^2 = \frac{e^2 - 1}{2} - (e - 1)^2 \approx 0.242036 , $$
nên $\sigma \approx 0.49197$. Phép thử của gói cho:

| $n$ | ước lượng | sai số chuẩn $s_n / \sqrt n$ | $\sigma / \sqrt n$ | sai số |
|---:|---:|---:|---:|---:|
| $10^2$ | $1.69760$ | $0.05101$ | $0.04920$ | $-0.02068$ |
| $10^3$ | $1.74727$ | $0.01541$ | $0.01556$ | $0.02899$ |
| $10^4$ | $1.70776$ | $0.00487$ | $0.00492$ | $-0.01053$ |
| $10^5$ | $1.71917$ | $0.00156$ | $0.00156$ | $0.00088$ |
| $10^6$ | $1.71887$ | $0.00049$ | $0.00049$ | $0.00058$ |

Sai số chuẩn bám sát $\sigma / \sqrt n$, ngay cả với $n = 100$. Các sai số có cỡ của sai số chuẩn, đôi khi lớn gấp đôi, như với $n = 10^3$ và $n = 10^4$: một biến chuẩn nằm ngoài $2$ độ lệch chuẩn với xác suất $0.046$. Phép thử cũng lập 1000 khoảng độc lập $\hat\theta_n \pm 1.96 \, s_n / \sqrt n$ với $n = 1000$, và 950 khoảng trong số đó chứa $e - 1$.
:::

@fig:monte-carlo-error cho thấy tốc độ này trên các thang logarit. Sai số căn trung bình bình phương của nhiều ước lượng độc lập nằm trên một đường thẳng có hệ số góc $-\frac12$. Sai số của một lần chạy dài dao động quanh đường thẳng đó. Nó tụt xuống rất thấp dưới đường thẳng ở những chỗ ước lượng cắt qua giá trị thực, và ta không rút ra được gì từ một chỗ tụt như vậy.

::: figure fig:monte-carlo-error {fig=p1-monte-carlo-error width=0.9}
Sai số của ước lượng Monte Carlo của $\mathbb{E}[e^U] = e - 1$ theo số mẫu $n$, trên các thang logarit. Các chấm là sai số căn trung bình bình phương của 200 ước lượng độc lập với mỗi $n$, và đường thẳng là $\sigma / \sqrt n$, với $\sigma = 0.4920$ và hệ số góc $-\frac12$. Đường màu xám là sai số của một lần chạy khi $n$ tăng.
:::

## Cần bao nhiêu mẫu

Trước một lần chạy dài, một lần chạy ngắn cho một ước lượng của $\sigma$. Để đạt nửa độ rộng $\varepsilon$ của một khoảng 95 phần trăm, giải $1.96 \, \sigma / \sqrt n = \varepsilon$:
$$ n = \Big( \frac{1.96 \, \sigma}{\varepsilon} \Big)^2 . $$
Với một xác suất $p$, $\sigma^2 = p(1 - p)$, và sai số tốt nhất nên được đo tương đối so với $p$. Nửa độ rộng tương đối $\varepsilon / p$ cần
$$ n = \frac{1.96^2 (1 - p)}{p \, (\varepsilon / p)^2} \approx \frac{3.84}{p \, (\varepsilon/p)^2} $$
mẫu với $p$ nhỏ. Với $p = 10^{-6}$ và sai số tương đối 10 phần trăm, con số này là $3.84 \cdot 10^8$ mẫu, và phần lớn chúng không cho thấy gì. Các biến cố hiếm cần các phương pháp của phần tiếp theo hoặc của @exr:sim-importance.

## Biến đối nghịch

Hằng số $\sigma$ là mục tiêu của các phương pháp giảm phương sai. Phương pháp đầu tiên dùng các số đều hai lần. Nếu $U$ có phân phối đều thì $1 - U$ cũng vậy (@prop:cl-uniform-facts). Vậy $h(U)$ và $h(1 - U)$ có cùng kỳ vọng $\theta$, và trung bình của chúng cũng vậy:
$$ A = \frac{h(U) + h(1 - U)}{2} . $$
Hai số hạng phụ thuộc nhau. Khi $h$ tăng, một giá trị $h(U)$ lớn đi kèm với một giá trị $h(1 - U)$ nhỏ, và các sai số triệt tiêu nhau một phần.

::: proposition prop:sim-antithetic (Các cặp đối nghịch)
Cho $U$ có phân phối đều trên $(0, 1)$, cho $h$ là một hàm với $\mathbb{E}[h(U)^2] < \infty$, $\sigma^2 = \operatorname{Var}(h(U))$, và cho $\rho$ là hệ số tương quan của $h(U)$ và $h(1 - U)$. Khi đó
$$ \operatorname{Var}(A) = \frac{\sigma^2}{2} (1 + \rho) . $$
Nếu $h$ đơn điệu, thì $\rho \le 0$, nên $\operatorname{Var}(A) \le \frac{\sigma^2}{2}$.
:::

::: proof
Các biến $h(U)$ và $h(1 - U)$ có cùng phân phối, nên có cùng phương sai $\sigma^2$. Theo @thm:variance-of-sum,
$$ \operatorname{Var}(A) = \frac14 \big( \sigma^2 + \sigma^2 + 2 \rho \sigma^2 \big) = \frac{\sigma^2}{2} (1 + \rho) . $$
Cho $h$ tăng; trường hợp giảm cũng vậy với $-h$. Với mọi $u$ và $v$ trong $(0, 1)$, các số $h(u) - h(v)$ và $h(1 - u) - h(1 - v)$ trái dấu hoặc bằng 0, vì $u \ge v$ cho $1 - u \le 1 - v$. Vậy
$$ \big( h(u) - h(v) \big) \big( h(1 - u) - h(1 - v) \big) \le 0 . $$
Đặt $u = U$ và $v = V$ với $V$ là một bản sao độc lập của $U$, và lấy kỳ vọng. Khai triển tích. Các cặp $(U, 1 - U)$ và $(V, 1 - V)$ có cùng phân phối và độc lập, nên bốn số hạng cho
$$ 2 \, \mathbb{E}[h(U) h(1 - U)] - 2 \, \mathbb{E}[h(U)] \, \mathbb{E}[h(1 - V)] = 2 \operatorname{Cov}\big(h(U), h(1 - U)\big) \le 0 . $$
Vậy $\rho \le 0$.
:::

Một cặp tốn hai lần tính $h$. Phép so sánh công bằng là với trung bình của hai mẫu độc lập, có phương sai $\frac{\sigma^2}{2}$. Vậy các cặp đối nghịch giảm phương sai theo thừa số $1 + \rho$, và chúng có ích đúng khi $\rho < 0$. Với một hàm $h$ khác xa một hàm đơn điệu, phương pháp có thể thua: với $h(u) = (u - \frac12)^2$, $h(1 - u) = h(u)$, và $\rho = 1$.

```go file=examples/P1/sampling/sampling.go region=antithetic
x := make([]float64, n/2)
for k := range x {
    u := rng.Float64()
    x[k] = (h(u) + h(1-u)) / 2
}
e := estimate(x)
e.N = 2 * len(x)
return e
```

Với $h(u) = e^u$, tích $h(U) h(1 - U) = e$ là một hằng số. Vậy
$$ \operatorname{Cov}\big(e^U, e^{1-U}\big) = e - (e - 1)^2 \approx -0.234211 , \qquad \rho \approx \frac{-0.234211}{0.242036} \approx -0.968 . $$
Phương sai của một cặp là $\frac{0.242036}{2} \cdot 0.0323 \approx 0.00391$, so với $0.121018$ của hai mẫu độc lập: một thừa số khoảng 31. Với $10^5$ lần tính $h$, phép kiểm thử của gói tìm được sai số chuẩn $0.000279$ với các cặp đối nghịch, so với $0.001557$ của Monte Carlo thông thường, một tỉ số phương sai bằng $31.1$. @fig:antithetic cho thấy các cặp và hai loại ước lượng.

::: figure fig:antithetic {fig=p1-antithetic width=1}
Các cặp đối nghịch cho $\mathbb{E}[e^U] = e - 1$. (a) 300 cặp $(e^U, e^{1-U})$. Chúng nằm trên đường cong $y = e / x$, với hệ số tương quan $-0.968$. (b) Các tổ chức đồ của 2000 ước lượng, mỗi ước lượng từ 100 số đều: các trung bình thông thường của 100 giá trị (rộng, độ lệch chuẩn $0.049$), và các trung bình của 50 cặp đối nghịch (hẹp, $0.0088$). Cả hai đều có tâm tại $e - 1$ (nét đứt).
:::

## Biến điều khiển

Phương pháp thứ hai dùng một biến có kỳ vọng đã biết. Cho $c(X)$ là một biến như vậy, với kỳ vọng đã biết $\mu_c = \mathbb{E}[c(X)]$. Với mỗi số $b$,
$$ h(X) - b \big( c(X) - \mu_c \big) $$
có kỳ vọng $\theta$. Theo @prop:jd-covariance-rules, phương sai của nó là
$$ v(b) = \sigma^2 - 2b \operatorname{Cov}(h, c) + b^2 \operatorname{Var}(c) , $$
trong đó $h$ và $c$ thay cho $h(X)$ và $c(X)$. Hàm bậc hai theo $b$ này nhỏ nhất tại
$$ b^* = \frac{\operatorname{Cov}(h, c)}{\operatorname{Var}(c)} , \qquad v(b^*) = \sigma^2 \big( 1 - \rho_{hc}^2 \big) , $$ {#eq:sim-control}
trong đó $\rho_{hc}$ là hệ số tương quan của $h(X)$ và $c(X)$ (@exr:sim-control-optimal). Một biến điều khiển tương quan mạnh với $h$, theo chiều nào cũng được, loại bỏ phần lớn phương sai. Chương trình không biết $b^*$, và nó ước lượng hệ số này bằng hiệp phương sai mẫu và phương sai mẫu. Hàm `Control` của gói làm việc đó.

Với $h(u) = e^u$, lấy $c(u) = u$, với $\mu_c = \frac12$ và $\operatorname{Var}(c) = \frac1{12}$. Khi đó $\operatorname{Cov}(e^U, U) = \mathbb{E}[U e^U] - \frac{e - 1}{2} = 1 - \frac{e-1}{2} \approx 0.140859$, nên $b^* \approx 1.690$ và $\rho_{hc}^2 \approx 0.9837$. Phương sai giảm theo thừa số $1 / (1 - 0.9837) \approx 61$. Phép thử tìm được sai số chuẩn $0.000198$ và tỉ số $61.7$, với $b$ được ước lượng từ chính $10^5$ mẫu đó.

Biến điều khiển là số hạng đầu tiên của một ý tưởng tốt hơn: $e^u \approx 1 + u$ gần 0, và phương pháp trừ đi một phần của $h$ có thể tích phân chính xác. Thêm các số hạng, chẳng hạn thêm $c(u) = u^2$, cần một phép hồi quy trên nhiều biến điều khiển, và thừa số tăng lên.

::: pitfall pit:sim-dependent-error (Một sai số chuẩn từ các mẫu phụ thuộc)
Sai số chuẩn $s_n / \sqrt n$ giả định các mẫu độc lập. Hai giá trị của một cặp đối nghịch phụ thuộc nhau, nên chương trình phải tính sai số chuẩn từ $n/2$ trung bình của các cặp, không phải từ $n$ giá trị, như hàm `Antithetic` làm. Điều tương tự đúng với các trạng thái của một xích Markov trong @sec:sim-metropolis, nơi sai số có thể lớn gấp nhiều lần $s_n / \sqrt n$.
:::

::: check chk:sim-monte-carlo
1. Một lần chạy $10^4$ mẫu cho $\hat\theta = 3.2$ và $s = 2$. Hãy đưa ra một khoảng 95 phần trăm. Bao nhiêu mẫu cho nửa độ rộng $0.01$?
2. Ước lượng $\int_0^1 \sqrt{u} \, du$ bằng các cặp đối nghịch. Phương sai có nhỏ hơn so với các mẫu độc lập không? Vì sao?
3. Với $h(u) = e^u$, biến điều khiển $c(u) = u$ loại bỏ 98 phần trăm phương sai. Biến điều khiển $c(u) = 1 - u$ loại bỏ bao nhiêu phần?
:::
