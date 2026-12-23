---
title: Đại lượng trục
source: content/P2-statistics/05-interval-estimation/02-cint-pivots.md
source_hash: "59fc67e0"
translator: agent
reviewed_by: ""
---

Khoảng của @ex:cint-uniform-max đến từ một đại lượng, $\frac{M}{\theta}$, có phân phối không phụ thuộc vào $\theta$. Đây là phương pháp tổng quát để dựng các khoảng chính xác.

::: definition def:cint-pivot (Đại lượng trục)
Một **đại lượng trục** là một hàm $Q(X, \theta)$ của dữ liệu và tham số sao cho phân phối của nó dưới $P_\theta$ là như nhau với mọi $\theta \in \Theta$, và đã biết.
:::

::: lean def:cint-pivot
:::

Một đại lượng trục không phải là một thống kê, vì nó chứa $\theta$. Với một mẫu chuẩn có $\sigma$ đã biết, $\frac{\sqrt n(\bar X_n - \mu)}{\sigma}$ là một đại lượng trục có phân phối $\mathcal N(0, 1)$. Khi $\sigma$ chưa biết, ta thay nó bằng $S_n$: theo @cor:sdist-t-normal-sample, $\frac{\sqrt n(\bar X_n - \mu)}{S_n}$ có phân phối $t(n - 1)$ với mọi $\mu$ và $\sigma$.

::: theorem thm:cint-pivot-interval (Khoảng từ một đại lượng trục)
Cho $Q(X, \theta)$ là một đại lượng trục có hàm phân phối $G$ liên tục. Cho $\alpha_1, \alpha_2 \ge 0$ với $\alpha_1 + \alpha_2 = \alpha$, và cho $a$ và $b$ là các số với $G(a) = \alpha_1$ và $G(b) = 1 - \alpha_2$. Khi đó tập
$$ C(X) = \{\theta \in \Theta : a \le Q(X, \theta) \le b\} $$
là một tập tin cậy có mức chính xác $1 - \alpha$. Nếu $\theta \mapsto Q(x, \theta)$ liên tục và đơn điệu ngặt với mỗi $x$, thì $C(X)$ là một khoảng.
:::

::: proof
Với mọi $\theta$, các biến cố $\{\theta \in C(X)\}$ và $\{a \le Q(X, \theta) \le b\}$ là một. Dưới $P_\theta$, biến $Q(X, \theta)$ có hàm phân phối $G$, và hàm này liên tục, nên $P(Q = a) = 0$ và
$$ P_\theta(\theta \in C(X)) = G(b) - G(a) = 1 - \alpha_2 - \alpha_1 = 1 - \alpha . $$
Nếu $Q(x, \cdot)$ liên tục và tăng ngặt, thì tập các $\theta$ với $a \le Q(x, \theta) \le b$ là khoảng nằm giữa các nghiệm của $Q(x, \theta) = a$ và $Q(x, \theta) = b$, cắt theo $\Theta$. Một $Q$ giảm cũng vậy, với hai đầu mút đổi chỗ cho nhau.
:::

::: lean thm:cint-pivot-interval
:::

Lựa chọn thường dùng là $\alpha_1 = \alpha_2 = \frac\alpha2$, hai đuôi bằng nhau. @fig:cint-pivot cho thấy bước đi từ phân phối của đại lượng trục đến khoảng, với đại lượng trục $t$.

::: theorem thm:cint-t-interval (Khoảng $t$)
Cho $X_1, \ldots, X_n$ là một mẫu từ $\mathcal N(\mu, \sigma^2)$, với $n \ge 2$ và cả hai tham số chưa biết. Khi đó
$$ \bar X_n \pm t_{n-1, \alpha/2} \frac{S_n}{\sqrt n} $$
là một khoảng tin cậy cho $\mu$ với mức chính xác $1 - \alpha$.
:::

::: proof
Đại lượng trục $T = \frac{\sqrt n(\bar X_n - \mu)}{S_n}$ có phân phối $t(n - 1)$ với mọi $(\mu, \sigma)$ (@cor:sdist-t-normal-sample), và hàm phân phối của nó liên tục. Lấy $a = -t_{n-1,\alpha/2}$ và $b = t_{n-1,\alpha/2}$; phân phối đối xứng, nên mỗi đuôi có khối lượng $\frac\alpha2$. Ánh xạ $\mu \mapsto T$ giảm ngặt, và $-t_{n-1,\alpha/2} \le T \le t_{n-1,\alpha/2}$ tương đương với $\bar X_n - t_{n-1,\alpha/2} \frac{S_n}{\sqrt n} \le \mu \le \bar X_n + t_{n-1,\alpha/2} \frac{S_n}{\sqrt n}$. @thm:cint-pivot-interval cho mức.
:::

