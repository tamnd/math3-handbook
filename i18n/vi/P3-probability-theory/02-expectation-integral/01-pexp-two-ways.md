---
title: Hai cách tính một kỳ vọng
source: content/P3-probability-theory/02-expectation-integral/01-pexp-two-ways.md
source_hash: "69c87f79"
translator: agent
reviewed_by: ""
---

Một kỳ vọng có thể được tính ở hai nơi: trên không gian mẫu, nơi biến ngẫu nhiên là một hàm, hoặc trên đường thẳng, nơi nó có một phân phối. Mục này tính một kỳ vọng theo cả hai cách và chứng minh rằng hai cách luôn cho cùng một kết quả.

::: example ex:pexp-two-ways (Kỳ vọng của bình phương một biến có phân phối mũ)
Lấy không gian mẫu $\Omega = (0, 1)$ với độ đo Lebesgue, và $X(\omega) = -\log(1 - \omega)$. Theo phép biến đổi phân vị của Chương 1, $X$ có phân phối mũ với kỳ vọng $1$. Trên không gian mẫu, $\mathbb{E}[X^2]$ là diện tích dưới đồ thị của $\omega \mapsto X(\omega)^2$. Theo phân phối, nó là diện tích dưới đồ thị của $x \mapsto x^2 e^{-x}$ trên $[0, \infty)$. @fig:pexp-two-ways cho thấy hai diện tích này.

Công thức trung điểm với $n$ ô cho các giá trị sau:

| $n$ | trên $\Omega$ | theo phân phối, trên $[0, 40]$ |
| --- | --- | --- |
| $100$ | $1.952938$ | $2.000184$ |
| $1000$ | $1.993698$ | $2.000000$ |
| $100\,000$ | $1.999905$ | $2.000000$ |

Cả hai đều tiến tới $2$, và tích phân từng phần hai lần cho $\int_0^\infty x^2 e^{-x} \, dx = 2$. Một mô phỏng với hạt giống $1$ và $200\,000$ lần rút cho trung bình mẫu $2.0009$ của $X^2$, với sai số chuẩn $0.0100$.
:::

::: figure fig:pexp-two-ways {fig=p3-pexp-two-ways width=1.0 panels=2}
Kỳ vọng $\mathbb{E}[X^2] = 2$ của một biến có phân phối mũ xem như hai diện tích. (a) Trên không gian mẫu $(0, 1)$, diện tích dưới đồ thị của $X(\omega)^2$ với $X(\omega) = -\log(1 - \omega)$; đồ thị bị cắt ở độ cao $6$, và phần phía trên chỗ cắt, gần $\omega = 1$, cũng được tính. (b) Theo phân phối, diện tích dưới đồ thị của $x^2 e^{-x}$.
:::

Quy tắc trên $\Omega$ hội tụ chậm hơn, vì $X(\omega)^2$ không bị chặn gần $\omega = 1$ và các ô cuối cùng bỏ sót một phần diện tích. Dưới đây là hai tổng đó viết bằng Go.

```go file=examples/P3/integrability/integrability.go region=omega
s := 0.0
for i := range n {
    w := (float64(i) + 0.5) / float64(n) // the midpoint of the cell i
    s += g(q(w))
}
return s / float64(n)
```

```go file=examples/P3/integrability/integrability.go region=law
h := b / float64(n)
s := 0.0
for i := range n {
    x := (float64(i) + 0.5) * h
    s += g(x) * f(x) * h
}
return s
```

## Kỳ vọng là một tích phân

