---
title: Ước lượng
source: content/P2-statistics/03-point-estimation/02-pest-estimators.md
source_hash: "eed3bcc1"
translator: agent
reviewed_by: ""
---

Một nhà máy đánh số các máy của mình $1, 2, \dots, N$ theo thứ tự sản xuất. Sara thấy năm cái máy, với các số 14, 61, 33, 87 và 52. Nhà máy đã làm ra bao nhiêu cái máy? Hai câu trả lời hiện ra trong đầu. Các số được rải đều trên $1, \dots, N$, nên trung bình của chúng phải gần điểm giữa $\frac{N+1}{2}$. Trung bình là 49.4, và điều này cho $2 \cdot 49.4 - 1 = 97.8$. Hoặc ta có thể bắt đầu từ số lớn nhất, 87. Năm số cắt $1, \dots, N$ thành nhiều mẩu, và khoảng trống phía trên 87 phải dài xấp xỉ khoảng trống trung bình giữa các số. Điều này cho $87 + \frac{87}{5} - 1 = 103.4$. Sara nên tin quy tắc nào? Để trả lời, ta xem mỗi quy tắc như một biến ngẫu nhiên, và ta hỏi nó hành xử thế nào trên mọi mẫu có thể đã xảy ra.

## Ước lượng và độ chệch

::: definition def:pest-estimator (Ước lượng)
Cho $\{P_\theta : \theta \in \Theta\}$ là một mô hình cho dữ liệu $X$, và cho $g(\theta)$ là số mà ta muốn biết. Một **ước lượng** của $g(\theta)$ là một thống kê $T = t(X)$ được dùng để đoán $g(\theta)$. Ở đây $t$ là một hàm đã biết trên không gian mẫu, và nó không phụ thuộc vào $\theta$. Giá trị $t(x)$ tại dữ liệu quan sát được là giá trị ước lượng.
:::

Định nghĩa đòi hỏi rất ít. Hằng số $T = 7$ là một ước lượng, và quan sát đầu tiên cũng vậy. Định nghĩa chỉ loại trừ những quy tắc dùng $\theta$ chưa biết. Chất lượng của một ước lượng không nằm trong định nghĩa. Nó đến từ phân phối của $T$ dưới mỗi $P_\theta$, mà Chương 2 gọi là phân phối mẫu của $T$. Một ước lượng của $\theta$ thường được viết là $\hat\theta$, và $\hat\theta_n$ khi ta muốn chỉ ra cỡ $n$ của mẫu.

::: definition def:pest-bias (Độ chệch và ước lượng không chệch)
Cho $T$ là một ước lượng của $g(\theta)$ với $E_\theta |T| < \infty$ với mỗi $\theta$. **Độ chệch của ước lượng** $T$ là hàm
$$ b_T(\theta) = E_\theta T - g(\theta) , \qquad \theta \in \Theta . $$
Ước lượng là một **ước lượng không chệch** khi $b_T(\theta) = 0$ với mọi $\theta \in \Theta$.
:::

Chữ “với mọi $\theta$” là quan trọng. Hằng số $T = 7$ có độ chệch $7 - \theta$, bằng 0 khi $\theta = 7$. Nó không phải là không chệch, vì điều kiện phải đúng tại giá trị thật chưa biết, dù giá trị đó là gì.

::: example ex:pest-mean-variance-bias
Cho $X_1, \dots, X_n$ là một mẫu từ một phân phối bất kỳ với kỳ vọng $\mu$ và phương sai $\sigma^2$. [[sample-mean|Trung bình mẫu]] $\bar X_n$ có $E \bar X_n = \mu$ theo @thm:linearity-expectation, nên nó là một ước lượng không chệch của $\mu$. Phương sai của nó là $\frac{\sigma^2}{n}$ theo @thm:variance-of-sum.