::: lean thm:cint-t-interval
:::

Đây là **khoảng t**. Điểm $t_{n-1, \alpha/2}$ lớn hơn $z_{\alpha/2}$, và phần rộng thêm là cái giá cho việc ước lượng $\sigma$. Với $\alpha = 0.05$, $t_{9, 0.025} = 2.262$, $t_{29, 0.025} = 2.045$, và giới hạn là $z_{0.025} = 1.960$.

::: example ex:cint-drug-one (Loại thuốc thứ nhất)
Cột thứ nhất của dữ liệu giấc ngủ (@ex:desc-sleep-pairs) có $n = 10$, $\bar x = 0.75$ và $s^2 = 3.201$, nên $s = 1.789$ và sai số chuẩn là $\frac{s}{\sqrt{10}} = 0.566$. Với $t_{9,0.025} = 2.262$, khoảng 95 phần trăm cho số giờ ngủ thêm trung bình là
$$ 0.75 \pm 2.262 \cdot 0.566 = 0.75 \pm 1.280 = [-0.53, 2.03] . $$
Khoảng này chứa 0: dữ liệu không cho thấy loại thuốc thứ nhất làm tăng giấc ngủ.
:::

::: figure fig:cint-pivot {fig=p2-cint-pivot width=1}
Bước đi từ một đại lượng trục đến một khoảng. Trên: mật độ $t(9)$ với diện tích ở giữa bằng 0.95, nằm giữa $-2.262$ và $2.262$. Dưới: các giá trị của $\mu$ mà với chúng đại lượng trục $\frac{0.75 - \mu}{0.566}$ rơi vào phạm vi đó, tức khoảng $[-0.53, 2.03]$ của @ex:cint-drug-one.
:::

## Một phương sai và một cường độ

::: proposition prop:cint-variance-interval (Khoảng cho phương sai của phân phối chuẩn)
Với một mẫu từ $\mathcal N(\mu, \sigma^2)$ với $n \ge 2$,
$$ \Bigl[ \frac{(n-1) S_n^2}{\chi^2_{n-1, \alpha/2}}, \; \frac{(n-1) S_n^2}{\chi^2_{n-1, 1 - \alpha/2}} \Bigr] $$
là một khoảng tin cậy cho $\sigma^2$ với mức chính xác $1 - \alpha$. Căn bậc hai của các đầu mút của nó cho một khoảng cho $\sigma$.
:::

::: proof
Theo @thm:sdist-normal-sample, $Q = \frac{(n-1) S_n^2}{\sigma^2}$ có phân phối $\chi^2(n - 1)$ với mọi $(\mu, \sigma)$, nên nó là một đại lượng trục có hàm phân phối liên tục. Nó giảm theo $\sigma^2$, và $\chi^2_{n-1,1-\alpha/2} \le Q \le \chi^2_{n-1,\alpha/2}$ cho khoảng. Ánh xạ $\sigma^2 \mapsto \sigma$ tăng, nên các biến cố cho $\sigma^2$ và cho $\sigma$ là một.
:::

::: lean prop:cint-variance-interval
:::

::: example ex:cint-sleep-variance (Độ phân tán của số giờ ngủ thêm)
Mười hiệu số giấc ngủ có $s^2 = 1.513$. Với $\chi^2_{9, 0.025} = 19.023$ và $\chi^2_{9, 0.975} = 2.700$, khoảng cho $\sigma^2$ là
$$ \Bigl[ \frac{9 \cdot 1.513}{19.023}, \frac{9 \cdot 1.513}{2.700} \Bigr] = [0.716, 5.042] , $$
và khoảng cho $\sigma$ là $[0.846, 2.245]$ giờ. Khoảng này không đối xứng quanh $s = 1.230$, vì [[chi-squared-distribution|phân phối khi bình phương]] lệch (@fig:cint-chi-squared). Với mười giá trị, dữ liệu chỉ xác định $\sigma$ trong phạm vi một thừa số khoảng 2.7.
:::

