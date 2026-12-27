---
title: "Kiểm định t và kiểm định chính xác Fisher"
source: content/P7-mathematical-statistics/04-optimal-tests/06-umpt-conditional.md
source_hash: "389d8fe3"
translator: agent
reviewed_by: ""
---

## Kiểm định t của Student

Khi biết $T = t$, phân phối phụ thuộc vào $t$, nhưng với dữ liệu chuẩn, một phép đổi biến loại bỏ sự phụ thuộc này. Cho $X_1, \ldots, X_n$ độc lập và có phân phối $N(m, \sigma^2)$, với $n \ge 2$ và cả hai tham số chưa biết. Gọi $\bar X$ là trung bình, và đặt $s^2 = \frac{1}{n - 1} \sum_i (X_i - \bar X)^2$.

::: proposition prop:umpt-t (Các kiểm định t là tốt nhất) {lean="none: Mathlib không có phân phối Student"}
Cho $0 < \alpha < 1$ và đặt $t_{obs} = \frac{\sqrt n \, (\bar X - m_0)}{s}$.

1. Kiểm định bác bỏ khi $t_{obs} > t_{n - 1, \alpha}$ là UMPU với mức $\alpha$ cho $m \le m_0$ đối với $m > m_0$.
2. Kiểm định bác bỏ khi $\lvert t_{obs} \rvert > t_{n - 1, \alpha/2}$ là UMPU với mức $\alpha$ cho $m = m_0$ đối với $m \ne m_0$.
:::

::: proof
Trừ $m_0$ khỏi mọi dữ liệu. Vậy ta có thể giả thiết $m_0 = 0$. Mật độ của dữ liệu có số mũ $\theta U + \zeta T$ với
$$ U = \sum_i X_i , \quad T = \sum_i X_i^2 , \quad \theta = \frac{m}{\sigma^2} , \quad \zeta = - \frac{1}{2 \sigma^2} , $$
và $\Omega = \mathbb{R} \times (-\infty, 0)$ là tập mở. Các giả thuyết là $\theta \le 0$ và $\theta = 0$.

Đặt $W = U/\sqrt T$. Với $\theta = 0$, phân phối của $W$ không đổi khi mọi dữ liệu được nhân với cùng một hằng số dương, nên nó không phụ thuộc vào $\sigma$. Thống kê $T$ là đủ và đầy đủ khi $\theta = 0$ theo @thm:smod-full-rank-complete. Theo định lý Basu (@thm:smod-basu), $W$ và $T$ độc lập khi $\theta = 0$. Vậy khi biết $T = t$, biến $U = W \sqrt t$ có một phân phối đối xứng không có nguyên tử, theo mật độ trong @ex:smod-normal-given-squares.

*Phần 1.* Giả sử $P(W > c) = \alpha$ khi $\theta = 0$. Kiểm định bác bỏ khi $U > c \sqrt T$ có dạng và điều kiện của hàng (a), nên là UMPU theo @thm:umpt-umpu-nuisance. Mặt khác,
$$ t_{obs} = \frac{\sqrt n \, \bar X}{s} = \sqrt{n - 1} \, \frac{W/\sqrt n}{\sqrt{1 - W^2/n}} , $$ {#eq:umpt-t-w}
vì $(n - 1) s^2 = T - U^2/n$. Đây là một hàm tăng ngặt của $W \in (-\sqrt n, \sqrt n)$. Vậy kiểm định bác bỏ khi $t_{obs}$ lớn, và kích thước của nó bằng $\alpha$ khi và chỉ khi ngưỡng là $t_{n - 1, \alpha}$.

*Phần 2.* Kiểm định bác bỏ khi $\lvert U \rvert > c' \sqrt T$ với $P(\lvert W \rvert > c') = \alpha$ có dạng của hàng (d). Khi biết $T = t$, phân phối của $U$ đối xứng quanh $0$ và kiểm định cũng đối xứng. Vậy $E_0(U \phi \mid t) = 0 = \alpha E_0(U \mid t)$, và cả hai điều kiện đúng. Theo @eq:umpt-t-w, đây là kiểm định t hai phía.
:::