Với phương sai, đặt $W = \sum_{i=1}^n (X_i - \bar X_n)^2 = \sum_{i=1}^n X_i^2 - n \bar X_n^2$. Với $E X_i^2 = \sigma^2 + \mu^2$ và $E \bar X_n^2 = \frac{\sigma^2}{n} + \mu^2$ (@prop:variance-formula),
$$ E W = n(\sigma^2 + \mu^2) - n \Big( \frac{\sigma^2}{n} + \mu^2 \Big) = (n - 1) \sigma^2 . $$
Vậy [[sample-variance|phương sai mẫu]] $S_n^2 = \frac{W}{n-1}$ của Chương 1 (@def:desc-sample-variance) không chệch cho $\sigma^2$. Phương sai có số chia $n$, $\hat\sigma_n^2 = \frac{W}{n}$, có kỳ vọng $\frac{n-1}{n} \sigma^2$ và độ chệch $-\frac{\sigma^2}{n}$. Trung bình mà nói, nó quá nhỏ. Lý do là các độ lệch được lấy so với $\bar X_n$, vốn nằm gần dữ liệu hơn $\mu$.
:::

::: example ex:pest-uniform-max-bias
Trong mô hình đều trên $(0, \theta)$, quan sát lớn nhất $M_n = \max_i X_i$ không bao giờ vượt quá $\theta$. Vậy $M_n < \theta$ với xác suất 1, và $E_\theta M_n < \theta$: ước lượng $M_n$ bị chệch. Hàm phân phối của nó là $P_\theta(M_n \le m) = P_\theta(X_1 \le m)^n = (m/\theta)^n$ với $0 \le m \le \theta$, nên $M_n$ có hàm mật độ $\frac{n m^{n-1}}{\theta^n}$ và
$$ E_\theta M_n = \int_0^\theta m \, \frac{n m^{n-1}}{\theta^n} \, dm = \frac{n}{n+1} \theta . $$
Do đó $\frac{n+1}{n} M_n$ không chệch.
:::

::: pitfall pit:pest-bias-not-invariant (Không chệch cho $\sigma^2$ không có nghĩa là không chệch cho $\sigma$)
Nếu $T$ không chệch cho $\theta$ thì nói chung $h(T)$ không không chệch cho $h(\theta)$. Độ lệch chuẩn mẫu $S_n = \sqrt{S_n^2}$ bị chệch cho $\sigma$. Hàm căn bậc hai là hàm lõm, nên bất đẳng thức Jensen (@thm:jensen) cho $E S_n \le \sqrt{E S_n^2} = \sigma$, với dấu bằng chỉ khi $S_n$ là hằng số. Với một mẫu chuẩn cỡ 2, $S_2 = |X_1 - X_2| / \sqrt 2$, và $E S_2 = \frac{2\sigma}{\sqrt{2\pi}} \approx 0.80\,\sigma$.
:::

## Sai số bình phương trung bình

Độ chệch đo sai số tính trung bình, nhưng một sai số trung bình nhỏ có thể che giấu những sai số lớn theo cả hai hướng. Ta cần một cách đo tính đến cả hai.

::: definition def:pest-mse (Sai số bình phương trung bình)
**Sai số bình phương trung bình** của một ước lượng $T$ của $g(\theta)$ là hàm
$$ \operatorname{MSE}_T(\theta) = E_\theta \big( T - g(\theta) \big)^2 , \qquad \theta \in \Theta . $$
:::

Căn bậc hai của phương sai của $T$ là [[standard-error|sai số chuẩn]] của $T$. Định lý tiếp theo tách sai số bình phương trung bình thành một phần từ độ chệch và một phần từ phương sai.

::: theorem thm:pest-bias-variance (Độ chệch và phương sai)
Nếu $E_\theta T^2 < \infty$ thì
$$ \operatorname{MSE}_T(\theta) = \operatorname{Var}_\theta T + b_T(\theta)^2 . $$
:::