::: figure fig:cint-chi-squared {fig=p2-cint-chi-squared width=1}
Trái: mật độ $\chi^2(9)$ với các đuôi có khối lượng 0.025 bị cắt tại 2.700 và 19.023. Các điểm cắt không đối xứng quanh trung bình 9. Phải: khoảng $[0.716, 5.042]$ cho $\sigma^2$ từ các hiệu số giấc ngủ, với giá trị ước lượng $s^2 = 1.513$ ở gần đầu mút trái của nó.
:::

Cùng phương pháp này dùng được bên ngoài mô hình chuẩn. Nếu $X_1, \ldots, X_n$ có phân phối mũ với cường độ $\lambda$, thì $\lambda X_i$ có phân phối mũ với cường độ 1, và $2\lambda X_i$ có phân phối $\chi^2(2)$, vì $\chi^2(2)$ là phân phối mũ với trung bình 2. Theo @prop:sdist-chi-squared-additive, đại lượng trục $2 \lambda \sum_i X_i$ có phân phối $\chi^2(2n)$.

::: example ex:cint-exponential-rate (Thời gian chờ của Lan)
Năm thời gian chờ của Lan ở Chương 4 có tổng $\sum x_i = 6.5$ phút (@ex:mle-exponential-likelihood), với giá trị ước lượng hợp lý cực đại $\hat\lambda = \frac{5}{6.5} = 0.769$. Với $\chi^2_{10, 0.975} = 3.247$ và $\chi^2_{10, 0.025} = 20.483$, biến cố $3.247 \le 2\lambda \cdot 6.5 \le 20.483$ cho khoảng 95 phần trăm
$$ \Bigl[ \frac{3.247}{13}, \frac{20.483}{13} \Bigr] = [0.250, 1.576] $$
cho cường độ mỗi phút. Năm giá trị để lại cho cường độ một độ bất định lớn hơn một thừa số sáu.
:::

## Cận một phía

Đôi khi chỉ một phía là quan trọng: một loại thuốc phải làm tăng giấc ngủ ít nhất một lượng nào đó, một chi tiết máy phải dùng được ít nhất một thời gian nào đó. Ta đặt toàn bộ $\alpha$ vào một đuôi. Từ đại lượng trục $t$, $\bar X_n - t_{n-1,\alpha} \frac{S_n}{\sqrt n}$ là một cận tin cậy dưới cho $\mu$ với mức $1 - \alpha$, vì $P(T \le t_{n-1,\alpha}) = 1 - \alpha$. Với các hiệu số giấc ngủ, $t_{9, 0.05} = 1.833$ cho cận dưới 95 phần trăm $1.58 - 1.833 \cdot 0.389 = 0.87$ giờ. Cận này cao hơn đầu mút trái 0.70 của khoảng hai phía, vì nó đặt toàn bộ 5 phần trăm về một phía.

::: pitfall pit:cint-normality (Mức chính xác cần đến mô hình)
Khoảng $t$ và khoảng cho $\sigma^2$ chỉ có mức chính xác với dữ liệu chuẩn. Với dữ liệu có phân phối mũ và $n = 10$, một mô phỏng với 200000 mẫu cho độ phủ 0.900 với khoảng $t$ 95 phần trăm và 0.764 với khoảng cho $\sigma^2$. Với $n = 100$, khoảng $t$ hồi phục lên 0.942, nhờ định lý giới hạn trung tâm và [[slutsky-theorem|định lý Slutsky]]. Khoảng cho $\sigma^2$ tệ hơn, ở mức 0.691, vì phương sai của $S_n^2$ phụ thuộc vào mômen bậc bốn, và phân phối khi bình phương giả định mômen bậc bốn của phân phối chuẩn. Hãy kiểm tra hình dạng của dữ liệu trước khi bạn tin một khoảng cho phương sai.
:::

::: check chk:cint-pivots
1. Một mẫu chuẩn cỡ 16 có $\bar x = 20.3$ và $s = 2.4$. Hãy đưa ra khoảng $t$ 95 phần trăm cho $\mu$.
2. Chứng minh rằng $\frac{\bar X_n - \mu}{S_n}$ là một đại lượng trục trong mô hình chuẩn, còn $\bar X_n - \mu$ thì không.
3. Hãy đưa ra cận tin cậy trên 90 phần trăm cho $\sigma^2$ từ các hiệu số giấc ngủ, với $\chi^2_{9, 0.90} = 4.168$.
:::