Các bước này cũng áp dụng cho phương sai. Tổng bình phương $S = (n - 1) s^2$ độc lập với $\bar X$ (@thm:sdist-normal-sample). Đặt $U = \sum_i X_i^2 = S + n \bar X^2$ và $T = \bar X$. Khi biết $\bar X$, biến $U$ bằng $S$ cộng một hằng số, và hằng số này triệt tiêu trong các điều kiện của bảng. Vậy kiểm định không chệch của @ex:umpt-variance với $r = n - 1$ là UMPU khi trung bình chưa biết. Điều này cũng đúng với kiểm định một phía của $\sigma \ge \sigma_0$.

## Hai số đếm và hai tỉ lệ

Cho $X$ và $Y$ là hai số đếm Poisson độc lập với các trung bình $a \lambda_1$ và $b \lambda_2$, trong đó các thời gian $a, b > 0$ đã biết. Khi biết $X + Y = t$, biến $X$ có phân phối nhị thức với xác suất $\frac{a \lambda_1}{a \lambda_1 + b \lambda_2}$. Vậy các kiểm định UMPU cho $\lambda_1/\lambda_2$ là các kiểm định nhị thức với các ngưỡng của các mục trước.

Với hai tỉ lệ, cho $X$ và $Y$ độc lập, $X$ có phân phối nhị thức với $m$ phép thử và xác suất $p_1$, $Y$ có phân phối nhị thức với $n$ phép thử và xác suất $p_2$, và $0 < p_1, p_2 < 1$. Tỉ số chênh là $\frac{p_1 (1 - p_2)}{(1 - p_1) p_2}$.