::: proof
Cố định $\theta$ và đặt $m = E_\theta T$. Khi đó $T - g(\theta) = (T - m) + b_T(\theta)$, trong đó $b_T(\theta) = m - g(\theta)$ là một số. Bình phương và lấy kỳ vọng:
$$ E_\theta (T - g(\theta))^2 = E_\theta (T - m)^2 + 2 b_T(\theta) \, E_\theta (T - m) + b_T(\theta)^2 . $$
Số hạng ở giữa bằng 0, vì $E_\theta(T - m) = 0$. Số hạng đầu tiên là $\operatorname{Var}_\theta T$ (@def:variance).
:::

Vậy một ước lượng có thể thất bại theo hai cách. Các giá trị của nó có thể có tâm nằm lệch khỏi mục tiêu, hoặc chúng có thể phân tán rộng quanh tâm của chúng. @fig:pest-bias-variance biểu diễn bốn trường hợp. Với một ước lượng không chệch, sai số bình phương trung bình chính là phương sai.

::: figure fig:pest-bias-variance {fig=p2-pest-bias-variance width=1}
Bốn hàm mật độ mẫu của một ước lượng của $\theta = 0$, mỗi hàm là chuẩn với độ chệch $b$ và độ lệch chuẩn $s$. Sai số bình phương trung bình $s^2 + b^2$ là 0.09 với $b = 0$, $s = 0.3$; 0.73 với $b = 0.8$, $s = 0.3$; 0.64 với $b = 0$, $s = 0.8$; và 1.28 với $b = 0.8$, $s = 0.8$.
:::

## Độ chệch đối đầu phương sai: ước lượng phương sai của phân phối chuẩn

Với một mẫu chuẩn, phân phối của $W = \sum_i (X_i - \bar X_n)^2$ đã biết. Chương 2 chứng minh rằng $W / \sigma^2$ có phân phối khi bình phương với $n - 1$ bậc tự do. Đây là phân phối gamma với hình dạng $\frac{n-1}{2}$ và tốc độ $\frac12$, nên $E W = (n - 1)\sigma^2$ và $\operatorname{Var} W = 2(n - 1)\sigma^4$ theo @thm:gamma-mean-variance.

::: proposition prop:pest-s2-mse (Các ước lượng của phương sai của phân phối chuẩn)
Cho $X_1, \dots, X_n$ là một mẫu chuẩn với $n \ge 2$, và với $d > 0$ đặt $V_d = W / d$. Khi đó
$$ \operatorname{MSE}_{V_d}(\sigma^2) = \frac{2(n - 1) + (n - 1 - d)^2}{d^2} \, \sigma^4 . $$
Đặc biệt $S_n^2 = V_{n-1}$ có sai số bình phương trung bình $\frac{2\sigma^4}{n-1}$, và $\hat\sigma_n^2 = V_n$ có $\frac{2n - 1}{n^2} \sigma^4$, nhỏ hơn. Trong mọi $V_d$, sai số bình phương trung bình nhỏ nhất là $\frac{2\sigma^4}{n+1}$, tại $d = n + 1$.
:::

::: proof
$V_d$ có phương sai $\frac{2(n-1)\sigma^4}{d^2}$ và độ chệch $\frac{(n-1)\sigma^2}{d} - \sigma^2 = \frac{(n - 1 - d)\sigma^2}{d}$. Cộng phương sai với bình phương độ chệch (@thm:pest-bias-variance). Để tìm giá trị nhỏ nhất, đặt $u = \frac1d$. Sai số bình phương trung bình chia cho $\sigma^4$ là
$$ 2(n - 1)u^2 + \big( (n - 1)u - 1 \big)^2 = (n^2 - 1) u^2 - 2(n - 1) u + 1 , $$
một tam thức bậc hai theo $u$ với giá trị nhỏ nhất tại $u = \frac{n-1}{n^2 - 1} = \frac{1}{n+1}$. Giá trị của nó tại đó là $1 - \frac{n-1}{n+1} = \frac{2}{n+1}$. Cuối cùng $\frac{2n-1}{n^2} < \frac{2}{n-1}$, vì $(2n - 1)(n - 1) = 2n^2 - 3n + 1 < 2n^2$.
:::