Trong P1, kỳ vọng của một biến ngẫu nhiên được xây dựng qua ba bước: cho các biến rời rạc, cho các biến có mật độ, và trong trường hợp tổng quát (@def:expectation-general). Với N6, ba bước này trở thành một. Một biến ngẫu nhiên $X$ trên $(\Omega, \mathcal{F}, \mathbb{P})$ là một hàm đo được, và [[expectation|kỳ vọng]] của nó là tích phân của nó theo xác suất,
$$ \mathbb{E}[X] = \int_\Omega X \, d\mathbb{P} . $$ {#eq:pexp-expectation}
Với $X \ge 0$, tích phân được định nghĩa như trong N6, Chương 5, là cận trên đúng của tích phân các hàm đơn giản nằm dưới $X$, và nó có thể bằng $+\infty$. Một biến ngẫu nhiên $X$ là khả tích khi $\mathbb{E}|X| < \infty$, và khi đó $\mathbb{E}[X] = \mathbb{E}[X^+] - \mathbb{E}[X^-]$. Vì vậy tính tuyến tính, tính đơn điệu và các định lý hội tụ của N6 đúng ngay cho kỳ vọng. P1, @thm:exp-general-agrees đã chứng tỏ rằng định nghĩa tổng quát khớp với hai trường hợp đặc biệt.

Định lý tiếp theo chuyển một kỳ vọng từ không gian mẫu sang phân phối. Đó là dạng tổng quát của luật của nhà thống kê vô thức trong P1 (@thm:lotus).

::: theorem thm:pexp-change-variables (Đổi biến)
Cho $X$ là một phần tử ngẫu nhiên của một không gian đo được $(E, \mathcal{E})$ với phân phối $\mu_X$, và cho $g \colon E \to \mathbb{R}$ là hàm đo được.

1. Nếu $g \ge 0$ thì $\mathbb{E}[g(X)] = \int_E g \, d\mu_X$, trong đó cả hai vế có thể bằng $+\infty$.
2. Biến $g(X)$ khả tích khi và chỉ khi $g$ khả tích theo $\mu_X$, và khi đó $\mathbb{E}[g(X)] = \int_E g \, d\mu_X$.
:::

Chứng minh dùng một khuôn mẫu sẽ còn trở lại nhiều lần trong cuốn sách này. Ta chứng minh khẳng định cho các hàm chỉ thị, rồi cho các hàm đơn giản nhờ tính tuyến tính, rồi cho các hàm không âm nhờ hội tụ đơn điệu, và cuối cùng cho các hàm khả tích bằng cách lấy phần dương và phần âm. Khuôn mẫu này là quy trình chuẩn.

::: proof
Cho $g = \mathbf{1}_B$ với một tập $B \in \mathcal{E}$. Khi đó $g(X) = \mathbf{1}\{X \in B\}$, nên $\mathbb{E}[g(X)] = \mathbb{P}(X \in B) = \mu_X(B) = \int_E \mathbf{1}_B \, d\mu_X$. Cả hai vế đều tuyến tính theo $g$, nên công thức đúng với mỗi hàm đơn giản $g = \sum_i a_i \mathbf{1}_{B_i}$ với $a_i \ge 0$.

Cho $g \ge 0$ là hàm đo được. Theo N6, @thm:mfn-simple-approx, có các hàm đơn giản $0 \le g_k \uparrow g$. Khi đó $g_k(X) \uparrow g(X)$ tại mỗi điểm của $\Omega$. Theo định lý hội tụ đơn điệu (N6, @thm:mct-monotone), dùng một lần trên $\Omega$ và một lần trên $E$,
$$ \mathbb{E}[g(X)] = \lim_k \mathbb{E}[g_k(X)] = \lim_k \int_E g_k \, d\mu_X = \int_E g \, d\mu_X . $$
Điều này chứng minh phần 1. Với phần 2, áp dụng phần 1 cho $|g|$: $\mathbb{E}|g(X)| = \int_E |g| \, d\mu_X$, nên một vế hữu hạn đúng khi vế kia hữu hạn. Sau đó áp dụng phần 1 cho $g^+$ và cho $g^-$, rồi trừ cho nhau.
:::

Từ đây suy ra hai điều. Thứ nhất, một kỳ vọng chỉ phụ thuộc vào phân phối: nếu $X$ và $Y$ có cùng phân phối thì $\mathbb{E}[g(X)] = \mathbb{E}[g(Y)]$ với mỗi $g \ge 0$, kể cả khi $X$ và $Y$ sống trên các không gian khác nhau. Thứ hai, các công thức của P1 xuất hiện trở lại. Nếu $\mu_X$ có một [[density|mật độ]] $f$ thì $\int g \, d\mu_X = \int g f \, dx$, theo cùng quy trình đó áp dụng cho độ đo $f \, dx$ (@exr:pexp-density-machine). Nếu $\mu_X$ rời rạc thì tích phân là một tổng trên các nguyên tử.

Định lý cũng đúng cho các vectơ ngẫu nhiên. Nếu $(X, Y)$ có phân phối đồng thời $\mu_{(X, Y)}$ trên $\mathbb{R}^2$ thì $\mathbb{E}[XY] = \int xy \, \mu_{(X, Y)}(dx, dy)$. Khi $X$ và $Y$ độc lập, phân phối đồng thời là một độ đo tích, và định lý Tonelli tách tích phân ra. Đó là cách Chương 3 chứng minh $\mathbb{E}[XY] = \mathbb{E}[X] \, \mathbb{E}[Y]$ trong trường hợp tổng quát.

::: pitfall pit:pexp-symmetric-not-integrable (Một phân phối đối xứng không nhất thiết có kỳ vọng)
Phân phối Cauchy có hàm mật độ $\frac{1}{\pi (1 + x^2)}$, đối xứng qua $0$. Ta dễ muốn nói rằng kỳ vọng của nó bằng $0$, và quả thật $\int_{-n}^{n} x \, \frac{dx}{\pi (1 + x^2)} = 0$ với mỗi $n$. Nhưng $\mathbb{E}|X| = \int \frac{|x| \, dx}{\pi (1 + x^2)} = \infty$, nên $X$ không khả tích và $\mathbb{E}[X]$ không được xác định. Tích phân của N6 không lấy giới hạn đối xứng. Một mẫu Cauchy cho thấy hiệu ứng này: trung bình chạy của nó không ổn định, như P1, Chương 10 đã chỉ ra.
:::

::: check chk:pexp-two-ways
1. Cho $U$ có phân phối đều trên $(0, 1)$. Tính $\mathbb{E}[U^2]$ như một tích phân trên $\Omega = (0, 1)$ với $X(\omega) = \omega$, và như một tích phân theo phân phối của $V = U^2$, có hàm mật độ $\frac{1}{2\sqrt{v}}$ trên $(0, 1)$.
2. Trong chứng minh của @thm:pexp-change-variables, bước nào cần định lý hội tụ đơn điệu, và vì sao các hàm đơn giản được lấy không âm?
3. Với một biến Cauchy $X$, $X^2$ có khả tích không?
:::