::: proposition prop:umpt-fisher (Hai tỉ lệ) {lean="none: Mathlib không có phân phối siêu bội và không có kiểm định tối ưu"}
Cho $0 < \alpha < 1$, và gọi $\theta$ là lôgarit của tỉ số chênh. Khi biết $X + Y = t$, phân phối của $X$ với $\theta = 0$ là phân phối siêu bội,
$$ P_0(X = x \mid t) = \binom{m}{x} \binom{n}{t - x} \Big/ \binom{m + n}{t} , $$ {#eq:umpt-hypergeometric}
và với $\theta$ khác, các xác suất của nó tỉ lệ với $\binom{m}{x} \binom{n}{t - x} e^{\theta x}$. Xét kiểm định bác bỏ khi $X > c(t)$, và khi $X = c(t)$ thì bác bỏ với xác suất $\gamma(t)$, sao cho kích thước khi biết $t$ bằng $\alpha$ dưới @eq:umpt-hypergeometric. Kiểm định này là UMPU với mức $\alpha$ cho $p_1 \le p_2$ đối với $p_1 > p_2$. Kiểm định với hai ngưỡng thỏa mãn các điều kiện của hàng (d) là UMPU cho $p_1 = p_2$ đối với $p_1 \ne p_2$.
:::

::: proof
Các xác suất đồng thời là $\binom{m}{x} \binom{n}{y} p_1^x (1 - p_1)^{m - x} p_2^y (1 - p_2)^{n - y}$. Với $\zeta = \ln \frac{p_2}{1 - p_2}$, lôgarit của thừa số chứa $x$ và $y$ là $x (\theta + \zeta) + y \zeta = \theta x + \zeta (x + y)$, sai khác một số hạng không chứa $x$ và $y$. Vậy $U = X$, $T = X + Y$, và $\Omega = \mathbb{R}^2$, vì $(\theta + \zeta, \zeta)$ nhận mọi giá trị. Các xác suất của $X$ khi biết $t$ tỉ lệ với $\binom{m}{x} \binom{n}{t - x} e^{\theta x}$. Với $\theta = 0$, tổng của chúng là $\binom{m + n}{t}$ (đếm các tập con có $t$ phần tử). Giả thuyết $p_1 \le p_2$ là $\theta \le 0$. Bây giờ dùng @thm:umpt-umpu-nuisance.
:::

*Kiểm định chính xác Fisher* bác bỏ nếu đuôi của @eq:umpt-hypergeometric tính từ giá trị quan sát được trở đi không vượt quá $\alpha$. Đây là kiểm định của mệnh đề *không có* rút thăm. Nó không phải là kiểm định UMPU: kích thước của nó nhỏ hơn $\alpha$, và lực của nó nhỏ hơn lực của kiểm định UMPU.

::: example ex:umpt-table (Mười hai trong hai mươi so với năm trong hai mươi)
Một cách điều trị có tác dụng với $12$ trong $20$ bệnh nhân, còn phương án đối chứng có tác dụng với $5$ trong $20$. Khi biết có tất cả $17$ lần thành công, xác suất để nhóm thứ nhất có từ $12$ lần trở lên là $0.0268$ nếu hai xác suất thành công bằng nhau (@fig:umpt-fisher). Ở đây phân phối @eq:umpt-hypergeometric đối xứng quanh $8.5$, vì hai nhóm lớn bằng nhau. Vậy giá trị p cho hai phía là $0.0536$ theo cả hai định nghĩa thông thường: hai lần đuôi, hoặc tổng của mọi xác suất không lớn hơn xác suất của quan sát.

Kiểm định UMPU có kích thước $0.05$ đối với $p_1 > p_2$ bác bỏ khi $X \ge 12$, còn khi $X = 11$ thì bác bỏ với xác suất $0.3165$. Kiểm định UMPU đối với $p_1 \ne p_2$ bác bỏ khi $X \le 4$, khi $X \ge 13$, còn tại $5$ và $12$ thì bác bỏ với xác suất $0.919$. Vậy ở đây kiểm định hai phía thông thường không bác bỏ, còn kiểm định UMPU bác bỏ trong $92$ trên $100$ lần rút thăm.
:::

::: figure fig:umpt-fisher {fig=p7-umpt-fisher width=0.8}
Phân phối của số lần thành công trong nhóm thứ nhất với hai nhóm $20$ và $20$ bệnh nhân và tất cả $17$ lần thành công, nếu hai xác suất bằng nhau. Các cột tô đặc ứng với các giá trị từ $12$ trở lên, có tổng $0.0268$. Các cột tô nhạt ứng với các giá trị không vượt quá $5$, có cùng tổng đó.
:::

## Cái giá của số nguyên

Cho $p_1 = 0.6$, $p_2 = 0.25$ và $\alpha = 0.05$, với giả thuyết đối $p_1 > p_2$. Một tổng chính xác trên mọi bảng cho lực:

| Số bệnh nhân mỗi nhóm | $10$ | $20$ | $40$ |
| --- | --- | --- | --- |
| kiểm định UMPU | $0.456$ | $0.729$ | $0.943$ |
| kiểm định Fisher không rút thăm | $0.329$ | $0.610$ | $0.909$ |

Với $20$ bệnh nhân, việc rút thăm làm lực tăng thêm $0.12$. Nó không thêm hiểu biết nào về các bệnh nhân. Nó cho thấy kích thước của kiểm định thông thường thấp hơn $\alpha$ bao nhiêu.

::: check chk:umpt-conditional
1. Vì sao chứng minh của @prop:umpt-t cần $n \ge 2$?
2. Tìm $\gamma$ cho kích thước $0.05$ trong @ex:umpt-table từ $P(X \ge 12) = 0.0268$ và $P(X = 11) = 0.0734$.
3. Giả thuyết cho hai số đếm Poisson là $\lambda_1 = 2 \lambda_2$ với các thời gian bằng nhau. Xác suất nhị thức nào ứng với giả thuyết này?
:::