Với $n = 5$ và $\sigma^2 = 4$, phương sai mẫu có sai số bình phương trung bình $\frac{2 \cdot 16}{4} = 8$, và $\hat\sigma_5^2$ có $\frac{9 \cdot 16}{25} = 5.76$. Ước lượng bị chệch tốt hơn khoảng 28 phần trăm. Nó chịu nhận một chút độ chệch, và đổi lại phương sai của nó giảm theo hệ số $\big(\frac{n-1}{n}\big)^2$. @fig:pest-s2-mse biểu diễn ba sai số với $n$ từ 2 đến 20. Các chênh lệch lớn với các mẫu nhỏ và biến mất khi $n$ tăng.

::: figure fig:pest-s2-mse {fig=p2-pest-s2-mse width=0.75}
Sai số bình phương trung bình của $W/(n-1)$, $W/n$ và $W/(n+1)$ như các ước lượng của $\sigma^2 = 1$ với các mẫu chuẩn cỡ $n = 2, \dots, 20$. Số chia $n + 1$ là tốt nhất trong ba với mỗi $n$, và số chia không chệch $n - 1$ là tệ nhất.
:::

::: pitfall pit:pest-unbiased-not-best (Không chệch không có nghĩa là tốt nhất)
Tính không chệch là một tính chất trong số nhiều tính chất, và nó có thể tốn nhiều hơn những gì nó mang lại, như với $S_n^2$ ở trên. Trong một số mô hình, ước lượng không chệch duy nhất là vô lý. Cho $X$ là một quan sát Poisson, và giả sử ta muốn $g(\lambda) = e^{-2\lambda}$. Nếu $E_\lambda t(X) = e^{-2\lambda}$ với mọi $\lambda > 0$ thì $\sum_k t(k) \frac{\lambda^k}{k!} = e^{-\lambda}$, và chuỗi của $e^{-\lambda}$ buộc $t(k) = (-1)^k$. Ước lượng này chỉ nhận các giá trị 1 và $-1$, và nó đoán một xác suất nằm giữa 0 và 1 bằng số $-1$ mỗi khi $X$ lẻ.
:::

## Bài toán số sê-ri

Ta quay lại với các máy của Sara. Trong mô hình số sê-ri, $n$ số được rút không hoàn lại từ $1, \dots, N$. Cho $M$ là số lớn nhất nhìn thấy và $\bar X$ là trung bình của các số.

::: proposition prop:pest-uniform-max (Các ước lượng từ giá trị lớn nhất)
1. Trong mô hình đều trên $(0, \theta)$, ước lượng $\frac{n+1}{n} M_n$ không chệch với sai số bình phương trung bình $\frac{\theta^2}{n(n+2)}$, và $2 \bar X_n$ không chệch với sai số bình phương trung bình $\frac{\theta^2}{3n}$.
2. Trong mô hình số sê-ri, $(1 + \frac1n) M - 1$ và $2 \bar X - 1$ là các ước lượng không chệch của $N$, với các phương sai
$$ \frac{(N - n)(N + 1)}{n(n + 2)} \qquad \text{và} \qquad \frac{(N - n)(N + 1)}{3n} . $$
:::

::: proof
1. Hàm mật độ của $M_n$ trong @ex:pest-uniform-max-bias cho $E_\theta M_n^2 = \frac{n}{n+2} \theta^2$, nên
$$ \operatorname{Var}_\theta \Big( \frac{n+1}{n} M_n \Big) = \frac{(n+1)^2}{n^2} \cdot \frac{n \theta^2}{n+2} - \theta^2 = \frac{(n+1)^2 - n(n+2)}{n(n+2)} \, \theta^2 = \frac{\theta^2}{n(n+2)} . $$
Phân phối đều trên $(0, \theta)$ có kỳ vọng $\frac\theta2$ và phương sai $\frac{\theta^2}{12}$ (@prop:cl-uniform-facts), nên $2\bar X_n$ có kỳ vọng $\theta$ và phương sai $\frac{4}{n} \cdot \frac{\theta^2}{12} = \frac{\theta^2}{3n}$.

