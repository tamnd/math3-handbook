---
title: Kiểm định cho dữ liệu chuẩn
source: content/P2-statistics/06-hypothesis-tests/05-hyt-t-tests.md
source_hash: "6a70b839"
translator: agent
reviewed_by: ""
---

Kiểm định z cần độ lệch chuẩn $\sigma$, đại lượng hiếm khi đã biết. Thống kê của Student thay $\sigma$ bằng $S_n$ và trả giá bằng một phân phối $t$ thay cho phân phối chuẩn. Mỗi đại lượng trục của Chương 5 cho một kiểm định theo cùng cách: cố định tham số tại giá trị của nó dưới $H_0$, và đại lượng trục trở thành một thống kê có phân phối đã biết.

## Một mẫu

::: proposition prop:hyt-t-test (Kiểm định t một mẫu)
Cho $X_1, \ldots, X_n$ là một [[iid-sample|mẫu độc lập cùng phân phối]] từ $\mathcal N(\mu, \sigma^2)$ với $n \ge 2$, và đặt
$$ T = \frac{\sqrt n (\bar X_n - \mu_0)}{S_n} . $$
Kiểm định bác bỏ $H_0 : \mu = \mu_0$ khi $|T| > t_{n-1, \alpha/2}$ có kích thước $\alpha$, với mọi $\sigma$. Kiểm định của $H_0 : \mu \le \mu_0$ bác bỏ khi $T > t_{n-1, \alpha}$ cũng vậy.
:::

::: proof
Khi $\mu = \mu_0$, $T$ có phân phối $t(n-1)$ với mọi $\sigma$ (@cor:sdist-t-normal-sample), nên $P(|T| > t_{n-1, \alpha/2}) = \alpha$. Với kiểm định một phía và $\mu < \mu_0$, viết $T = T_0 + \frac{\sqrt n (\mu - \mu_0)}{S_n}$, trong đó $T_0 = \frac{\sqrt n (\bar X_n - \mu)}{S_n}$ có phân phối $t(n-1)$. Số hạng thứ hai âm, nên $P_\mu(T > t_{n-1,\alpha}) \le P(T_0 > t_{n-1,\alpha}) = \alpha$, với dấu bằng tại $\mu = \mu_0$.
:::

::: lean prop:hyt-t-test
:::

Đây là **kiểm định t**. Giá trị p của nó cho kiểm định hai phía là $2 P(t(n-1) \ge |t|)$, với giá trị quan sát $t$. Hàm `OneSampleT` của `examples/P2/hypothesis` trả về $t$, số bậc tự do và giá trị p này.

::: example ex:hyt-sleep-t (Dữ liệu giấc ngủ)
Mười hiệu số của dữ liệu giấc ngủ (@ex:desc-sleep-pairs) là
$$ 1.2, \; 2.4, \; 1.3, \; 1.3, \; 0.0, \; 1.0, \; 1.8, \; 0.8, \; 4.6, \; 1.4 , $$
với $\bar d = 1.58$ và $s = 1.230$. Một thiết kế ghép cặp cho một mẫu các hiệu số, và kiểm định t của $\mu = 0$ áp dụng cho mẫu đó (@prop:cint-paired):
$$ t = \frac{\sqrt{10} \cdot 1.58}{1.230} = 4.062 , $$
với 9 bậc tự do. Giá trị p hai phía là $2 P(t(9) \ge 4.062) = 0.0028$, và giá trị p một phía là 0.0014. Cả hai mức 0.05 và 0.01 đều bác bỏ: thuốc thứ hai làm tăng giấc ngủ.
:::

Hàm `PairedT` nhận hai cột, lập các hiệu số và gọi `OneSampleT`. Nó trả về $t = 4.0621$ và $p = 0.0028$ trên dữ liệu giấc ngủ.

## Hai mẫu