2. Biến cố $\{M = m\}$ nghĩa là $m$ được rút và $n - 1$ số còn lại đến từ $1, \dots, m - 1$, nên $P_N(M = m) = \binom{m-1}{n-1} / \binom{N}{n}$ với $n \le m \le N$. Vì $m \binom{m-1}{n-1} = n \binom{m}{n}$, và tổng của $\binom{m}{n}$ theo $m = n, \dots, N$ bằng $\binom{N+1}{n+1}$ theo quy tắc gậy khúc côn cầu của tam giác Pascal,
$$ E_N M = \frac{n}{\binom Nn} \sum_{m=n}^N \binom mn = \frac{n \binom{N+1}{n+1}}{\binom Nn} = \frac{n(N+1)}{n+1} . $$
Vậy $(1 + \frac1n) M - 1 = \frac{n+1}{n} M - 1$ có kỳ vọng $N$. Theo cùng cách đó, $m(m+1)\binom{m-1}{n-1} = n(n+1)\binom{m+1}{n+1}$ cho $E_N M(M+1) = \frac{n(N+1)(N+2)}{n+2}$, và phương sai suy ra sau một ít tính toán đại số (@exr:pest-uniform-multiple). Với trung bình, mỗi số có phân phối đều trên $1, \dots, N$, với kỳ vọng $\frac{N+1}{2}$ và phương sai $\frac{N^2 - 1}{12}$. Các lần rút không độc lập, nhưng mỗi cặp có cùng một hiệp phương sai $c$. Nếu ta rút cả $N$ số, tổng của chúng sẽ là hằng số $\frac{N(N+1)}{2}$, nên $0 = N \frac{N^2 - 1}{12} + N(N - 1)c$ và $c = -\frac{N+1}{12}$. Với $n$ lần rút, @thm:variance-of-sum khi đó cho $\operatorname{Var}(n \bar X) = n \frac{N^2 - 1}{12} + n(n - 1)c = \frac{n(N + 1)(N - n)}{12}$, như trong phân phối siêu bội (@prop:dl-hypergeometric-mean-variance). Vậy $\operatorname{Var}(2\bar X) = \frac{4}{n^2} \cdot \frac{n(N + 1)(N - n)}{12} = \frac{(N - n)(N + 1)}{3n}$.
:::

Cả hai ước lượng đều không chệch, nhưng với $n \ge 2$, ước lượng từ giá trị lớn nhất có phương sai nhỏ hơn, vì $n(n + 2) > 3n$. Với $N = 100$ và $n = 5$, các phương sai là $274.1$ và $639.7$: các sai số chuẩn khoảng 17 và 25 cái máy. @fig:pest-serial-numbers biểu diễn hai phân phối mẫu chính xác. Ước lượng từ giá trị lớn nhất không bao giờ lớn hơn $\frac65 \cdot 100 - 1 = 119$, và phần lớn khối lượng xác suất của nó nằm gần 100. Giá trị ước lượng của Sara từ giá trị lớn nhất, 103.4, là giá trị tốt hơn.

::: figure fig:pest-serial-numbers {fig=p2-pest-serial-numbers width=1}
Các phân phối mẫu chính xác của hai ước lượng không chệch của $N = 100$ từ $n = 5$ số sê-ri, dưới dạng biểu đồ tần số ghép nhóm với độ rộng khoảng chia 10. Ước lượng $\frac65 M - 1$ (màu) có một cạnh sắc tại 119 và sai số chuẩn 16.6. Ước lượng $2\bar X - 1$ (xám) rộng hơn, với sai số chuẩn 25.3.
:::

## Đo một ước lượng bằng mô phỏng