::: proposition prop:hyt-two-sample (Kiểm định t hai mẫu)
Cho $X_1, \ldots, X_m$ và $Y_1, \ldots, Y_n$ là các mẫu độc lập từ $\mathcal N(\mu_1, \sigma^2)$ và $\mathcal N(\mu_2, \sigma^2)$, với $m, n \ge 2$, và cho $S_p^2$ là [[pooled-variance|phương sai gộp]]. Dưới $H_0 : \mu_1 = \mu_2$, thống kê
$$ T = \frac{\bar X - \bar Y}{S_p \sqrt{\frac1m + \frac1n}} $$
có phân phối $t(m+n-2)$. Kiểm định bác bỏ khi $|T| > t_{m+n-2, \alpha/2}$ có kích thước $\alpha$.
:::

::: proof
Chứng minh của @thm:cint-two-sample-t cho thấy $\frac{\bar X - \bar Y - (\mu_1 - \mu_2)}{S_p \sqrt{1/m + 1/n}}$ có phân phối $t(m+n-2)$ với mọi $\mu_1$, $\mu_2$ và $\sigma$. Dưới $H_0$, số hạng $\mu_1 - \mu_2$ bằng 0.
:::

::: lean prop:hyt-two-sample
:::

Đây là **kiểm định t hai mẫu**. Với các cục pin của Ana (@ex:cint-batteries), các trung bình là 19.825 và 17.580 giờ, và $s_p^2 = \frac{7 \cdot 3.945 + 9 \cdot 1.753}{16} = 2.712$. Vậy
$$ t = \frac{2.245}{\sqrt{2.712 \cdot (\frac18 + \frac1{10})}} = 2.874 , $$
với 16 bậc tự do và giá trị p 0.0110. Nhãn hiệu A bền hơn, ở mức 0.05.

Kiểm định gộp giả thiết các phương sai bằng nhau. **Kiểm định Welch** bỏ giả thiết đó và dùng thống kê
$$ T_W = \frac{\bar X - \bar Y}{\sqrt{\frac{S_1^2}{m} + \frac{S_2^2}{n}}} , $$
với phân phối xấp xỉ $t_\nu$ của @prop:cint-welch dưới $H_0$. Với các cục pin, $t_W = 2.746$ và $\nu = 11.71$, nên giá trị p là 0.0181. Nó lớn hơn giá trị p của kiểm định gộp, vì ở đây kiểm định Welch dùng ít bậc tự do hơn và một sai số chuẩn lớn hơn. Các hàm `TwoSampleT` và `Welch` tính cả hai kiểm định.

## Hai phương sai

Để so sánh $\sigma_1^2$ và $\sigma_2^2$, dùng $F = \frac{S_1^2}{S_2^2}$. Dưới $H_0 : \sigma_1 = \sigma_2$, nó có phân phối $F_{m-1, n-1}$ (@def:sdist-f), vì $\frac{(m-1) S_1^2}{\sigma^2}$ và $\frac{(n-1) S_2^2}{\sigma^2}$ là các biến khi bình phương độc lập (@thm:sdist-normal-sample). Kiểm định F hai phía bác bỏ khi $F > F_{m-1,n-1,\alpha/2}$ hoặc $F < F_{m-1,n-1,1-\alpha/2}$. Với các cục pin, $F = \frac{3.945}{1.753} = 2.251$ với $(7, 9)$ bậc tự do. Các giới hạn là 0.207 và 4.197, và giá trị p hai phía là 0.256: dữ liệu không cho thấy một sự khác biệt về phương sai.

Điều đó không chứng minh các phương sai bằng nhau (@pit:hyt-accept), và kiểm định F nhạy cảm với tính chuẩn của dữ liệu. Nhiều nhà thống kê dùng kiểm định Welch ngay từ đầu.

## Lực của kiểm định t

Khi $\mu \ne \mu_0$, thống kê $T$ không còn có phân phối $t$. Viết $d = \frac{\mu - \mu_0}{\sigma}$, $\delta = \sqrt n\, d$ và $k = n - 1$. Khi đó
$$ T = \frac{\sqrt n (\bar X_n - \mu_0) / \sigma}{S_n / \sigma} = \frac{Z + \delta}{\sqrt{V / k}} , $$
với $Z \sim \mathcal N(0, 1)$ và $V = \frac{k S_n^2}{\sigma^2} \sim \chi^2(k)$ độc lập. Phân phối của $T$ là phân phối $t$ không trung tâm với $k$ bậc tự do và tham số không trung tâm $\delta$. Lực của kiểm định hai phía phụ thuộc vào $\mu$, $\sigma$ và $n$ chỉ qua $d$ và $n$. Với $V = v$ cho trước, nó là $P(|Z + \delta| > c \sqrt{v / k})$ với $c = t_{k, \alpha/2}$, và lực là trung bình của đại lượng này theo phân phối của $V$. Hàm `TPower` của `examples/P2/hypothesis` tính tích phân này bằng công thức Simpson.

Hàm `TPowerSim` kiểm tra nó bằng mô phỏng, và với 20,000 lần chạy cùng một hạt giống cố định, hai kết quả khớp nhau trong phạm vi 0.01. Bảng và @fig:hyt-t-power cho lực tại $\alpha = 0.05$.

| $n$ | $d = 0.5$ | $d = 1$ |
|---|---|---|
| 5 | 0.141 | 0.401 |
| 10 | 0.293 | 0.803 |
| 20 | 0.565 | 0.989 |
| 40 | 0.869 | 1.000 |

::: figure fig:hyt-t-power {fig=p2-hyt-t-power width=1}
Lực của kiểm định t hai phía có kích thước 0.05 theo cỡ hiệu ứng $d$, với $n = 5$, 10, 20 và 40, từ phân phối $t$ không trung tâm. Đường nét đứt đánh dấu lực 0.8, mà $n = 10$ đạt tới gần $d = 1$ và $n = 40$ đạt tới gần $d = 0.45$.
:::

Với $n = 10$ và $d = 1$, kiểm định z hai phía khi $\sigma$ đã biết có lực $\Phi(\sqrt{10} - 1.96) = 0.885$, so với 0.803 của kiểm định t. Sự chênh lệch là cái giá của việc ước lượng $\sigma$ từ mười giá trị; với bốn mươi giá trị, nó nhỏ. Để lập kế hoạch cho một nghiên cứu, hãy chọn hiệu ứng nhỏ nhất có ý nghĩa và tìm $n$ cho lực 0.8 hoặc 0.9 (@exr:hyt-t-power-compute).

::: pitfall pit:hyt-one-sided-after (Chọn phía sau khi đã thấy dữ liệu)
Một kiểm định một phía ở mức 0.05 bác bỏ khi $t > t_{k, 0.05}$, một ngưỡng thấp hơn ngưỡng hai phía $t_{k, 0.025}$. Nếu ta nhìn dấu của $\bar x - \mu_0$ trước rồi kiểm định theo hướng đó, ta bác bỏ khi $|T| > t_{k, 0.05}$. Kích thước thật là 0.10, gấp đôi mức đã nêu. Hãy chọn phía trước khi thấy dữ liệu, dựa vào câu hỏi, và nói rõ lý do.
:::

::: check chk:hyt-t-tests
1. Chín túi gạo có khối lượng trung bình 996 g và $s = 6$ g. Kiểm định $\mu = 1000$ đối với $\mu \ne 1000$ ở mức 0.05, với $t_{8, 0.025} = 2.306$.
2. Vì sao kiểm định t ghép cặp của dữ liệu giấc ngủ dùng 9 bậc tự do, còn kiểm định gộp của hai cột dùng 18?
3. Chứng minh rằng lực của kiểm định t hai phía tại $d$ bằng lực của nó tại $-d$.
:::