Với phần lớn các ước lượng, phân phối mẫu không có công thức. Khi đó ta mô phỏng. Ta rút nhiều mẫu từ $P_\theta$ với một $\theta$ cố định, tính giá trị ước lượng trên mỗi mẫu, và so sánh các giá trị ước lượng với $g(\theta)$. Luật số lớn (@thm:strong-law) làm cho các trung bình hội tụ về độ chệch và sai số bình phương trung bình.

::: algorithm alg:pest-mse (Độ chệch và sai số bình phương trung bình bằng Monte Carlo)
Đầu vào: một bộ lấy mẫu của $P_\theta$, một ước lượng $t$, cỡ mẫu $n$, số lần lặp $R$ và giá trị thật $g(\theta)$. Đầu ra: các ước lượng của độ chệch và của sai số bình phương trung bình, cùng với sai số chuẩn của chúng.

1. Với $k = 1, \dots, R$, rút một mẫu $x^{(k)}$ cỡ $n$ từ $P_\theta$, và đặt $e_k = t(x^{(k)})$ và $q_k = (e_k - g(\theta))^2$.
2. Tính trung bình $\bar e$ và phương sai mẫu $v_e$ của $e_1, \dots, e_R$, và trung bình $\bar q$ và phương sai mẫu $v_q$ của $q_1, \dots, q_R$.
3. Trả về độ chệch $\bar e - g(\theta)$ với sai số chuẩn $\sqrt{v_e / R}$, và sai số bình phương trung bình $\bar q$ với sai số chuẩn $\sqrt{v_q / R}$.
:::

Gói `examples/P2/estimate` làm việc này trong Go. Một bộ lấy mẫu và một ước lượng là các hàm, và `MonteCarlo` trả về bản tóm tắt.

```go file=examples/P2/estimate/estimate.go region=mse
e := make([]float64, reps)  // the estimates
sq := make([]float64, reps) // the squared errors
for k := range reps {
    e[k] = est(sample(rng, n))
    sq[k] = (e[k] - theta) * (e[k] - theta)
}
m, v := MeanVar(e)
mse, vsq := MeanVar(sq)
r := float64(reps)
return Result{Mean: m, Bias: m - theta, BiasSE: math.Sqrt(v / r), Var: v,
    MSE: mse, MSESE: math.Sqrt(vsq / r)}
```

Các sai số chuẩn đến từ định lý giới hạn trung tâm (@thm:clt) áp dụng cho $R$ giá trị ước lượng độc lập. Với $R = 200000$ mẫu chuẩn cỡ 5 với $\sigma^2 = 4$, chương trình cho sai số bình phương trung bình $7.88 \pm 0.04$ với $S_5^2$ và $5.70 \pm 0.02$ với $\hat\sigma_5^2$, trong đó $\pm$ đánh dấu một sai số chuẩn. Các giá trị chính xác là 8 và 5.76. Cả hai kết quả đều thấp khoảng 3 sai số chuẩn, và chúng dịch chuyển cùng nhau vì cả hai lần chạy dùng cùng các mẫu. Với các ước lượng số sê-ri `SerialMax` và `SerialMean` với $N = 100$ và $n = 5$, mô phỏng cho các phương sai 274.7 và 643.4, gần các giá trị chính xác 274.1 và 639.7. Các bài kiểm thử của gói cũng kiểm tra chính xác cả hai ước lượng, bằng một trung bình trên tất cả $\binom{12}{3} = 220$ mẫu gồm 3 số trong 12 số.

::: check chk:pest-estimators
1. Cho $X_1, X_2$ là một mẫu với kỳ vọng $\mu$. $\frac{X_1 + 3X_2}{4}$ có không chệch cho $\mu$ không? Nó hay $\bar X_2$ có phương sai nhỏ hơn?
2. Một ước lượng có độ chệch 0.2 và sai số chuẩn 0.3. Tìm sai số bình phương trung bình của nó.
3. Sara thấy các số sê-ri 23, 9, 41. Tính cả hai giá trị ước lượng không chệch của $N$.
:::
